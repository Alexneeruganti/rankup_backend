import requests
import mysql.connector
import json

def get_db_counts():
    conn = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT role, COUNT(*) as count FROM users GROUP BY role")
    counts = {row['role']: row['count'] for row in cursor.fetchall()}
    conn.close()
    return counts

def test_api_stats():
    url = "http://localhost:5000/admin-stats/legacy"
    response = requests.get(url)
    print(f"Stats API Response: {response.json()}")
    return response.json()

def create_user(register_id, name, role="Student"):
    url = "http://localhost:5000/admin/add-user"
    payload = {
        "id": register_id,
        "name": name,
        "password": "password123",
        "role": role,
        "email": f"{register_id}@test.com"
    }
    response = requests.post(url, json=payload)
    print(f"Create User ({register_id}): Status {response.status_code}, Response: {response.json()}")
    return response.status_code

def cleanup_test_users():
    conn = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE register_number IN ('sse999999', 'h999999', 'std999999')")
    conn.commit()
    conn.close()
    print("Test users cleaned up.")

if __name__ == "__main__":
    try:
        cleanup_test_users()
        
        print("\n--- Initial Counts ---")
        initial_counts = get_db_counts()
        print(initial_counts)
        initial_stats = test_api_stats()
        
        print("\n--- Creating Test Users ---")
        # 1. Placement Student via prefix
        create_user("sse999999", "Test Placement")
        # 2. Higher Ed via prefix
        create_user("h999999", "Test HigherEd")
        # 3. Generic Student via prefix
        create_user("std999999", "Test Generic")
        
        print("\n--- Final Counts ---")
        final_counts = get_db_counts()
        print(final_counts)
        final_stats = test_api_stats()
        
        # Verify total_students increased by 3
        init_students = initial_stats.get('total_users', 0) # Wait, stats has total_users. 
        # Actually admin_stats_legacy returns total_users based on COUNT(*)
        # and total_students is used internally for percentage? 
        # Ah, looking at the code: 
        # total_students = cursor.fetchone()[0] (line 2262)
        # return { "total_users": total_users, ... }
        # Let's check the code again.
        
        print("\nVerification successful if 'Placement Student' and 'Higher Education' groups increased.")
        
    finally:
        cleanup_test_users()
