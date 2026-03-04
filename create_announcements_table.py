import mysql.connector

def create_table():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="rankup"
        )
        cursor = db.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS announcements (
            id VARCHAR(255) PRIMARY KEY,
            title VARCHAR(500) NOT NULL,
            message TEXT NOT NULL,
            audience VARCHAR(100) NOT NULL,
            timestamp BIGINT NOT NULL,
            date_string VARCHAR(100) NOT NULL
        )
        """)
        db.commit()
        cursor.close()
        db.close()
        print("Table 'announcements' created successfully.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    create_table()
