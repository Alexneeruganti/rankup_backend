from flask import Flask, request, jsonify, g, render_template
from werkzeug.local import LocalProxy
from google import genai
import mysql.connector
import os
import json
import re
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import secrets
import random
import time
from datetime import datetime, timedelta
from dotenv import load_dotenv

from werkzeug.utils import secure_filename

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

app = Flask(__name__, static_folder='static', static_url_path='/static')

# Create uploads folder if not exists
UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Gemini Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# MySQL Connection Pool
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "rankup"
}

try:
    connection_pool = mysql.connector.pooling.MySQLConnectionPool(
        pool_name="rankup_pool",
        pool_size=10,
        pool_reset_session=True,
        **db_config
    )
except mysql.connector.Error as err:
    print(f"Error creating connection pool: {err}")

def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp_email(receiver_email, otp):
    message = MIMEText(f"Your OTP for password reset is: {otp}\nThis OTP is valid for 5 minutes.")
    message['Subject'] = "Password Reset OTP"
    message['From'] = EMAIL_USER
    message['To'] = receiver_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(EMAIL_USER, EMAIL_PASS)
    server.sendmail(EMAIL_USER, receiver_email, message.as_string())
    server.quit()

# WEb Start
@app.route('/', methods=['GET'])
def index():
    return render_template("index.html")



# WEb End

@app.route('/forgot-password', methods=['POST'])
def forgot_password():
    data = request.json
    email = data.get("email")

    # Check if user exists
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()

    if not user:
        return jsonify({"message": "Email not registered"}), 404

    otp = generate_otp()
    expiry_time = datetime.now() + timedelta(minutes=5)

    # Update OTP in users table
    cursor.execute("""
        UPDATE users 
        SET otp = %s, otp_expiry = %s 
        WHERE email = %s
    """, (otp, expiry_time, email))
    db.commit()

    send_otp_email(email, otp)

    return jsonify({"message": "OTP sent successfully"})

@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    data = request.json
    email = data.get("email")
    entered_otp = data.get("otp")

    cursor.execute("""
        SELECT otp, otp_expiry FROM users WHERE email = %s
    """, (email,))
    result = cursor.fetchone()

    if not result:
        return jsonify({"message": "User not found"}), 404

    stored_otp, expiry_time = result

    if datetime.now() > expiry_time:
        return jsonify({"message": "OTP expired"}), 400

    if entered_otp != stored_otp:
        return jsonify({"message": "Invalid OTP"}), 400

    return jsonify({"message": "OTP verified successfully"})

@app.route('/reset-password', methods=['POST'])
def reset_password():
    data = request.json
    email = data.get("email")
    new_password = data.get("new_password")

    cursor.execute("""
        UPDATE users 
        SET password = %s, otp = NULL, otp_expiry = NULL 
        WHERE email = %s
    """, (new_password, email))
    db.commit()

    return jsonify({"message": "Password updated successfully"})

@app.before_request
def before_request():
    pass # Managed dynamically by LocalProxy

def get_db():
    if 'db' not in g:
        g.db = connection_pool.get_connection()
    return g.db

def get_cursor():
    if 'cursor' not in g:
        g.cursor = get_db().cursor()
    return g.cursor

db = LocalProxy(get_db)
cursor = LocalProxy(get_cursor)

@app.teardown_request
def teardown_request(exception):
    c = g.pop('cursor', None)
    if c:
        c.close()
    d = g.pop('db', None)
    if d:
        d.close()

@app.route("/generate-questions", methods=["POST"])
def generate_questions():

    data = request.get_json()

    category = data.get("category")
    difficulty_distribution = data.get("difficulty_distribution")

    if not category or not difficulty_distribution:
        return jsonify({"error": "Missing required fields"}), 400

    hard = difficulty_distribution.get("hard", 0)
    medium = difficulty_distribution.get("medium", 0)
    easy = difficulty_distribution.get("easy", 0)

    total_questions = hard + medium + easy

    if total_questions == 0:
        return jsonify({"error": "Total questions must be greater than 0"}), 400

    # 🔥 Advanced Finetuned Prompt
    prompt = f"""
    You are an AI exam question generator.

    Generate exactly {total_questions} multiple choice questions.

    Category: {category}

    Difficulty Distribution:
    - Hard: {hard}
    - Medium: {medium}
    - Easy: {easy}

    Rules:
    - Follow EXACT difficulty distribution.
    - Each question must have:
        - difficulty (hard/medium/easy)
        - question_text
        - exactly 4 options
        - correct_answer
    - No explanations.
    - No markdown.
    - No extra text.
    - Return STRICT JSON only.
    - Do not change the structure.

    Output format:

    {{
      "category": "{category}",
      "questions": [
        {{
          "difficulty": "hard",
          "question_text": "",
          "options": ["", "", "", ""],
          "correct_answer": ""
        }}
      ]
    }}
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        ai_output = response.text.strip()

        # Remove accidental markdown if exists
        if ai_output.startswith("```"):
            ai_output = ai_output.replace("```json", "").replace("```", "").strip()

        questions_data = json.loads(ai_output)

        # Save to database (OLD TABLE WORKS)
        for q in questions_data["questions"]:
            cursor.execute("""
                INSERT INTO questions 
                (category, difficulty, question_text, option1, option2, option3, option4, correct_answer)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                category,
                q["difficulty"],
                q["question_text"],
                q["options"][0],
                q["options"][1],
                q["options"][2],
                q["options"][3],
                q["correct_answer"]
            ))

        db.commit()

        return jsonify({
            "message": "Questions generated and saved successfully",
            "data": questions_data
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/placement-login", methods=["POST"])
def placement_login():
    data = request.get_json()

    if not data or "id" not in data or "password" not in data:
        return jsonify({"error": "Missing id or password"}), 400

    student_id = str(data.get("id")).strip()
    password = data.get("password")

    # VALIDATION
    if not (re.match(r"^\d{9}$", student_id) or re.match(r"(?i)^sse\d{6}$", student_id) or re.match(r"(?i)^admin\d{4}$", student_id)):
        return jsonify({
            "error": "Invalid ID format. Must be 9 digits, sse+6 digits, or admin+4 digits."
        }), 400

    try:
        # Check against 'register_number' as the 9-digit ID identifier
        cursor.execute("SELECT * FROM users WHERE register_number = %s AND password = %s", (student_id, password))
        user = cursor.fetchone()

        if user:
            role = user[8]
            
            # Check Maintenance Mode
            cursor.execute("SELECT maintenance_mode FROM app_settings WHERE id = 1")
            maintenance_rec = cursor.fetchone()
            if maintenance_rec and bool(maintenance_rec[0]):
                if role != "Admin":
                    return jsonify({"error": "Platform is currently under maintenance. Only Admins can log in."}), 403

            return jsonify({
                "message": "Login successful",
                "user_id": user[0],
                "name": user[1],
                "register_number": user[2],
                "email": user[3],
                "role": role
            }), 200
        else:
            return jsonify({"error": "Invalid credentials"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-profile/<int:user_id>", methods=["GET"])
def get_profile(user_id):
    try:
        cursor.execute("SELECT id, name, register_number, email, role, age, gender, department, profile_pic, phone FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()

        if user:
            return jsonify({
                "message": "Success",
                "profile": {
                    "id": user[0],
                    "name": user[1],
                    "register_number": user[2],
                    "email": user[3],
                    "role": user[4],
                    "age": user[5],
                    "gender": user[6],
                    "department": user[7],
                    "profile_pic": user[8],
                    "phone": user[9] if len(user) > 9 else ""
                }
            }), 200
        else:
            return jsonify({"error": "User not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/upload-profile-pic", methods=["POST"])
def upload_profile_pic():
    if "file" not in request.files or "user_id" not in request.form:
        return jsonify({"error": "Missing file or user_id"}), 400

    file = request.files["file"]
    user_id = request.form["user_id"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if file:
        timestamp = int(time.time())
        filename = secure_filename(f"user_{user_id}_{timestamp}_{file.filename}")
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        # Depending on proxy setup, it's safer to use a relative url path, or request.host_url
        file_url = f"/static/uploads/{filename}"

        try:
            cursor.execute("UPDATE users SET profile_pic = %s WHERE id = %s", (file_url, user_id))
            db.commit()
            return jsonify({"message": "Profile picture updated", "url": file_url}), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500

@app.route("/remove-profile-pic", methods=["POST"])
def remove_profile_pic():
    data = request.get_json()
    if not data or "user_id" not in data:
        return jsonify({"error": "Missing user_id"}), 400

    user_id = data["user_id"]

    try:
        cursor.execute("UPDATE users SET profile_pic = NULL WHERE id = %s", (user_id,))
        db.commit()
        return jsonify({"message": "Profile picture removed successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/admin-add-user", methods=["POST"])
def admin_add_user():
    data = request.get_json()

    if not data or "id" not in data or "name" not in data or "password" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    register_id = str(data.get("id")).strip()
    name = data.get("name")
    email = data.get("email", "")
    password = data.get("password")
    role = data.get("role", "Student") # Student or Faculty
    age = data.get("age")
    gender = data.get("gender")
    department = data.get("department")

    # VALIDATION
    if not (re.match(r"^\d{9}$", register_id) or re.match(r"(?i)^sse\d{6}$", register_id) or re.match(r"(?i)^admin\d{4}$", register_id)):
        return jsonify({"error": "Invalid ID format. Must be 9 digits, sse+6 digits, or admin+4 digits."}), 400

    try:
        # Check if new registrations are allowed
        cursor.execute("SELECT new_registrations FROM app_settings WHERE id = 1")
        reg_rec = cursor.fetchone()
        if reg_rec and not bool(reg_rec[0]):
            return jsonify({"error": "New registrations are currently disabled by the Admin."}), 403

        # Check if user already exists
        cursor.execute("SELECT * FROM users WHERE register_number = %s", (register_id,))
        if cursor.fetchone():
            return jsonify({"error": "User with this ID already exists"}), 409

        # Insert new User
        cursor.execute(
            """INSERT INTO users 
               (name, register_number, email, password, role, age, gender, department) 
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
            (name, register_id, email, password, role, age, gender, department)
        )
        db.commit()

        return jsonify({"message": f"{role} Added Successfully"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-faculty", methods=["GET"])
def get_faculty():
    try:
        # Fetch all users where role is Faculty
        cursor.execute("SELECT id, name, department, register_number FROM users WHERE role = 'Faculty'")
        faculty_users = cursor.fetchall()
        
        faculty_list = []
        for f in faculty_users:
            faculty_list.append({
                "id": str(f[0]),
                "name": f[1],
                "department": f[2] if f[2] else "Not Specified",
                "register_number": f[3]
            })

        return jsonify({
            "message": "Success",
            "faculty": faculty_list
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/send-join-request", methods=["POST"])
def send_join_request():
    data = request.get_json()

    if not data or "student_id" not in data or "faculty_id" not in data or "request_type" not in data:
        return jsonify({"error": "Missing student_id, faculty_id, or request_type"}), 400

    student_id = data.get("student_id")
    faculty_id = data.get("faculty_id")
    request_type = data.get("request_type")

    if request_type not in ["MENTORSHIP", "CLASS"]:
        return jsonify({"error": "Invalid request_type. Must be MENTORSHIP or CLASS"}), 400

    try:
        # Check if already requested
        cursor.execute(
            "SELECT id FROM join_requests WHERE student_id = %s AND faculty_id = %s AND request_type = %s AND status = 'PENDING'",
            (student_id, faculty_id, request_type)
        )
        if cursor.fetchone():
             return jsonify({"error": "You already have a pending request of this type to this faculty."}), 409
        
        # Insert request
        cursor.execute(
            "INSERT INTO join_requests (student_id, faculty_id, request_type, status) VALUES (%s, %s, %s, 'PENDING')",
            (student_id, faculty_id, request_type)
        )
        db.commit()

        return jsonify({"message": f"{request_type.capitalize()} request sent successfully!"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-join-requests/<int:faculty_id>", methods=["GET"])
def get_join_requests(faculty_id):
    try:
        # Fetch pending requests with student details
        cursor.execute("""
            SELECT jr.id, jr.student_id, u.name, u.department, jr.request_type, jr.created_at 
            FROM join_requests jr
            JOIN users u ON jr.student_id = u.id
            WHERE jr.faculty_id = %s AND jr.status = 'PENDING'
            ORDER BY jr.created_at DESC
        """, (faculty_id,))
        
        requests_data = cursor.fetchall()
        
        req_list = []
        for r in requests_data:
            req_list.append({
                "request_id": r[0],
                "student_id": r[1],
                "student_name": r[2],
                "department": r[3] if r[3] else "Not Specified",
                "request_type": r[4],
                "created_at": r[5].strftime("%Y-%m-%d %H:%M:%S") if r[5] else ""
            })

        return jsonify({
            "message": "Success",
            "requests": req_list
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/update-join-request", methods=["POST"])
def update_join_request():
    data = request.get_json()

    if not data or "request_id" not in data or "status" not in data:
        return jsonify({"error": "Missing request_id or status"}), 400

    request_id = data.get("request_id")
    status = str(data.get("status")).upper()

    if status not in ["APPROVED", "REJECTED"]:
        return jsonify({"error": "Status must be APPROVED or REJECTED"}), 400

    try:
        # First retrieve the details of the request before updating
        cursor.execute("SELECT student_id, faculty_id, request_type FROM join_requests WHERE id = %s AND status = 'PENDING'", (request_id,))
        req_data = cursor.fetchone()
        
        if not req_data:
            return jsonify({"error": "Join request not found or not pending"}), 404
            
        student_id, faculty_id, request_type = req_data

        # Update the request status
        cursor.execute("UPDATE join_requests SET status = %s WHERE id = %s", (status, request_id))
        
        # If approved, add to respective tracking tables
        if status == "APPROVED":
            if request_type == "CLASS":
                 cursor.execute(
                     "INSERT IGNORE INTO class_students (faculty_id, student_id) VALUES (%s, %s)",
                     (faculty_id, student_id)
                 )
            elif request_type == "MENTORSHIP":
                 cursor.execute(
                     "INSERT IGNORE INTO mentees (faculty_id, student_id) VALUES (%s, %s)",
                     (faculty_id, student_id)
                 )

        db.commit()
        return jsonify({"message": f"Request {status} successfully!"}), 200

    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/get-class-students/<int:faculty_id>", methods=["GET"])
def get_class_students(faculty_id):
    try:
        cursor.execute("""
            SELECT cs.student_id, u.name, u.department, u.register_number, cs.joined_at 
            FROM class_students cs
            JOIN users u ON cs.student_id = u.id
            WHERE cs.faculty_id = %s
            ORDER BY cs.joined_at DESC
        """, (faculty_id,))
        
        students_data = cursor.fetchall()
        
        student_list = []
        for s in students_data:
            student_list.append({
                "student_id": s[0],
                "student_name": s[1],
                "department": s[2] if s[2] else "Not Specified",
                "register_number": s[3],
                "joined_at": s[4].strftime("%Y-%m-%d %H:%M:%S") if s[4] else ""
            })

        return jsonify({
            "message": "Success",
            "students": student_list
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-mentees/<int:faculty_id>", methods=["GET"])
def get_mentees(faculty_id):
    try:
        cursor.execute("""
            SELECT m.student_id, u.name, u.department, u.register_number, m.joined_at 
            FROM mentees m
            JOIN users u ON m.student_id = u.id
            WHERE m.faculty_id = %s
            ORDER BY m.joined_at DESC
        """, (faculty_id,))
        
        mentees_data = cursor.fetchall()
        
        mentee_list = []
        for m in mentees_data:
            mentee_list.append({
                "student_id": m[0],
                "student_name": m[1],
                "department": m[2] if m[2] else "Not Specified",
                "register_number": m[3],
                "joined_at": m[4].strftime("%Y-%m-%d %H:%M:%S") if m[4] else ""
            })

        return jsonify({
            "message": "Success",
            "mentees": mentee_list
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-student-mentors/<int:student_id>", methods=["GET"])
def get_student_mentors(student_id):
    try:
        cursor.execute("""
            SELECT u.id, u.name, u.email, u.department, u.profile_pic 
            FROM mentees m
            JOIN users u ON m.faculty_id = u.id
            WHERE m.student_id = %s
        """, (student_id,))
        
        mentors_data = cursor.fetchall()
        
        mentor_list = []
        for m in mentors_data:
            mentor_list.append({
                "id": str(m[0]),
                "name": m[1],
                "email": m[2],
                "department": m[3] if m[3] else "Not Specified",
                "profile_pic": m[4]
            })

        return jsonify({
            "message": "Success",
            "mentors": mentor_list
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/remove-mentee", methods=["POST"])
def remove_mentee():
    data = request.get_json()
    faculty_id = data.get("faculty_id")
    student_id = data.get("student_id")
    
    if not faculty_id or not student_id:
        return jsonify({"error": "Missing faculty_id or student_id"}), 400
        
    try:
        cursor.execute("DELETE FROM mentees WHERE faculty_id = %s AND student_id = %s", (faculty_id, student_id))
        db.commit()
        return jsonify({"message": "Mentee removed successfully"}), 200
    except Exception as e:
        if db: db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/remove-class-student", methods=["POST"])
def remove_class_student():
    data = request.get_json()
    faculty_id = data.get("faculty_id")
    student_id = data.get("student_id")
    
    if not faculty_id or not student_id:
        return jsonify({"error": "Missing faculty_id or student_id"}), 400
        
    try:
        cursor.execute("DELETE FROM class_students WHERE faculty_id = %s AND student_id = %s", (faculty_id, student_id))
        db.commit()
        return jsonify({"message": "Student removed from class successfully"}), 200
    except Exception as e:
        if db: db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/upload-resource", methods=["POST"])
def upload_resource():
    data = request.get_json()

    if not data or "faculty_id" not in data or "title" not in data or "resource_type" not in data or "file_link" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    faculty_id = data.get("faculty_id")
    title = data.get("title")
    description = data.get("description", "")
    tags = data.get("tags", "")
    category = data.get("category", "Placement") # Default to Placement if not provided
    resource_type = data.get("resource_type") # 'NOTES' or 'VIDEO'
    file_link = data.get("file_link")

    try:
        cursor.execute(
            """INSERT INTO resources 
               (faculty_id, title, description, tags, category, resource_type, file_link) 
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (faculty_id, title, description, tags, category, resource_type, file_link)
        )
        db.commit()
        return jsonify({"message": "Resource uploaded successfully!"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/get-resources", methods=["GET"])
def get_resources():
    category = request.args.get("category")
    try:
        if category:
            cursor.execute("""
                SELECT r.id, r.title, r.description, r.tags, r.resource_type, r.file_link, u.name as author_name, r.created_at, r.category
                FROM resources r
                JOIN users u ON r.faculty_id = u.id
                WHERE r.category = %s
                ORDER BY r.created_at DESC
            """, (category,))
        else:
            # Default to fetching all if no category is specified
            cursor.execute("""
                SELECT r.id, r.title, r.description, r.tags, r.resource_type, r.file_link, u.name as author_name, r.created_at, r.category
                FROM resources r
                JOIN users u ON r.faculty_id = u.id
                ORDER BY r.created_at DESC
            """)
        
        resources_data = cursor.fetchall()
        
        resource_list = []
        for r in resources_data:
            resource_list.append({
                "id": r[0],
                "title": r[1],
                "description": r[2],
                "tags": r[3],
                "resource_type": r[4],
                "file_link": r[5],
                "author": r[6],
                "created_at": r[7].strftime("%Y-%m-%d %H:%M:%S") if r[7] else "",
                "category": r[8] if len(r) > 8 else "Placement"
            })

        return jsonify({
            "message": "Success",
            "resources": resource_list
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/submit-resume", methods=["POST"])
def submit_resume():
    data = request.get_json()
    if not data or "student_id" not in data or "mentor_id" not in data or "resume_url" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    student_id = data.get("student_id")
    mentor_id = data.get("mentor_id")
    resume_url = data.get("resume_url")

    try:
        cursor.execute(
            """INSERT INTO resume_reviews (student_id, mentor_id, resume_url, status) 
               VALUES (%s, %s, %s, 'PENDING')""",
            (student_id, mentor_id, resume_url)
        )
        db.commit()
        return jsonify({"message": "Resume submitted successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-mentor-resumes/<int:mentor_id>", methods=["GET"])
def get_mentor_resumes(mentor_id):
    try:
        cursor.execute("""
            SELECT rr.id, rr.student_id, u.name, u.department, rr.resume_url, rr.status, rr.feedback, rr.created_at
            FROM resume_reviews rr
            JOIN users u ON rr.student_id = u.id
            WHERE rr.mentor_id = %s
            ORDER BY rr.created_at DESC
        """, (mentor_id,))
        
        resumes_data = cursor.fetchall()
        
        resume_list = []
        for r in resumes_data:
            resume_list.append({
                "review_id": r[0],
                "student_id": r[1],
                "student_name": r[2],
                "department": r[3] if r[3] else "Not Specified",
                "resume_url": r[4],
                "status": r[5],
                "feedback": r[6] if r[6] else "",
                "created_at": r[7].strftime("%Y-%m-%d %H:%M:%S") if r[7] else ""
            })

        return jsonify({"message": "Success", "resumes": resume_list}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get-student-resumes/<int:student_id>", methods=["GET"])
def get_student_resumes(student_id):
    try:
        cursor.execute("""
            SELECT rr.id, rr.mentor_id, u.name as mentor_name, rr.resume_url, rr.status, rr.feedback, rr.created_at
            FROM resume_reviews rr
            JOIN users u ON rr.mentor_id = u.id
            WHERE rr.student_id = %s
            ORDER BY rr.created_at DESC
        """, (student_id,))
        
        resumes_data = cursor.fetchall()
        
        resume_list = []
        for r in resumes_data:
            resume_list.append({
                "review_id": r[0],
                "mentor_id": r[1],
                "mentor_name": r[2],
                "resume_url": r[3],
                "status": r[4],
                "feedback": r[5] if r[5] else "",
                "created_at": r[6].strftime("%Y-%m-%d %H:%M:%S") if r[6] else ""
            })

        return jsonify({"message": "Success", "resumes": resume_list}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/review-resume", methods=["POST"])
def review_resume():
    data = request.get_json()
    if not data or "review_id" not in data or "status" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    review_id = data.get("review_id")
    status = data.get("status").upper()
    feedback = data.get("feedback", "")

    if status not in ["APPROVED", "CHANGES_REQUESTED"]:
        return jsonify({"error": "Invalid status"}), 400

    try:
        cursor.execute(
            "UPDATE resume_reviews SET status = %s, feedback = %s WHERE id = %s",
            (status, feedback, review_id)
        )
        db.commit()
        return jsonify({"message": f"Resume marking as {status}"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/upload-file", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file:
        filename = secure_filename(file.filename)
        # Add timestamp to prevent overwriting
        import time
        filename = f"{int(time.time())}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # Determine base URL dynamically based on request host
        base_url = request.host_url.rstrip('/')
        file_url = f"{base_url}/static/uploads/{filename}"
        
        return jsonify({
            "message": "File uploaded successfully",
            "file_url": file_url
        }), 200
        
    

@app.route("/add-company-question", methods=["POST"])
def add_company_question():
    data = request.get_json()
    if not data or "company" not in data or "title" not in data or "description" not in data:
         return jsonify({"error": "Company, title, and description are required"}), 400
         
    company = data.get("company")
    title = data.get("title")
    difficulty = data.get("difficulty", "Medium")
    description = data.get("description")
    constraints = data.get("constraints", "")
    input_format = data.get("input_format", "")
    
    try:
         cursor.execute(
             "INSERT INTO company_questions (company, title, difficulty, description, constraints, input_format) VALUES (%s, %s, %s, %s, %s, %s)",
             (company, title, difficulty, description, constraints, input_format)
         )
         db.commit()
         return jsonify({"message": "Question added successfully!"}), 201
    except Exception as e:
         db.rollback()
         return jsonify({"error": str(e)}), 500

@app.route("/get-company-questions", methods=["GET"])
def get_company_questions():
    try:
         cursor.execute("SELECT id, company, title, difficulty, description, constraints, input_format, created_at FROM company_questions ORDER BY created_at DESC")
         records = cursor.fetchall()
         questions = []
         for r in records:
             questions.append({
                 "id": r[0],
                 "company": r[1],
                 "title": r[2],
                 "difficulty": r[3],
                 "description": r[4],
                 "constraints": r[5],
                 "input_format": r[6],
                 "created_at": r[7].strftime("%Y-%m-%d %H:%M:%S") if r[7] else None
             })
         return jsonify({"message": "Success", "questions": questions}), 200
    except Exception as e:
         return jsonify({"error": str(e)}), 500

@app.route("/generate-mock-test", methods=["POST"])
def generate_mock_test():
    data = request.get_json()
    if not data or "faculty_id" not in data or "title" not in data or "duration_minutes" not in data or "modules" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    faculty_id = data.get("faculty_id")
    title = data.get("title")
    duration_minutes = data.get("duration_minutes")
    modules = data.get("modules") # e.g. [{"name": "Math", "easy": 2, "medium": 1, "hard": 0, "coding": 1}]

    total_questions = sum([m.get("easy", 0) + m.get("medium", 0) + m.get("hard", 0) + m.get("coding", 0) for m in modules])
    if total_questions == 0:
        return jsonify({"error": "Total questions must be greater than 0"}), 400

    prompt = f"""
    You are an AI generating a placement mock test. The test has {total_questions} questions.
    Requirements per module:
    """
    for m in modules:
        total_m = sum([m.get("easy", 0), m.get("medium", 0), m.get("hard", 0), m.get("coding", 0)])
        if total_m > 0:
            if str(m.get("name", "")).lower() == "coding":
                prompt += f"- {m['name']} (ALL CODING QUESTIONS): {m.get('easy', 0)} Easy Coding questions, {m.get('medium', 0)} Medium Coding questions, {m.get('hard', 0)} Hard Coding questions. Do NOT generate any MCQs for this module. Generate exclusively programming coding challenges with constraints and sample input/output test cases.\n"
            else:
                prompt += f"- {m['name']}: {m.get('easy', 0)} Easy, {m.get('medium', 0)} Medium, {m.get('hard', 0)} Hard MCQs, AND {m.get('coding', 0)} Coding questions.\n"
    
    prompt += """
    Output STRICTLY in the following JSON format as a list of objects. Do not include any markdown formatting like ```json.
    For MCQs, 'question_type' must be 'MCQ'. 
    For Coding Questions, 'question_type' must be 'CODING', and you MUST provide 'constraints', 'sample_input', and 'sample_output'. Correct options for coding should be null.
    [
        {
            "module_name": "Name of the module",
            "question_type": "MCQ", // Or CODING
            "question_text": "The question description or coding problem statement",
            "option_a": "Option A text", // null if CODING
            "option_b": "Option B text", // null if CODING
            "option_c": "Option C text", // null if CODING
            "option_d": "Option D text", // null if CODING
            "correct_option": "A", // Or B, C, D, null if CODING
            "difficulty": "EASY", // Or MEDIUM, HARD
            "explanation": "Brief explanation of the answer or optimal approach",
            "constraints": "1 <= N <= 10^5", // Required if CODING, else null
            "sample_input": "5\\n1 2 3 4 5", // Required if CODING, exactly format standard input, else null
            "sample_output": "15" // Required if CODING, exactly format standard output, else null
        }
    ]
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        
        questions_json = json.loads(response_text)
        
        cursor.execute(
            "INSERT INTO mock_tests (faculty_id, title, duration_minutes, category) VALUES (%s, %s, %s, %s)",
            (faculty_id, title, duration_minutes, "Placement")
        )
        test_id = cursor.lastrowid

        for q in questions_json:
            cursor.execute(
                '''INSERT INTO mock_test_questions 
                (test_id, module_name, question_type, question_text, option_a, option_b, option_c, option_d, correct_option, difficulty, explanation, constraints, sample_input, sample_output) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)''',
                (test_id, q.get("module_name") or "", q.get("question_type") or "MCQ", q.get("question_text") or "", 
                 q.get("option_a") or "", q.get("option_b") or "", q.get("option_c") or "", q.get("option_d") or "", 
                 q.get("correct_option") or "", q.get("difficulty") or "MEDIUM", q.get("explanation") or "",
                 q.get("constraints") or "", q.get("sample_input") or "", q.get("sample_output") or "")
            )
        
        db.commit()
        return jsonify({"message": "Mock test generated successfully!", "test_id": test_id}), 201

    except Exception as e:
         db.rollback()
         return jsonify({"error": str(e)}), 500

@app.route("/generate-academic-mock-test", methods=["POST"])
def generate_academic_mock_test():
    data = request.json
    faculty_id = data.get("faculty_id")
    title = data.get("title")
    duration_minutes = data.get("duration_minutes", 60)
    subjects = data.get("subjects", []) # List of {name, easy, medium, hard}

    if not faculty_id or not title or not subjects:
        return jsonify({"error": "Missing required fields"}), 400

    total_questions = sum([s.get("easy", 0) + s.get("medium", 0) + s.get("hard", 0) for s in subjects])

    prompt = f"""
    You are an AI generating an ACADEMIC mock exam (e.g. GATE, IELTS, DU). The test has {total_questions} questions.
    Requirements per subject:
    """
    for s in subjects:
        prompt += f"- {s['name']}: {s.get('easy', 0)} Easy, {s.get('medium', 0)} Medium, {s.get('hard', 0)} Hard MCQs.\n"
    
    prompt += """
    Output STRICTLY in the following JSON format as a list of objects. Do not include any markdown formatting like ```json.
    [
        {
            "module_name": "Name of the subject",
            "question_type": "MCQ", 
            "question_text": "The question description",
            "option_a": "Option A text",
            "option_b": "Option B text",
            "option_c": "Option C text",
            "option_d": "Option D text",
            "correct_option": "A", // Or B, C, D
            "difficulty": "EASY", // Or MEDIUM, HARD
            "explanation": "Brief explanation of the answer"
        }
    ]
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        
        questions_json = json.loads(response_text)
        
        cursor.execute(
            "INSERT INTO mock_tests (faculty_id, title, duration_minutes, category) VALUES (%s, %s, %s, %s)",
            (faculty_id, title, duration_minutes, "Higher Education")
        )
        test_id = cursor.lastrowid

        for q in questions_json:
            cursor.execute(
                '''INSERT INTO mock_test_questions 
                (test_id, module_name, question_type, question_text, option_a, option_b, option_c, option_d, correct_option, difficulty, explanation) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)''',
                (test_id, q.get("module_name") or "", "MCQ", q.get("question_text") or "", 
                 q.get("option_a") or "", q.get("option_b") or "", q.get("option_c") or "", q.get("option_d") or "", 
                 q.get("correct_option") or "", q.get("difficulty") or "MEDIUM", q.get("explanation") or "")
            )
        
        db.commit()
        return jsonify({"message": "Academic mock test generated successfully!", "test_id": test_id, "questions": questions_json}), 201

    except Exception as e:
         db.rollback()
         return jsonify({"error": str(e)}), 500

@app.route("/get-mock-tests", methods=["GET"])
def get_mock_tests():
    category = request.args.get("category")
    try:
         if category:
             cursor.execute("SELECT id, faculty_id, title, duration_minutes, created_at, category FROM mock_tests WHERE category = %s ORDER BY created_at DESC", (category,))
         else:
             cursor.execute("SELECT id, faculty_id, title, duration_minutes, created_at, category FROM mock_tests ORDER BY created_at DESC")
         records = cursor.fetchall()
         
         tests = []
         for r in records:
             tests.append({
                 "id": r[0],
                 "faculty_id": r[1],
                 "title": r[2],
                 "duration_minutes": r[3],
                 "created_at": r[4].strftime("%Y-%m-%d %H:%M:%S") if r[4] else None,
                 "category": r[5]
             })
         
         return jsonify({"message": "Success", "mock_tests": tests}), 200
    except Exception as e:
         return jsonify({"error": str(e)}), 500

@app.route("/get-mock-test-questions/<int:test_id>", methods=["GET"])
def get_mock_test_questions(test_id):
    try:
         cursor.execute("SELECT id, test_id, module_name, question_type, question_text, option_a, option_b, option_c, option_d, correct_option, difficulty, explanation, constraints, sample_input, sample_output FROM mock_test_questions WHERE test_id = %s ORDER BY RAND()", (test_id,))
         records = cursor.fetchall()
         questions = []
         for r in records:
             questions.append({
                 "id": r[0],
                 "test_id": r[1],
                 "module_name": r[2],
                 "question_type": r[3],
                 "question_text": r[4],
                 "option_a": r[5],
                 "option_b": r[6],
                 "option_c": r[7],
                 "option_d": r[8],
                 "correct_option": r[9],
                 "difficulty": r[10],
                 "explanation": r[11],
                 "constraints": r[12],
                 "sample_input": r[13],
                 "sample_output": r[14]
             })
         return jsonify({"message": "Success", "questions": questions}), 200
    except Exception as e:
         return jsonify({"error": str(e)}), 500

@app.route("/get-mock-test-coding-questions/<int:test_id>", methods=["GET"])
def get_mock_test_coding_questions(test_id):
    try:
         cursor.execute("SELECT id, test_id, module_name, question_text, difficulty, constraints, sample_input, sample_output FROM mock_test_questions WHERE test_id = %s AND question_type = 'CODING' ORDER BY RAND()", (test_id,))
         records = cursor.fetchall()
         questions = []
         for r in records:
             questions.append({
                 "id": r[0],
                 "test_id": r[1],
                 "module_name": r[2],
                 "question_text": r[3],
                 "difficulty": r[4],
                 "constraints": r[5],
                 "sample_input": r[6],
                 "sample_output": r[7]
             })
         return jsonify({"message": "Success", "questions": questions}), 200
    except Exception as e:
         return jsonify({"error": str(e)}), 500

@app.route("/delete-mock-test/<int:test_id>", methods=["DELETE"])
def delete_mock_test(test_id):
    try:
         cursor.execute("DELETE FROM mock_tests WHERE id = %s", (test_id,))
         db.commit()
         if cursor.rowcount > 0:
             return jsonify({"message": "Mock test deleted successfully"}), 200
         else:
             return jsonify({"error": "Mock test not found"}), 404
    except Exception as e:
         db.rollback()
         return jsonify({"error": str(e)}), 500

@app.route("/admin-get-users", methods=["GET"])
def admin_get_users():
    role_filter = request.args.get('role', None)
    try:
        if role_filter:
            cursor.execute("SELECT id, name, email, role, status, placement_status, gender, age, department, register_number FROM users WHERE role = %s ORDER BY id DESC", (role_filter,))
        else:
            cursor.execute("SELECT id, name, email, role, status, placement_status, gender, age, department, register_number FROM users ORDER BY id DESC")
        
        users_data = cursor.fetchall()
        user_list = []
        for u in users_data:
            user_list.append({
                "id": str(u[0]),
                "name": u[1],
                "email": u[2],
                "role": u[3],
                "status": u[4] if u[4] else "Active",
                "placement_status": u[5],
                "gender": u[6],
                "age": u[7],
                "department": u[8],
                "register_number": u[9]
            })
        return jsonify({"message": "Success", "users": user_list}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/admin-update-user-status/<user_id>", methods=["PUT"])
def admin_update_user_status(user_id):
    data = request.json
    new_status = data.get("status")
    
    if not new_status or new_status not in ["Active", "Blocked"]:
        return jsonify({"error": "Invalid status. Must be 'Active' or 'Blocked'"}), 400
        
    try:
        cursor.execute("UPDATE users SET status = %s WHERE id = %s", (new_status, user_id))
        db.commit()
        if cursor.rowcount > 0:
            return jsonify({"message": f"User status updated to {new_status}"}), 200
        else:
            return jsonify({"error": "User not found"}), 404
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/admin-reset-password/<user_id>", methods=["PUT"])
def admin_reset_password(user_id):
    data = request.json
    new_password = data.get("password")
    
    if not new_password:
        return jsonify({"error": "New password is required"}), 400
        
    try:
        # Note: Depending on existing app logic, this may need bcrypt hashing.
        # Assuming plain-text/current format for compatibility with the existing login endpoint.
        cursor.execute("UPDATE users SET password = %s WHERE id = %s", (new_password, user_id))
        db.commit()
        if cursor.rowcount > 0:
            return jsonify({"message": "Password updated successfully"}), 200
        else:
            return jsonify({"error": "User not found"}), 404
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/admin-settings", methods=["GET"])
def get_admin_settings():
    try:
         cursor.execute("SELECT aptitude_tests, coding_practice, leaderboard, learning_resources, push_notifications, email_notifications, maintenance_mode, new_registrations FROM app_settings WHERE id = 1")
         rec = cursor.fetchone()
         if not rec:
             return jsonify({"error": "Settings not found"}), 404
             
         settings = {
             "aptitude_tests": bool(rec[0]),
             "coding_practice": bool(rec[1]),
             "leaderboard": bool(rec[2]),
             "learning_resources": bool(rec[3]),
             "push_notifications": bool(rec[4]),
             "email_notifications": bool(rec[5]),
             "maintenance_mode": bool(rec[6]),
             "new_registrations": bool(rec[7])
         }
         return jsonify({"message": "Success", "settings": settings}), 200
    except Exception as e:
         return jsonify({"error": str(e)}), 500

@app.route("/admin-settings", methods=["POST"])
def update_admin_settings():
    data = request.json
    if not data:
        return jsonify({"error": "Missing payload"}), 400
        
    try:
        cursor.execute("""
            UPDATE app_settings 
            SET aptitude_tests = %s, coding_practice = %s, leaderboard = %s, learning_resources = %s,
                push_notifications = %s, email_notifications = %s, maintenance_mode = %s, new_registrations = %s
            WHERE id = 1
        """, (
            data.get("aptitude_tests", True),
            data.get("coding_practice", True),
            data.get("leaderboard", True),
            data.get("learning_resources", True),
            data.get("push_notifications", True),
            data.get("email_notifications", True),
            data.get("maintenance_mode", False),
            data.get("new_registrations", True)
        ))
        db.commit()
        return jsonify({"message": "Settings updated successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/execute-code", methods=["POST"])
def execute_code():
    data = request.json
    if not data or "language" not in data or "files" not in data:
        return jsonify({"error": "Missing required fields (language, files)"}), 400

    lang_req = data.get("language").lower()
    stdin = data.get("stdin", "")
    source = data["files"][0].get("content", "")

    # Map Piston language strings to HackerEarth language codes
    # Ref: https://www.hackerearth.com/docs/wiki/developers/v4/
    lang_map = {
        "python": "PYTHON3",
        "java": "JAVA14",
        "javascript": "JAVASCRIPT_NODE",
        "c++": "CPP14",
        "cpp": "CPP14",
        "c": "C"
    }

    he_lang = lang_map.get(lang_req, "PYTHON3")

    import requests
    import time
    
    url = "https://api.hackerearth.com/v4/partner/code-evaluation/submissions/"
    client_secret = os.environ.get("HACKEREARTH_SECRET", "0d0b8a49af6c06947e545f8f7f718cf225f052ec")
    headers = {
        "client-secret": client_secret,
        "Content-Type": "application/json"
    }
    
    payload = {
        "lang": he_lang,
        "source": source,
        "input": stdin
    }
    
    try:
        # 1. Submit Code
        res = requests.post(url, json=payload, headers=headers)
        if res.status_code != 200:
             return jsonify({"error": f"HackerEarth API Submission Error: {res.text}"}), 500
             
        res_data = res.json()
        status_url = res_data.get("status_update_url")
        
        if not status_url:
             return jsonify({"error": "Failed to get status update URL from HackerEarth"}), 500

        # 2. Poll for Completion (Max 15 seconds)
        output_text = ""
        poll_count = 0
        while poll_count < 15:
            time.sleep(1)
            poll_count += 1
            status_res = requests.get(status_url, headers=headers).json()
            compile_status = status_res.get("result", {}).get("compile_status")
            run_status = status_res.get("result", {}).get("run_status", {}).get("status")
            
            if compile_status != "OK" and compile_status != "Compiling...":
                 output_text = f"Compilation Error:\n{compile_status}"
                 break
            
            if run_status in ["AC", "CE", "MLE", "TLE", "RE"]:
                 output_url = status_res.get("result", {}).get("run_status", {}).get("output")
                 stderr = status_res.get("result", {}).get("run_status", {}).get("stderr")
                 
                 if output_url:
                      output_text = requests.get(output_url).text
                      
                 if stderr:
                      # Append any errors to the standard output
                      output_text = output_text + "\nError:\n" + requests.get(stderr).text
                      
                 break

        # 3. Wrap to Piston Response format expected by Android App
        return jsonify({
             "language": lang_req,
             "run": {
                 "stdout": output_text,
                 "output": output_text
             }
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
@app.route("/submit-test-result", methods=["POST"])
def submit_test_result():
    data = request.json
    if not data or "student_id" not in data or "test_id" not in data or "marks" not in data or "total_marks" not in data:
        return jsonify({"error": "Missing required fields"}), 400
        
    student_id = data.get("student_id")
    test_id = data.get("test_id")
    marks = data.get("marks")
    total_marks = data.get("total_marks")
    
    try:
        # Determine category to route to proper table
        cursor.execute("SELECT category FROM mock_tests WHERE id = %s", (test_id,))
        cat_rec = cursor.fetchone()
        
        table_name = "test_results" # Default to placement
        if cat_rec and cat_rec[0] == "Higher Education":
            table_name = "higher_edu_test_results"

        query = f"INSERT INTO {table_name} (student_id, test_id, marks, total_marks) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (student_id, test_id, marks, total_marks))
        db.commit()
        return jsonify({"message": "Result saved successfully"}), 201
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/test-leaderboard", methods=["GET"])
def test_leaderboard():
    category = request.args.get("category")
    try:
        if category == "Higher Education":
            cursor.execute("""
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score
                FROM higher_edu_test_results tr
                JOIN users u ON tr.student_id = u.id
                JOIN mock_tests mt ON tr.test_id = mt.id
                WHERE mt.category = %s
                GROUP BY u.id, u.name, u.register_number
                ORDER BY total_score DESC
            """, (category,))
        elif category:
            cursor.execute("""
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score
                FROM test_results tr
                JOIN users u ON tr.student_id = u.id
                JOIN mock_tests mt ON tr.test_id = mt.id
                WHERE mt.category = %s
                GROUP BY u.id, u.name, u.register_number
                ORDER BY total_score DESC
            """, (category,))
        else:
            # Sum all marks per student_id and sort descending
            cursor.execute("""
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score
                FROM test_results tr
                JOIN users u ON tr.student_id = u.id
                GROUP BY u.id, u.name, u.register_number
                ORDER BY total_score DESC
            """)
        records = cursor.fetchall()
        
        leaderboard = []
        for r in records:
            leaderboard.append({
                "student_id": r[0],
                "name": r[1],
                "register_number": r[2] if r[2] else "",
                "score": int(r[3])
            })
            
        return jsonify({"message": "Success", "leaderboard": leaderboard}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/generate-coding-drill", methods=["POST"])
def generate_coding_drill():
    data = request.json
    difficulty = data.get("difficulty", "Easy")
    
    prompt = f"""
    You are an AI generating a single programming question. The difficulty is {difficulty}.
    Output STRICTLY in the following JSON format. Do not include any formatting like ```json.
    {{
        "title": "Title of the problem",
        "description": "Full problem statement",
        "difficulty": "{difficulty}",
        "constraints": "1 <= N <= 10^5",
        "input_format": "Explanation of standard input",
        "sample_input": "Sample standard input data",
        "sample_output": "Expected matched standard output data"
    }}
    """
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
            
        drill_json = json.loads(response_text)
        return jsonify({"message": "Success", "drill": drill_json}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/admin-stats", methods=["GET"])
def admin_stats():
    try:
        cursor.execute("SELECT COUNT(*) FROM users")
        total_users = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'Student'")
        total_students = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'Faculty'")
        total_faculty = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM resources")
        total_resources = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM announcements")
        total_announcements = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'Student' AND placement_status = 'Placed'")
        placed_students = cursor.fetchone()[0]

        placement_perc = (placed_students / total_students * 100) if total_students > 0 else 0

        return jsonify({
            "total_users": total_users,
            "placement_percentage": round(placement_perc, 1),
            "active_tasks": 12, # Still mock for now
            "content_items": total_resources,
            "active_faculty": total_faculty,
            "announcements": total_announcements
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/faculty-stats/<int:faculty_id>", methods=["GET"])
def faculty_stats(faculty_id):
    try:
        # Count distinct classes/sections or subjects (using mock logic with a dynamic multiplier for now)
        cursor.execute("SELECT COUNT(DISTINCT department) FROM users")
        classes = cursor.fetchone()[0] or 2

        cursor.execute("SELECT COUNT(*) FROM mock_tests WHERE faculty_id = %s", (faculty_id,))
        active_tests = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM resume_reviews WHERE mentor_id = %s", (faculty_id,))
        submissions = cursor.fetchone()[0]

        # Count pending join requests
        cursor.execute("SELECT COUNT(*) FROM join_requests WHERE faculty_id = %s AND status = 'Pending'", (faculty_id,))
        pending_requests = cursor.fetchone()[0]

        return jsonify({
            "classes": classes,
            "active_tests": active_tests,
            "submissions": submissions,
            "pending_requests": pending_requests,
            "academic_progress": 72 # Mock for syllabus unless a syllabus table exists
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/student-stats/<int:student_id>", methods=["GET"])
def student_stats(student_id):
    try:
        cursor.execute("SELECT SUM(marks), SUM(total_marks) FROM test_results WHERE student_id = %s", (student_id,))
        result = cursor.fetchone()
        
        marks = result[0] if result[0] else 0
        total = result[1] if result[1] else 0
        
        avg_score = (marks / total * 100) if total > 0 else 0
        
        # Category scores
        cursor.execute("""
            SELECT m.category, SUM(tr.marks), SUM(tr.total_marks)
            FROM test_results tr
            JOIN mock_tests m ON tr.test_id = m.id
            WHERE tr.student_id = %s
            GROUP BY m.category
        """, (student_id,))
        rows = cursor.fetchall()
        aptitude_score = 0
        coding_score = 0
        for row in rows:
            cat = (row[0] or "").upper()
            m = row[1] or 0
            t = row[2] or 1
            if cat == "APTITUDE":
                aptitude_score = (m / t * 100)
            elif cat == "CODING":
                coding_score = (m / t * 100)

        return jsonify({
            "average_score": round(avg_score, 1),
            "aptitude_score": round(aptitude_score, 1),
            "coding_score": round(coding_score, 1),
            "training_progress": 72 # Mock static for design
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/change-password", methods=["POST"])
def change_password():
    data = request.json
    user_id = data.get("user_id")
    old_password = data.get("old_password")
    new_password = data.get("new_password")

    if not all([user_id, old_password, new_password]):
        return jsonify({"error": "Missing fields"}), 400

    try:
        cursor.execute("SELECT password FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        
        if not user or user[0] != old_password:
            return jsonify({"error": "Incorrect old password"}), 401
            
        cursor.execute("UPDATE users SET password = %s WHERE id = %s", (new_password, user_id))
        db.commit()
        return jsonify({"message": "Password changed successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/add-announcement", methods=["POST"])
def add_announcement():
    data = request.json
    if not data or "id" not in data or "title" not in data or "message" not in data or "audience" not in data or "timestamp" not in data or "date_string" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        cursor.execute(
            """INSERT INTO announcements (id, title, message, audience, timestamp, date_string)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (data["id"], data["title"], data["message"], data["audience"], data["timestamp"], data["date_string"])
        )
        db.commit()
        return jsonify({"message": "Announcement added successfully"}), 201
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/get-announcements", methods=["GET"])
def get_announcements():
    category = request.args.get("category")
    try:
        if category:
            cursor.execute("SELECT id, title, message, audience, timestamp, date_string FROM announcements WHERE audience = 'All Users' OR audience = %s ORDER BY timestamp DESC", (category,))
        else:
            cursor.execute("SELECT id, title, message, audience, timestamp, date_string FROM announcements ORDER BY timestamp DESC")
        
        records = cursor.fetchall()
        announcements = []
        for r in records:
            announcements.append({
                "id": r[0],
                "title": r[1],
                "message": r[2],
                "audience": r[3],
                "timestamp": r[4],
                "date_string": r[5]
            })
        return jsonify({"message": "Success", "announcements": announcements}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/post-testimonial", methods=["POST"])
def post_testimonial():
    data = request.json
    if not data or "student_id" not in data or "content" not in data:
        return jsonify({"error": "Missing student_id or content"}), 400

    student_id = data.get("student_id")
    content = data.get("content")

    try:
        # 1. Insert into testimonials table
        cursor.execute(
            "INSERT INTO testimonials (student_id, content) VALUES (%s, %s)",
            (student_id, content)
        )
        testimonial_id = cursor.lastrowid

        # 2. Fetch student name
        cursor.execute("SELECT name FROM users WHERE id = %s", (student_id,))
        user_record = cursor.fetchone()
        student_name = user_record[0] if user_record else "Unknown Student"

        # 3. Create an announcement (notification)
        import uuid
        announcement_id = str(uuid.uuid4())
        title = f"Testimony by {student_name}"
        timestamp = int(time.time() * 1000)
        date_string = datetime.now().strftime("%d %b %Y, %I:%M %p")

        cursor.execute(
            """INSERT INTO announcements (id, title, message, audience, timestamp, date_string)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (announcement_id, title, content, "All Users", timestamp, date_string)
        )

        db.commit()
        return jsonify({"message": "Testimonial posted and notification sent!", "id": testimonial_id}), 201

    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/get-communication-exercises", methods=["GET"])
def get_communication_exercises():
    try:
        cursor.execute("SELECT id, type, paragraph, question, option_a, option_b, option_c, option_d, answer, created_at FROM communication_exercises ORDER BY created_at DESC")
        records = cursor.fetchall()
        
        exercises = []
        for r in records:
            exercises.append({
                "id": r[0],
                "type": r[1],
                "paragraph": r[2],
                "question": r[3],
                "option_a": r[4], "option_b": r[5], "option_c": r[6], "option_d": r[7],
                "answer": r[8],
                "created_at": r[9].strftime("%Y-%m-%d %H:%M:%S") if r[9] else None
            })
        return jsonify({"message": "Success", "exercises": exercises}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/add-communication-exercise", methods=["POST"])
def add_communication_exercise():
    data = request.json
    required = ["type", "question", "answer"]
    
    if not data or not all(k in data for k in required):
        return jsonify({"error": "Missing required fields (type, question, answer)"}), 400

    try:
        query = """INSERT INTO communication_exercises 
                   (type, paragraph, question, option_a, option_b, option_c, option_d, answer) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        values = (data.get("type"), data.get("paragraph"), data.get("question"), 
                  data.get("option_a"), data.get("option_b"), data.get("option_c"), data.get("option_d"), 
                  data.get("answer"))
        
        cursor.execute(query, values)
        db.commit()
        return jsonify({"message": "Exercise added successfully!", "id": cursor.lastrowid}), 201
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/delete-resource/<int:resource_id>", methods=["DELETE"])
def delete_resource(resource_id):
    try:
        cursor.execute("DELETE FROM resources WHERE id = %s", (resource_id,))
        db.commit()
        return jsonify({"message": "Resource deleted successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
