import requests
import json

def test_stats():
    print("\n--- Testing Admin Stats Legacy ---")
    url = "http://localhost:5000/admin-stats/legacy"
    try:
        response = requests.get(url)
        data = response.json()
        print(f"Status: {response.status_code}")
        print(f"Keys in Response: {list(data.keys())}")
        
        required_keys = ['total_users', 'total_students', 'placed_count', 'active_tasks']
        missing = [k for k in required_keys if k not in data]
        if missing:
            print(f"FAILED: Missing keys: {missing}")
        else:
            print("SUCCESS: All required keys present.")
            print(f"total_students: {data.get('total_students')}")
            print(f"placed_count: {data.get('placed_count')}")
            print(f"active_tasks: {data.get('active_tasks')}")
    except Exception as e:
        print(f"Error: {e}")

def test_user_filtering():
    print("\n--- Testing User Management Filtering ---")
    # Test 'Student' filter
    url = "http://localhost:5000/admin-get-users?role=Student"
    try:
        response = requests.get(url)
        data = response.json()
        roles_returned = set(u['role'] for u in data.get('user_list', []))
        print(f"Filter 'Student' returned roles: {roles_returned}")
        
        # Test 'Placement' shorthand
        url_p = "http://localhost:5000/admin-get-users?role=Placement"
        response_p = requests.get(url_p)
        roles_p = set(u['role'] for u in response_p.json().get('user_list', []))
        print(f"Filter 'Placement' (shorthand) returned roles: {roles_p}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_stats()
    test_user_filtering()
