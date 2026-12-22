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

r = s.post(
    "http://127.0.0.1:5000/orders/1/status",
    data={"status": "Completed"},
    allow_redirects=False
)

print("POST Status:", r.status_code)
print("Request Method: POST")
print("Request URL:", r.url)
print("Redirect Location:", r.headers.get("Location"))

if r.status_code == 302 and r.headers.get("Location") == "/orders":
    follow = s.get("http://127.0.0.1:5000/orders")

    print("Final GET Status:", follow.status_code)
    print("Final URL:", follow.url)
    print("Response Body:", follow.text[:500])

    if follow.status_code == 200 and "Completed" in follow.text:
        print("Data Returned: Yes")
        print("Result: PASS")
    else:
        print("Result: CHECK")
else:
    print("Result: CHECK")