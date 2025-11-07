import requests, time

BASE = "https://mfa-mypetra.projects.petra.ac.id/login"   # ganti sesuai target
MAX_ATTEMPTS = 10
DATA = {"email": "nonexistent_user@example.com", "password": "WrongPassword123!"}

s = requests.Session()
for i in range(1, MAX_ATTEMPTS+1):
    r = s.post(BASE, data=DATA, allow_redirects=False)
    print(f"Attempt {i}: status={r.status_code}")
    # print relevant headers if present
    for h in ("Retry-After","X-RateLimit-Limit","X-RateLimit-Remaining","X-RateLimit-Reset"):
        if h in r.headers:
            print("  ", h, ":", r.headers[h])
    time.sleep(1)
