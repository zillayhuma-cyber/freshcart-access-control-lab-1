
import requests

s = requests.Session()

# Login as cashier
login = s.post(
    "http://127.0.0.1:5000/login",
    data={
        "username": "cashier",
        "password": "CashierDemo123!"
    },
    allow_redirects=False
)

print("Login Status:", login.status_code)

# Test access to admin-only staff creation
r = s.post(
    "http://127.0.0.1:5000/staff/add",
    data={},
    allow_redirects=False
)

print("Staff Add Status:", r.status_code)

if r.status_code == 403:
    print("Result: PASS - Cashier cannot access admin-only function")
else:
    print("Result: CHECK")
