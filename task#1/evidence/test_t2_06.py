import requests

r = requests.get(
    "http://127.0.0.1:5000/orders",
    allow_redirects=False
)

print("Request Method: GET")
print("Request URL:", r.url)
print("Response Status:", r.status_code)
print("Response Headers:", dict(r.headers))
print("Response Body:", r.text[:1000])

if r.status_code == 302:
    print("Result: PASS")
else:
    print("Result: CHECK")