import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'rankup')
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    
    # Check if columns exist first
    cursor.execute("DESCRIBE users")
    columns = [row[0] for row in cursor.fetchall()]
    
    if 'status' not in columns:
        print("Adding 'status' column to 'users' table...")
        cursor.execute("ALTER TABLE users ADD COLUMN status VARCHAR(20) DEFAULT 'Active'")
    else:
        print("'status' column already exists.")
        
    if 'placement_status' not in columns:
        print("Adding 'placement_status' column to 'users' table...")
        cursor.execute("ALTER TABLE users ADD COLUMN placement_status VARCHAR(50) DEFAULT 'Not Placed'")
    else:
        print("'placement_status' column already exists.")
        
    conn.commit()
    print("Migration completed successfully.")
    
except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
