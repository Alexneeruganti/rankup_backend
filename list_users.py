import mysql.connector
try:
    conn = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT id, name, role FROM users')
    rows = cursor.fetchall()
    print(f'Total Users: {len(rows)}')
    for r in rows:
        print(f"ID: {r['id']}, Name: {r['name']}, Role: {r['role']}")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
