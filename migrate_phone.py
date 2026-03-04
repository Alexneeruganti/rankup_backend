import mysql.connector

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "rankup"
}

def migrate():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        # Check if phone column exists
        cursor.execute("SHOW COLUMNS FROM users LIKE 'phone'")
        result = cursor.fetchone()
        
        if not result:
            print("Adding phone column to users table...")
            cursor.execute("ALTER TABLE users ADD COLUMN phone VARCHAR(15) AFTER profile_pic")
            conn.commit()
            print("Migration successful.")
        else:
            print("Phone column already exists.")
            
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error during migration: {e}")

if __name__ == "__main__":
    migrate()
