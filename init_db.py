import mysql.connector

try:
    db = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
    cursor = db.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS join_requests (
        id INT AUTO_INCREMENT PRIMARY KEY,
        student_id INT NOT NULL,
        faculty_id INT NOT NULL,
        status ENUM('PENDING', 'APPROVED', 'REJECTED') DEFAULT 'PENDING',
        request_type ENUM('MENTORSHIP', 'CLASS') NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES users(id),
        FOREIGN KEY (faculty_id) REFERENCES users(id)
    )
    """
    
    cursor.execute(create_table_query)
    db.commit()
    print("Join Requests Table Successfully Created.")

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'cursor' in locals() and cursor is not None:
        cursor.close()
    if 'db' in locals() and db.is_connected():
        db.close()
