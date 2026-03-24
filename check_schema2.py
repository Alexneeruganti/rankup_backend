import mysql.connector
db = mysql.connector.connect(host='localhost',user='root',password='',database='rankup')
cursor = db.cursor()
cursor.execute("DESCRIBE users")
with open("schema_dump.txt", "w") as f:
    f.write("== USERS ==\n")
    for row in cursor.fetchall():
        f.write(str(row) + "\n")
    
    cursor.execute("DESCRIBE resources")
    f.write("== RESOURCES ==\n")
    for row in cursor.fetchall():
        f.write(str(row) + "\n")
