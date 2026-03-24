import requests
import json

def test_stats():
    print("\n--- Testing Admin Stats (/admin-stats) ---")
    url = "http://localhost:5000/admin-stats"
    try:
        response = requests.get(url)
        data = response.json()
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(data, indent=2)}")
        
        required_keys = ['total_users', 'total_students', 'placed_count', 'active_tasks']
        missing = [k for k in required_keys if k not in data]
        if missing:
            print(f"FAILED: Missing keys: {missing}")
        else:
            print("SUCCESS: Admin stats is live and correct.")
    except Exception as e:
        print(f"Error: {e}")

def test_filtering():
    print("\n--- Testing User Management Filtering ---")
    filters = ['Student', 'Placement', 'Higher']
    for f in filters:
        url = f"http://localhost:5000/admin-get-users?role={f}"
        try:
            response = requests.get(url)
            data = response.json()
            users = data.get('user_list', [])
            roles = set(u['role'] for u in users)
            print(f"Filter '{f}' returned roles: {roles} ({len(users)} users)")
        except Exception as e:
            print(f"Error with filter {f}: {e}")

if __name__ == "__main__":
    test_stats()
    test_filtering()
