import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rankup"
    )
    cursor = conn.cursor()
    cursor.execute("DESCRIBE users")
    columns = [col[0] for col in cursor.fetchall()]
    
    for i, col in enumerate(columns):
        if col.lower() == 'role':
            print(f"ROLE_COLUMN_INDEX: {i}")
            break
    else:
        print("ROLE_COLUMN_NOT_FOUND")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
