import mysql.connector
conn = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
cursor = conn.cursor()
cursor.execute("UPDATE users SET placement_status = 'Placed' WHERE role IN ('Student', 'Placement Student') LIMIT 1")
conn.commit()
print('Updated 1 student to Placed')
conn.close()
