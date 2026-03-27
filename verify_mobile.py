import requests
import json

base_url = "http://localhost:5000"

def test_api_admin_users():
    print("Testing GET /api/admin/users ...")
    try:
        r = requests.get(f"{base_url}/api/admin/users")
        print(f"Status: {r.status_code}")
        if r.status_code == 403: # Expected if no session, but not 404
             print("SUCCESS: Route exists (returned 403 Unauthorized instead of 404)")
        elif r.status_code == 200:
             print(f"SUCCESS: Returned {len(r.json().get('users', []))} users")
        else:
             print(f"Unexpected status: {r.status_code}")
    except Exception as e:
        print(f"Error: {e}")

def test_admin_add_user():
    print("\nTesting POST /admin/add-user ...")
    try:
        r = requests.post(f"{base_url}/admin/add-user", json={})
        print(f"Status: {r.status_code}")
        if r.status_code in [403, 400]:
             print(f"SUCCESS: Route exists (returned {r.status_code} instead of 404)")
        else:
             print(f"Unexpected status: {r.status_code}")
    except Exception as e:
        print(f"Error: {e}")

def test_admin_get_users_mapped():
    print("\nTesting GET /admin-get-users (Checking role mapping) ...")
    try:
        r = requests.get(f"{base_url}/admin-get-users?role=Student")
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
             users = r.json().get("users", [])
             print(f"Fetched {len(users)} students.")
             roles = set([u['role'] for u in users])
             print(f"Roles returned: {roles}")
             if roles == {'Student'} and len(users) >= 4:
                 print("SUCCESS: Mobile mapped roles correctly fetched!")
             else:
                 print("WARNING: Roles might not be correctly mapped or student count is low.")
        else:
             print(f"Unexpected status: {r.status_code}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_api_admin_users()
    test_admin_add_user()
    test_admin_get_users_mapped()
