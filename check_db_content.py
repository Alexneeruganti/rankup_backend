import mysql.connector
import json

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "rankup"
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    
    print("--- USERS ---")
    cursor.execute("SELECT id, name, register_number, role FROM users LIMIT 10")
    for r in cursor.fetchall():
        print(r)
        
    print("\n--- MOCK TESTS ---")
    cursor.execute("SELECT id, title, category FROM mock_tests LIMIT 10")
    for r in cursor.fetchall():
        print(r)

    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")
