import mysql.connector

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "rankup"
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    
    print("--- ADMIN USERS ---")
    cursor.execute("SELECT id, name, register_number, role FROM users WHERE role LIKE '%Admin%'")
    for r in cursor.fetchall():
        print(r)
        
    print("\n--- APP SETTINGS ---")
    cursor.execute("SELECT * FROM app_settings")
    for r in cursor.fetchall():
        print(r)

    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")
