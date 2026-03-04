import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="", 
        database="rankup"
    )
    cursor = db.cursor()
    cursor.execute("ALTER TABLE resources ADD COLUMN category VARCHAR(50) DEFAULT 'Placement'")
    db.commit()
    print("Successfully added category column to resources table.")
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if 'db' in locals() and db.is_connected():
        cursor.close()
        db.close()
