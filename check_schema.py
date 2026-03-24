import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rankup"
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute("DESCRIBE users")
    columns = cursor.fetchall()
    for col in columns:
        if col['Field'] == 'profile_pic':
            print(f"Column: {col['Field']}, Type: {col['Type']}")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
