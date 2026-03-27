import mysql.connector
<<<<<<< HEAD
db = mysql.connector.connect(host='localhost',user='root',password='',database='rankup')
cursor = db.cursor()
cursor.execute("DESCRIBE users")
print("== USERS ==")
for row in cursor.fetchall():
    print(row)

cursor.execute("DESCRIBE resources")
print("== RESOURCES ==")
for row in cursor.fetchall():
    print(row)
=======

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
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
