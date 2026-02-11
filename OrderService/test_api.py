import requests

BASE_URL = "http://127.0.0.1:5000"

# 1. Create a category first (insert directly in DB or add API)
# Run this SQL in MySQL: INSERT INTO category (name) VALUES ('Electronics');

# 2. Create User
print("1. Creating User...")
user_data = {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890"
}
response = requests.post(f"{BASE_URL}/user", json=user_data)
print(response.json())
user_id = response.json()['id']

# 3. Get All Users
print("\n2. Getting All Users...")
response = requests.get(f"{BASE_URL}/users")
print(response.json())

# 4. Get User by Email
print("\n3. Getting User by Email...")
response = requests.get(f"{BASE_URL}/user/john@example.com")
print(response.json())

# 5. Create Order
print("\n4. Creating Order...")
order_data = {
    "user_id": user_id,
    "category_id": 1,
    "amount": 999.99
}
response = requests.post(f"{BASE_URL}/order", json=order_data)
print(response.json())
order_id = response.json()['id']

# 6. Initiate Payment
print("\n5. Initiating Payment...")
payment_data = {
    "order_id": order_id,
    "amount": 999.99
}
response = requests.post(f"{BASE_URL}/payment/initiate", json=payment_data)
print(response.json())
payment_id = response.json()['id']

# 7. Get Orders with User Details
print("\n6. Getting Orders with User Details...")
response = requests.get(f"{BASE_URL}/orders")
print(response.json())

# 8. Confirm Payment
print("\n7. Confirming Payment...")
response = requests.put(f"{BASE_URL}/payment/confirm/{payment_id}")
print(response.json())

# 9. Get Orders Again to See Updated Status
print("\n8. Getting Orders After Payment Confirmation...")
response = requests.get(f"{BASE_URL}/orders")
print(response.json())
