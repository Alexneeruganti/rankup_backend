import mysql.connector

# Database connection configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "", # Assuming no password as per previous app.py config
    "database": "rankup"
}

def create_table():
    try:
        connection = mysql.connector.connect(**db_config)
        cursor = connection.cursor()

        create_table_query = """
        CREATE TABLE IF NOT EXISTS company_questions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            company VARCHAR(255) NOT NULL,
            title VARCHAR(255) NOT NULL,
            difficulty VARCHAR(50) NOT NULL,
            description TEXT NOT NULL,
            constraints TEXT,
            input_format TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(create_table_query)
        connection.commit()
        print("Table 'company_questions' created successfully or already exists.")

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection closed.")

if __name__ == "__main__":
    create_table()
