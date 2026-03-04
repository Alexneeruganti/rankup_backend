import mysql.connector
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
