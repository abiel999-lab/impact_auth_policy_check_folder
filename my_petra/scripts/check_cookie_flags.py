import requests

LOGIN_URL = "https://mfa-mypetra.projects.petra.ac.id/login"  # ganti
sess = requests.Session()
data = {"email":"test_user@example.com","password":"Password123!"}
r = sess.post(LOGIN_URL, data=data, allow_redirects=False)
print("Status:", r.status_code)
for header, val in r.headers.items():
    if header.lower().startswith("set-cookie"):
        print(header, ":", val)
