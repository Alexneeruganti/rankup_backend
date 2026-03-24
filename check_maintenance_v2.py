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
    
    results = {}
    
    cursor.execute("SELECT id, name, register_number, role FROM users WHERE role LIKE '%Admin%'")
    results['admins'] = cursor.fetchall()
        
    cursor.execute("SELECT * FROM app_settings")
    results['settings'] = cursor.fetchall()

    print(json.dumps(results, indent=2))

    cursor.close()
    conn.close()
except Exception as e:
    print(json.dumps({"error": str(e)}))
