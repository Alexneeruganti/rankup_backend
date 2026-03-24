import requests
import mysql.connector

def set_maintenance_mode(mode):
    conn = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
    cursor = conn.cursor()
    cursor.execute("UPDATE app_settings SET maintenance_mode = %s WHERE id = 1", (mode,))
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Maintenance mode set to {mode}")

def test_login(user_id, password, endpoint):
    url = f"http://localhost:5000{endpoint}"
    try:
        response = requests.post(url, json={"id": user_id, "password": password})
        print(f"Login attempt ({endpoint}) for {user_id}: Status {response.status_code}")
        if response.status_code < 400:
             print(f"  SUCCESS: {response.json().get('message', 'Logged in')}")
        else:
             print(f"  FAILURE: {response.json().get('error', 'Unknown error')}")
        return response.status_code
    except Exception as e:
        print(f"Error testing login: {e}")
        return None

if __name__ == "__main__":
    # 1. Turn ON maintenance mode
    set_maintenance_mode(1)
    
    # 2. Test Admin login via /api/login (web_login)
    print("\nTesting Web Login (Admin):")
    test_login("admin0000", "123123", "/api/login")
    
    # 3. Test Admin login via /placement-login
    print("\nTesting Placement Login (Admin):")
    test_login("admin0000", "123123", "/placement-login")
    
    # 5. Turn OFF maintenance mode
    set_maintenance_mode(0)
