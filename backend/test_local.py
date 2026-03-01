from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

print("Starting Local Request to Auth...")
try:
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "admin@gymgojo.com", "password": "gymadmin2026"}
    )
    print("Status:", response.status_code)
    print("Body:", response.json())
except Exception as e:
    import traceback
    traceback.print_exc()
