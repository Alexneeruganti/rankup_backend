import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="rankup"
    )
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SHOW VARIABLES LIKE 'max_allowed_packet'")
    result = cursor.fetchone()
    
    if result:
        size_bytes = int(result['Value'])
        size_mb = size_bytes / (1024 * 1024)
        print(f"max_allowed_packet is: {size_bytes} bytes ({size_mb:.2f} MB)")
        
        if size_mb < 16:
            print("Attempting to increase max_allowed_packet to 32MB...")
            cursor.execute("SET GLOBAL max_allowed_packet=33554432")
            conn.commit()
            print("Successfully increased max_allowed_packet!")
            
except Exception as e:
    print(f"Error checking packet size: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
