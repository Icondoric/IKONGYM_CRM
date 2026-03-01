import requests

# 1. Login to get token (OAuth2 uses form data)
login_response = requests.post(
    "http://localhost:8000/api/v1/auth/login",
    data={"username": "admin@gymgojo.com", "password": "gymadmin2026"}
)

if login_response.status_code != 200:
    print(f"Login failed: {login_response.text}")
    exit(1)

token = login_response.json().get("access_token")
print(f"Got token: {token[:15]}...")

# 2. Fetch clients
headers = {"Authorization": f"Bearer {token}"}
clients_response = requests.get("http://localhost:8000/api/v1/clients/", headers=headers)

print(f"Clients HTTP Status: {clients_response.status_code}")
if clients_response.status_code == 200:
    print("Clients Data:")
    print(clients_response.json())
else:
    print(f"Clients Error: {clients_response.text}")
