from flask import Flask, request, jsonify
from db import init_db
from services import UserService, OrderService, PaymentService

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Training is running"}

@app.route("/user", methods=["POST"])
def create_user():
    result = UserService.create_user(request.json)
    return jsonify(result), 201

@app.route("/users", methods=["GET"])
def get_all_users():
    users = UserService.get_all_users()
    return jsonify(users)

@app.route("/user/<email>", methods=["GET"])
def get_user_by_email(email):
    user = UserService.get_user_by_email(email)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@app.route("/order", methods=["POST"])
def create_order():
    result = OrderService.create_order(request.json)
    return jsonify(result), 201

@app.route("/payment/initiate", methods=["POST"])
def initiate_payment():
    result = PaymentService.initiate_payment(request.json)
    return jsonify(result), 201

@app.route("/orders", methods=["GET"])
def get_orders_with_users():
    orders = OrderService.get_orders_with_users()
    return jsonify(orders)

@app.route("/payment/confirm/<int:payment_id>", methods=["PUT"])
def confirm_payment(payment_id):
    result = PaymentService.confirm_payment(payment_id)
    return jsonify(result)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)