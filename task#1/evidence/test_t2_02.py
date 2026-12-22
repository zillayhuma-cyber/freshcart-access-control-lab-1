import requests

s = requests.Session()

login = s.post(
    "http://127.0.0.1:5000/login",
    data={
        "username": "cashier",
        "password": "CashierDemo123!"
    },
    allow_redirects=False
)

print("Login Status:", login.status_code)

r = s.get(
    "http://127.0.0.1:5000/orders",
    allow_redirects=False
)

print("Request Method: GET")
print("Request URL:", r.url)
print("Response Status:", r.status_code)
print("Response Headers:", dict(r.headers))
print("Response Body:", r.text[:1000])

if r.status_code == 200:
    print("Result: PASS")
else:
    print("Result: CHECK")