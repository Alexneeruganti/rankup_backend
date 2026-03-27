import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rankup"
    )
    cursor = conn.cursor()
    cursor.execute("DESCRIBE app_settings")
    columns = cursor.fetchall()
    for i, col in enumerate(columns):
        print(f"Index {i}: {col[0]} ({col[1]})")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
