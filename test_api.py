import urllib.request
import urllib.error
import json

def test_login(id_val, pw_val):
    url = "http://localhost:5000/placement-login"
    data = json.dumps({"id": id_val, "password": pw_val}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req) as f:
            print(f"ID={id_val}: {f.status} {f.read().decode('utf-8')}")
    except urllib.error.HTTPError as e:
        print(f"ID={id_val}: {e.code} {e.read().decode('utf-8')}")
    except Exception as e:
        print(f"ID={id_val}: Error - {e}")

print("Testing Valid 9-digit ID:")
test_login("123456789", "pass")

print("\nTesting Invalid 8-digit ID:")
test_login("12345678", "pass")

print("\nTesting Invalid Letter ID:")
test_login("1234abcd5", "pass")

print("\nTesting Invalid 10-digit ID:")
test_login("1234567890", "pass")
