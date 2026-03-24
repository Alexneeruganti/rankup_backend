import mysql.connector

# Connect to the database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="rankup"
)
cursor = conn.cursor()

# Check if profile_pic column exists in users table
cursor.execute("SHOW COLUMNS FROM users LIKE 'profile_pic'")
if cursor.fetchone() is None:
    # Add the column if it doesn't exist
    print("Adding profile_pic column to users table...")
    cursor.execute("ALTER TABLE users ADD COLUMN profile_pic VARCHAR(500) DEFAULT NULL")
    conn.commit()
    print("Column added successfully.")
else:
    print("profile_pic column already exists.")

cursor.close()
conn.close()
