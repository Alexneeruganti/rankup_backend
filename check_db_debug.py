import mysql.connector

def check_db():
    try:
        conn = mysql.connector.connect(host='localhost', user='root', password='', database='rankup')
        cursor = conn.cursor(dictionary=True)
        
        # Check counts matching backend logic
        cursor.execute("SELECT COUNT(*) as count FROM users WHERE role IN ('Student', 'Placement Student', 'Higher Education')")
        total_students = cursor.fetchone()['count']
        
        cursor.execute("SELECT role, count(*) as count FROM users GROUP BY role")
        role_counts = cursor.fetchall()
        
        print(f"Total Combined Students (as per backend logic): {total_students}")
        print("Role Breakdown:")
        for r in role_counts:
            print(f" - {r['role']}: {r['count']}")
            
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_db()
