
import requests

s = requests.Session()

# Login as cashier
login = s.post(
    "http://127.0.0.1:5000/login",
    data={
        "username": "cashier",
        "password": "CashierDemo123!"
    }
)

print("Login Status:", login.status_code)

# Check access to orders list
r = s.get("http://127.0.0.1:5000/orders")

print("Orders Page Status:", r.status_code)

if r.status_code == 200:
    print("Result: PASS - Cashier can view permitted orders")
else:
    print("Result: CHECK")
