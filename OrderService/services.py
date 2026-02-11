from models import User, Order, Payment

class UserService:
    @staticmethod
    def create_user(data):
        user_id = User.create(data['name'], data['email'], data.get('phone'))
        return {"id": user_id, "message": "User created"}
    
    @staticmethod
    def get_all_users():
        return User.get_all()
    
    @staticmethod
    def get_user_by_email(email):
        return User.get_by_email(email)

class OrderService:
    @staticmethod
    def create_order(data):
        order_id = Order.create(data['user_id'], data['category_id'], data['amount'])
        return {"id": order_id, "message": "Order created"}
    
    @staticmethod
    def get_orders_with_users():
        return Order.get_all_with_users()

class PaymentService:
    @staticmethod
    def initiate_payment(data):
        payment_id = Payment.create(data['order_id'], data['amount'])
        return {"id": payment_id, "status": "initiated"}
    
    @staticmethod
    def confirm_payment(payment_id):
        order_id = Payment.confirm(payment_id)
        if order_id:
            Order.update_status(order_id, 'confirmed')
        return {"message": "Payment confirmed"}
