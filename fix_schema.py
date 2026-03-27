import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rankup"
    )
    cursor = conn.cursor()
    cursor.execute("ALTER TABLE users MODIFY profile_pic LONGTEXT")
    conn.commit()
    print("Successfully changed profile_pic column to LONGTEXT")
except Exception as e:
    print(f"Error: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
