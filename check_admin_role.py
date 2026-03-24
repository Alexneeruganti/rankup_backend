import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rankup"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT register_number, role FROM users WHERE role LIKE '%Admin%'")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Role: '{row[1]}'")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
