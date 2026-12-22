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

# Test cashier permission
r = s.post(
    "http://127.0.0.1:5000/orders/1/status",
    data={"status": "Completed"},
    allow_redirects=False
)
print("Request Method: POST")
print("Request URL:", r.url)
print("Response Status:", r.status_code)
print("Response Headers:", dict(r.headers))
print("Response Body:", r.text[:1000])

if r.status_code == 403:
    print("Result: PASS")
else:
    print("Result: CHECK")

if r.status_code == 403:
    print("Result: PASS")
else:
    print("Result: CHECK")
