from db import get_db

class User:
    @staticmethod
    def create(name, email, phone):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO user (name, email, phone) VALUES (%s, %s, %s)", (name, email, phone))
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    
    @staticmethod
    def get_all():
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM user")
        users = cursor.fetchall()
        conn.close()
        return users
    
    @staticmethod
    def get_by_email(email):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM user WHERE email = %s", (email,))
        user = cursor.fetchone()
        conn.close()
        return user

class Order:
    @staticmethod
    def create(user_id, category_id, amount):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO ordertable (user_id, category_id, amount) VALUES (%s, %s, %s)",
                       (user_id, category_id, amount))
        conn.commit()
        order_id = cursor.lastrowid
        conn.close()
        return order_id
    
    @staticmethod
    def get_all_with_users():
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """SELECT o.id, o.amount, o.status, u.name, u.email, u.phone, c.name as category
               FROM ordertable o
               JOIN user u ON o.user_id = u.id
               JOIN category c ON o.category_id = c.id"""
        )
        orders = cursor.fetchall()
        conn.close()
        return orders
    
    @staticmethod
    def update_status(order_id, status):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE ordertable SET status = %s WHERE id = %s", (status, order_id))
        conn.commit()
        conn.close()

class Payment:
    @staticmethod
    def create(order_id, amount):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO payment (order_id, amount) VALUES (%s, %s)", (order_id, amount))
        conn.commit()
        payment_id = cursor.lastrowid
        conn.close()
        return payment_id
    
    @staticmethod
    def confirm(payment_id):
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("UPDATE payment SET status = 'confirmed' WHERE id = %s", (payment_id,))
        cursor.execute("SELECT order_id FROM payment WHERE id = %s", (payment_id,))
        payment = cursor.fetchone()
        order_id = payment['order_id'] if payment else None
        conn.commit()
        conn.close()
        return order_id
