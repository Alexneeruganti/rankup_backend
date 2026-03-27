import mysql.connector

try:
    db = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT id, name, register_number, role FROM users WHERE role = 'Admin' OR register_number LIKE 'admin%'")
    rows = cursor.fetchall()
    
    print("Admin/Admin-like Users Found:")
    for row in rows:
        print(row)
    
    if not rows:
        print("No Admin users found.")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'db' in locals() and db.is_connected():
        db.close()
