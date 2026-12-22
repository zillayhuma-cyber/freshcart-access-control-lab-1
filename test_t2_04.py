
import requests

s = requests.Session()

login = s.post(
    "http://127.0.0.1:5000/login",
    data={
        "username": "manager",
        "password": "ManagerDemo123!"
    },
    allow_redirects=False
)

print("Login Status:", login.status_code)

r = s.get("http://127.0.0.1:5000/staff")

print("T2-04 Actual Status:", r.status_code)
print("Request Method: GET")
print("Request URL:", r.url)
print("Response Body:", r.text[:500])

if r.status_code == 200:
    print("Data Returned: Yes")
    print("Result: PASS")
else:
    print("Data Returned: No")
    print("Result: CHECK")
