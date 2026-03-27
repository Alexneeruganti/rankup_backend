import mysql.connector

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "rankup"
}

try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    
    # Check if a test already exists
    cursor.execute("SELECT id FROM mock_tests LIMIT 1")
    if cursor.fetchone():
        print("Test already exists.")
    else:
        # Create a sample test
        cursor.execute("INSERT INTO mock_tests (faculty_id, title, duration_minutes, category) VALUES (1, 'Initial Placement Test', 20, 'Placement')")
        test_id = cursor.lastrowid
        
        # Add questions
        questions = [
            (test_id, 'CS', 'MCQ', 'What is the base case of factorial recursion?', 'n=0', 'n=1', 'n=-1', 'n=infinity', 'n=0', 'Easy', 'Basic factorial logic'),
            (test_id, 'CS', 'MCQ', 'Which data structure follows LIFO?', 'Queue', 'Stack', 'Linked List', 'Tree', 'Stack', 'Easy', 'Stack basics'),
            (test_id, 'Coding', 'CODING', 'Write a function to add two numbers.', None, None, None, None, None, 'Easy', 'Basic addition', 'None', 'None', 'None')
        ]
        
        for q in questions:
            if len(q) == 11:
                cursor.execute("""
                    INSERT INTO mock_test_questions (test_id, module_name, question_type, question_text, option_a, option_b, option_c, option_d, correct_option, difficulty, explanation)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, q)
            else:
                 cursor.execute("""
                    INSERT INTO mock_test_questions (test_id, module_name, question_type, question_text, constraints, sample_input, sample_output, difficulty, explanation)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (q[0], q[1], q[2], q[3], q[11], q[12], q[13], q[9], q[10]))
        
        conn.commit()
        print(f"Created sample test with ID: {test_id}")

    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")
