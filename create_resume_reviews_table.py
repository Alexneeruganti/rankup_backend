import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="", # Update if your local MySQL has a password
        database="rankup"
    )

    cursor = db.cursor()

    create_table_sql = """
    CREATE TABLE IF NOT EXISTS resume_reviews (
        id INT AUTO_INCREMENT PRIMARY KEY,
        student_id INT NOT NULL,
        mentor_id INT NOT NULL,
        resume_url VARCHAR(500) NOT NULL,
        status VARCHAR(50) DEFAULT 'PENDING',
        feedback TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (mentor_id) REFERENCES users(id) ON DELETE CASCADE
    )
    """

    cursor.execute(create_table_sql)
    db.commit()

    print("Successfully created 'resume_reviews' table!")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'db' in locals() and db.is_connected():
        cursor.close()
        db.close()
