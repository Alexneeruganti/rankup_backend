<<<<<<< HEAD
from flask import Flask, request, jsonify, g, render_template
=======
from flask import Flask, request, jsonify, g, render_template, session, redirect, url_for
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
from dotenv import load_dotenv

from werkzeug.utils import secure_filename
=======
from functools import wraps
from dotenv import load_dotenv

from werkzeug.utils import secure_filename
import uuid
>>>>>>> d9735d9379170e10cb007872f2986563967dd971

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

app = Flask(__name__, static_folder='static', static_url_path='/static')
<<<<<<< HEAD
=======
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB max upload limit
>>>>>>> d9735d9379170e10cb007872f2986563967dd971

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

<<<<<<< HEAD
=======
connection_pool = None
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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

<<<<<<< HEAD
=======

# --- Decorators for Web Protection ---
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login_page'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login_page'))
            
            user_role = session.get('role', '').upper()
            allowed_roles = [r.upper() for r in roles]
            
            if user_role not in allowed_roles:
                if user_role == 'ADMIN':
                    return redirect(url_for('admin_dashboard_page'))
                elif user_role == 'FACULTY':
                    return redirect(url_for('faculty_dashboard_page'))
                elif user_role in ['HIGHER EDUCATION', 'HIGHERSTUDENT', 'HIGHER EDUCATION STUDENT']:
                    return redirect(url_for('higher_dashboard_page'))
                else:
                    return redirect(url_for('student_dashboard_page'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

>>>>>>> d9735d9379170e10cb007872f2986563967dd971
# WEb Start
@app.route('/', methods=['GET'])
def index():
    return render_template("index.html")

<<<<<<< HEAD


# WEb End

@app.route('/forgot-password', methods=['POST'])
def forgot_password():
=======
@app.route('/careerpath', methods=['GET'])
def career():
    return render_template("careerpath.html")

@app.route('/login', methods=['GET'])
def login_page():
    return render_template("loginpage.html")

@app.route('/logout', methods=['GET'])
def logout():
    session.clear()
    return redirect(url_for('login_page'))

@app.route('/forgotpassword', methods=['GET'])
def forgot_password_page():
    return render_template("forgetpassword.html")

# --- Student Pages ---
@app.route('/student/dashboard', methods=['GET'])
def student_dashboard_page():
    return render_template("studentdash.html")

@app.route('/student/profile', methods=['GET'])
def student_profile_page():
    return render_template("studentprofile.html")

@app.route('/higher/profile', methods=['GET'])
@login_required
def higher_student_profile_page():
    return render_template("higherstudentprofile.html")

@app.route('/student/find-faculty', methods=['GET'])
def find_faculty_page():
    return render_template("findfaculty.html")

@app.route('/student/resources', methods=['GET'])
def resources_page():
    return render_template("resources.html")

@app.route('/student/compiler', methods=['GET'])
def compiler_page():
    return render_template("compiler.html")

@app.route('/student/communication', methods=['GET'])
def communication_page():
    return render_template("communication.html")

@app.route('/student/leaderboard', methods=['GET'])
def leaderboard_page():
    return render_template("rankings.html")

@app.route('/student/resume', methods=['GET'])
def resume_page():
    return render_template("resumecreate.html")

@app.route('/student/activity', methods=['GET'])
def student_activity_page():
    return render_template("studentactvity.html")



@app.route('/student/academic', methods=['GET'])
@role_required(['Higher Education', 'Higher Education Student'])
def student_academic_page():
    return render_template("higherstudentdash.html")


@app.route('/student/technical', methods=['GET'])
def technical_hub_page():
    return render_template("studenttechnical.html")

@app.route('/student/company', methods=['GET'])
def company_hub_page():
    return render_template("studentcompany.html")

@app.route('/student/coding-drill', methods=['GET'])
def coding_drill_page():
    return render_template("codingdrill.html")

@app.route('/codingdrill', methods=['GET'])
def coding_drill_redirect():
    return redirect(url_for('coding_drill_page'))

# --- Higher Education Pages ---
@app.route('/higher/dashboard', methods=['GET'])
@role_required(['Higher Education', 'Higher Education Student'])
def higher_dashboard_page():
    return render_template("higherstudentdash.html")

@app.route('/higher/mock-test', methods=['GET'])
@role_required(['Higher Education', 'Higher Education Student'])
def higher_mock_test_page():
    return render_template("higher_mocktest.html")

@app.route('/higher/leaderboard', methods=['GET'])
@role_required(['Higher Education', 'Higher Education Student'])
def higher_leaderboard_page():
    return render_template("higher_leaderboard.html")

@app.route('/higher/resources', methods=['GET'])
@role_required(['Higher Education', 'Higher Education Student'])
def higher_resources_page():
    return render_template("higher_resources.html")

# --- Faculty Pages ---
@app.route('/faculty/dashboard', methods=['GET'])
def faculty_dashboard_page():
    return render_template("facultydashboard.html")

@app.route('/faculty/profile', methods=['GET'])
def faculty_profile_page():
    return render_template("facultyprofile.html")

@app.route('/faculty/upload', methods=['GET'])
def upload_resource_page():
    return render_template("uploadresource.html")

@app.route('/faculty/academic-forge', methods=['GET'])
def faculty_academic_page():
    return render_template("academicforge.html")

@app.route('/faculty/student-activity', methods=['GET'])
def faculty_student_activity_page():
    return render_template("studentactvity.html")

@app.route('/faculty/requests', methods=['GET'])
@role_required(['Faculty'])
def faculty_requests_page():
    return render_template("facultyrequests.html")

# --- Admin Pages ---
@app.route('/admin/dashboard', methods=['GET'])
def admin_dashboard_page():
    return render_template("admindashboard.html")

@app.route('/admin/user-management', methods=['GET'])
def user_management_page():
    return render_template("usermanagement.html")

@app.route('/admin/notifications', methods=['GET'])
def admin_notifications_page():
    return render_template("adminnotificationpanel.html")

@app.route('/admin/content-hub', methods=['GET'])
def admin_content_page():
    return render_template("admincontent.html")

@app.route('/admin/test-portal', methods=['GET'])
def admin_test_portal_page():
    return render_template("admintest.html")

@app.route('/admin/rankings', methods=['GET'])
def admin_rankings_page():
    return render_template("adminrankings.html")

@app.route('/admin/config', methods=['GET'])
def admin_config_page():
    return render_template("adminconfig.html")

@app.route('/admin/profile', methods=['GET'])
def admin_profile_page():
    return render_template("adminprofile.html")

# --- Unified Dashboard Routes (Protected) ---

@app.route('/studentdash', methods=['GET'])
@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education'])
def student_dashboard():
    return render_template("studentdash.html")

@app.route('/higherstudentdash', methods=['GET'])
@role_required(['Higher Education', 'Higher Education'])
def higher_student_dashboard():
    return render_template("higherstudentdash.html")

@app.route('/facultydashboard', methods=['GET'])
@role_required(['Faculty'])
def faculty_dashboard():
    return render_template("facultydashboard.html")

@app.route('/admindashboard', methods=['GET'])
@role_required(['Admin'])
def admin_dashboard():
    return render_template("admindashboard.html")

@app.route('/studentprofile', methods=['GET'])
@login_required
def student_profile():
    return render_template("studentprofile.html")



@app.route('/placementhub', methods=['GET'])
@role_required(['Faculty'])
def placement_hub():
    return render_template("placementhub.html")

@app.route('/academicforge', methods=['GET'])
@role_required(['Faculty'])
def academic_forge():
    return render_template("academicforge.html")


@app.route('/technicalhub', methods=['GET'])
@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education'])
def technical_hub():
    return render_template("studenttechnical.html")

@app.route('/student/mock-test', methods=['GET'])
@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education'])
def student_mock_test_portal():
    return render_template("mocktest_portal.html")

@app.route('/student/take-test/<int:test_id>', methods=['GET'])
@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education'])
def student_take_test(test_id):
    return render_template("mocktest_take.html", test_id=test_id)

@app.route('/companyhub', methods=['GET'])
@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education'])
def company_hub():
    return render_template("studentcompany.html")


@app.route('/rankings', methods=['GET'])
@login_required
def rankings():
    return render_template("rankings.html")

# --- Company Questions ---

@app.route('/faculty/company-questions', methods=['GET'])
@role_required(['Faculty'])
def faculty_company_questions_page():
    return render_template("companycreate.html")

@app.route('/api/faculty/company-questions', methods=['POST'])
@role_required(['Faculty'])
def create_company_question():
    """Faculty submits a new coding question."""
    data = request.get_json()
    title = data.get('title', '').strip()
    company = data.get('company', '').strip()
    difficulty = data.get('difficulty', 'easy').strip()
    description = data.get('description', '').strip()
    constraints = data.get('constraints', '').strip()
    sample_input = data.get('sample_input', '').strip()
    sample_output = data.get('sample_output', '').strip()

    if not title or not company or not description:
        return jsonify({'error': 'Title, company, and description are required.'}), 400

    try:
        # Ensure new columns exist (silent if already present)
        for col in ["sample_input", "sample_output"]:
            try:
                cursor.execute(f"ALTER TABLE company_questions ADD COLUMN {col} TEXT")
                db.commit()
            except:
                pass

        cursor.execute("""
            INSERT INTO company_questions
            (company, title, difficulty, description, constraints, input_format, sample_input, sample_output)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (company, title, difficulty, description, constraints, sample_input, sample_input, sample_output))
        db.commit()
        return jsonify({'message': 'Question published successfully!', 'id': cursor.lastrowid})
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/faculty/company-questions/<int:question_id>', methods=['DELETE'])
@role_required(['Faculty'])
def delete_company_question(question_id):
    """Faculty deletes a company question."""
    try:
        cursor.execute("DELETE FROM company_questions WHERE id = %s", (question_id,))
        db.commit()
        
        if cursor.rowcount == 0:
            return jsonify({'error': 'Question not found.'}), 404
            
        return jsonify({'message': 'Question deleted successfully!'}), 200
    except Exception as e:
        db.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/company-questions/<int:question_id>', methods=['GET'])
@login_required
def get_single_company_question(question_id):
    """Return full details of a single company question for the compiler."""
    try:
        # Use a local dict cursor for this specific GET request
        conn = get_db()
        dict_cursor = conn.cursor(dictionary=True)
        dict_cursor.execute("SELECT * FROM company_questions WHERE id = %s", (question_id,))
        question = dict_cursor.fetchone()
        dict_cursor.close()
        
        if not question:
            return jsonify({'error': 'Question not found'}), 404
            
        # Normalize field names for frontend
        if question and 'input_format' in question and not question.get('sample_input'):
            question['sample_input'] = question.get('input_format', '')
            
        return jsonify({'question': question})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/resources', methods=['GET'])
@login_required
def resources():
    return render_template("resources.html")

@app.route('/resumecreate', methods=['GET'])
@login_required
def resume_create():
    return render_template("resumecreate.html")

@app.route('/usermanagement', methods=['GET'])
@role_required(['Admin'])
def user_management():
    return render_template("usermanagement.html")

@app.route('/admincontent', methods=['GET'])
@role_required(['Admin'])
def admin_content():
    return render_template("admincontent.html")

@app.route('/admintest', methods=['GET'])
@role_required(['Admin'])
def admin_test():
    return render_template("admintest.html")

@app.route('/adminrankings', methods=['GET'])
@role_required(['Admin'])
def admin_rankings():
    return render_template("adminrankings.html")

@app.route('/adminconfig', methods=['GET'])
@role_required(['Admin'])
def admin_config():
    return render_template("adminconfig.html")

@app.route('/adminprofile', methods=['GET'])
@role_required(['Admin'])
def admin_profile():
    return render_template("adminprofile.html")

# --- Dashboard Stats APIs ---

@app.route("/api/admin/stats", methods=["GET"])
@role_required(['Admin'])
def admin_stats():
    try:
        cursor.execute("SELECT COUNT(*) FROM users")
        users_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(DISTINCT student_id) FROM test_results")
        placed_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM mock_tests")
        mt_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM questions")
        q_count = cursor.fetchone()[0]
        tasks_count = mt_count + q_count
        return jsonify({"users": users_count, "placed": placed_count, "tasks": tasks_count}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/student/stats", methods=["GET"])
@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education'])
def student_stats():
    user_id = session['user_id']
    role = session.get('role', '')
    
    table_name = "test_results"
    if role == "Higher Education":
        table_name = "higher_edu_test_results"
        
    try:
        cursor.execute(f"""
            SELECT student_id, total_score, rank_val FROM (
                SELECT student_id, SUM(marks) as total_score, 
                RANK() OVER (ORDER BY SUM(marks) DESC) as rank_val
                FROM {table_name}
                GROUP BY student_id
            ) as rankings WHERE student_id = %s
        """, (user_id,))
        rank_info = cursor.fetchone()
        rank = rank_info[2] if rank_info else "--"
        total_score = rank_info[1] if rank_info else 0
        cursor.execute(f"SELECT COUNT(*) FROM {table_name} WHERE student_id = %s", (user_id,))
        completed_tests = cursor.fetchone()[0]
        return jsonify({"rank": rank, "score": total_score, "completed_tests": completed_tests}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# WEb End

@app.route("/api/faculty/stats", methods=["GET"])
@role_required(['Faculty'])
def api_faculty_stats():
    user_id = session.get('user_id')
    try:
        # Get pending requests count
        cursor.execute("SELECT COUNT(*) FROM join_requests WHERE faculty_id = %s AND status = 'PENDING'", (user_id,))
        pending_requests = cursor.fetchone()[0]
        
        # Get uploaded resources count
        cursor.execute("SELECT COUNT(*) FROM resources WHERE faculty_id = %s", (user_id,))
        uploaded_resources = cursor.fetchone()[0]
        
        # Get total students connected (APPROVED)
        cursor.execute("SELECT COUNT(DISTINCT student_id) FROM join_requests WHERE faculty_id = %s AND status = 'APPROVED'", (user_id,))
        connected_students = cursor.fetchone()[0]
        
        return jsonify({
            "pending_requests": pending_requests,
            "uploaded_resources": uploaded_resources,
            "connected_students": connected_students
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Session Setup ---
app.secret_key = os.getenv('SECRET_KEY', 'rankup-secret-key-2026')
app.config['SESSION_PERMANENT'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_HTTPONLY'] = True
from datetime import timedelta
app.permanent_session_lifetime = timedelta(days=7)

@app.route('/api/login', methods=['POST'])
def web_login():
    data = request.get_json()
    if not data or 'id' not in data or 'password' not in data:
        return jsonify({'error': 'Missing id or password'}), 400

    user_id_input = str(data.get('id')).strip()
    password = data.get('password')

    # Basic Validations
    if not user_id_input:
        return jsonify({'error': 'Register ID or Email is required'}), 400
    if not password or len(password) < 4:
        return jsonify({'error': 'Password must be at least 4 characters.'}), 400

    # Email format validation if input looks like an email
    if '@' in user_id_input:
        if not re.match(r"[^@]+@[^@]+\.[^@]+", user_id_input):
            return jsonify({'error': 'Invalid email format.'}), 400

    try:
        # Allow login by register_number OR email
        cursor.execute(
            "SELECT id, name, register_number, email, profile_pic, role FROM users WHERE (register_number = %s OR email = %s) AND password = %s",
            (user_id_input, user_id_input, password)
        )
        user = cursor.fetchone()

        if not user:
            return jsonify({'error': 'Invalid credentials'}), 401

        # Check Maintenance Mode
        cursor.execute("SELECT maintenance_mode FROM app_settings WHERE id = 1")
        maintenance_rec = cursor.fetchone()
        if maintenance_rec and bool(maintenance_rec[0]) and user[5].upper() != 'ADMIN':
            return jsonify({'error': 'Platform is under maintenance. Only Admins can log in.'}), 403

        # Store session
        session.permanent = True
        session['user_id']  = user[0]
        session['name']     = user[1]
        session['register_number'] = user[2]
        session['register'] = user[2]
        session['email']    = user[3]
        session['profile_pic'] = user[4] or ''
        session['role']     = user[5]

        # Role-based redirect
        role = user[5].upper()
        if role == 'ADMIN':
            redirect_url = '/admindashboard'
        elif role == 'FACULTY':
            redirect_url = '/facultydashboard'
        elif role in ['HIGHERSTUDENT', 'HIGHER EDUCATION', 'HIGHER EDUCATION STUDENT']:
            redirect_url = '/higherstudentdash'
        else:
            redirect_url = '/studentdash'

        return jsonify({'message': 'Login successful', 'redirect': redirect_url}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/users', methods=['GET'])
@app.route('/api/admin/users/legacy', methods=['GET'])
def api_admin_get_users_legacy():
    if session.get('role', '').upper() != 'ADMIN':
        return jsonify({'error': 'Unauthorized'}), 403
    try:
        cursor.execute("SELECT id, name, register_number, email, role, 'Active' as status FROM users ORDER BY id DESC")
        users = cursor.fetchall()
        # Convert tuple to dictionary
        users_list = []
        for u in users:
            users_list.append({
                'id': u[0], 'name': u[1], 'register_number': u[2],
                'email': u[3], 'role': u[4], 'status': u[5]
            })
        return jsonify({'users': users_list}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/admin/add-user', methods=['POST'])
@app.route('/api/admin/add-user', methods=['POST'])
def api_admin_add_user():
    print("--- ADD USER ENDPOINT HIT ---")
    print("Session contents:", dict(session))
    
    role = session.get('role', '')
    print(f"Session Role Found: '{role}'")
    
    if role.upper() != 'ADMIN':
        print(f"Rejecting user because role '{role.upper()}' != 'ADMIN'")
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    raw_role = data.get("role", "Student")
    if raw_role.lower() == "placement":
        role = "Placement Student"
    elif raw_role.lower() == "higher":
        role = "Higher Education"
    elif raw_role == "Student":
        if str(data.get('register_number')).lower().startswith("sse"):
            role = "Placement Student"
        elif str(data.get('register_number')).lower().startswith("h"):
            role = "Higher Education"
        else:
            role = "Student"

    else:
        role = raw_role

    try:
        # Check if user already exists
        cursor.execute("SELECT id FROM users WHERE register_number = %s OR email = %s", (data['register_number'], data['email']))
        if cursor.fetchone():
            return jsonify({"error": "User with this ID or Email already exists"}), 409

        # Insert new user with department, age, and gender
        cursor.execute("""
            INSERT INTO users (name, register_number, email, password, role, department, age, gender)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (data['name'], data['register_number'], data['email'], data['password'], role, data.get('department', ''), data.get('age'), data.get('gender')))
        
        db.commit()
        return jsonify({"message": "User added successfully"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/logout', methods=['POST', 'GET'])
def web_logout():
    session.clear()
    return jsonify({'message': 'Logged out'}), 200

@app.route('/api/me', methods=['GET'])
def get_me():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    user_id = session['user_id']
    try:
        # Fetch latest data from DB to ensure it's up to date (like department)
        cursor.execute("SELECT name, email, role, profile_pic, department FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        if not user:
            return jsonify({'error': 'User not found'}), 404
            
        return jsonify({
            'user_id':    user_id,
            'name':       user[0],
            'email':      user[1],
            'role':       user[2],
            'profile_pic':user[3] or '',
            'department': user[4] or 'Not Specified'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/resume/save', methods=['POST'])
@login_required
def api_resume_save():
    student_id = session['user_id']
    data = request.get_json()
    resume_data = json.dumps(data.get('resume_data'))
    template_name = data.get('template_name', 'minimalist')

    try:
        # Check if exists
        cursor.execute("SELECT id FROM student_resumes WHERE student_id = %s", (student_id,))
        if cursor.fetchone():
            cursor.execute("""
                UPDATE student_resumes 
                SET resume_data = %s, template_name = %s 
                WHERE student_id = %s
            """, (resume_data, template_name, student_id))
        else:
            cursor.execute("""
                INSERT INTO student_resumes (student_id, resume_data, template_name)
                VALUES (%s, %s, %s)
            """, (student_id, resume_data, template_name))
        
        db.commit()
        return jsonify({"message": "Resume saved successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route('/api/resume/me', methods=['GET'])
@login_required
def api_resume_get_me():
    student_id = session['user_id']
    try:
        cursor.execute("SELECT resume_data, template_name FROM student_resumes WHERE student_id = %s", (student_id,))
        row = cursor.fetchone()
        if not row:
            return jsonify({"resume_data": None}), 200
        
        return jsonify({
            "resume_data": json.loads(row[0]),
            "template_name": row[1]
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/resume/submit', methods=['POST'])
@login_required
def api_resume_submit():
    student_id = session['user_id']
    data = request.get_json()
    mentor_id = data.get('mentor_id')
    
    if not mentor_id:
        return jsonify({"error": "Mentor ID is required"}), 400

    try:
        # Check for existing review
        cursor.execute("SELECT id FROM resume_reviews WHERE student_id = %s AND mentor_id = %s AND status = 'PENDING'", (student_id, mentor_id))
        if cursor.fetchone():
            return jsonify({"message": "A review request is already pending with this mentor"}), 400

        cursor.execute("""
            INSERT INTO resume_reviews (student_id, mentor_id, resume_url, status)
            VALUES (%s, %s, %s, %s)
        """, (student_id, mentor_id, f"/resume/view/{student_id}", "PENDING"))
        
        db.commit()
        return jsonify({"message": "Resume submitted for review"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route('/resume/view/<int:student_id>')
@login_required
def view_student_resume(student_id):
    """Render the built resume for a student."""
    try:
        # Fetch user name for the page title/header
        cursor.execute("SELECT name FROM users WHERE id = %s", (student_id,))
        user = cursor.fetchone()
        if not user:
            return "Student not found", 404
        
        student_name = user[0]

        # Fetch resume data
        cursor.execute("SELECT resume_data, template_name FROM student_resumes WHERE student_id = %s", (student_id,))
        row = cursor.fetchone()
        if not row:
            return render_template('resume_view.html', student_name=student_name, resume_data=None, template_name='minimalist')
        
        resume_data = json.loads(row[0])
        template_name = row[1]
        
        return render_template('resume_view.html', 
                             student_name=student_name, 
                             resume_data=resume_data, 
                             template_name=template_name)
    except Exception as e:
        return str(e), 500


@app.route('/api/resume/status', methods=['GET'])
@login_required
def api_resume_status():
    student_id = session['user_id']
    try:
        cursor.execute("""
            SELECT rr.status, rr.feedback, u.name as mentor_name, rr.created_at
            FROM resume_reviews rr
            JOIN users u ON rr.mentor_id = u.id
            WHERE rr.student_id = %s
            ORDER BY rr.created_at DESC LIMIT 1
        """, (student_id,))
        row = cursor.fetchone()
        if not row:
            return jsonify({"status": "NOT_SUBMITTED"}), 200
        
        return jsonify({
            "status": row[0],
            "feedback": row[1],
            "mentor_name": row[2],
            "submitted_at": str(row[3])
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/faculty/resume-reviews')
@login_required
def faculty_resume_reviews():
    if session.get('role') != 'faculty':
        return redirect(url_for('login'))
    return render_template('faculty_resume_reviews.html')

@app.route('/api/faculty/resume-reviews', methods=['GET'])
@login_required
def api_faculty_resume_reviews():
    if session.get('role') != 'faculty':
        return jsonify({"error": "Unauthorized"}), 403
    mentor_id = session['user_id']
    try:
        cursor.execute("""
            SELECT rr.id, rr.student_id, u.name as student_name, rr.resume_url, rr.status, rr.feedback, rr.created_at
            FROM resume_reviews rr
            JOIN users u ON rr.student_id = u.id
            WHERE rr.mentor_id = %s
            ORDER BY rr.created_at DESC
        """, (mentor_id,))
        reviews = []
        base_url = request.host_url.rstrip('/')
        for row in cursor.fetchall():
            resume_url = row[3]
            # Ensure URL is absolute for app compatibility
            if resume_url.startswith('/'):
                resume_url = f"{base_url}{resume_url}"
                
            reviews.append({
                "id": row[0],
                "student_id": row[1],
                "student_name": row[2],
                "resume_url": resume_url,
                "status": row[4],
                "feedback": row[5],
                "submitted_at": row[6].strftime("%Y-%m-%d %H:%M:%S") if row[6] else ""
            })
        return jsonify({"message": "Success", "reviews": reviews}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/faculty/submit-review-feedback/<int:review_id>', methods=['POST'])
@login_required
def api_submit_review_feedback(review_id):
    if session.get('role') != 'faculty':
        return jsonify({"error": "Unauthorized"}), 403
    
    data = request.get_json()
    status = data.get('status')
    feedback = data.get('feedback')
    mentor_id = session['user_id']

    if status not in ['APPROVED', 'NEEDS_REVISION', 'REJECTED']:
        return jsonify({"error": "Invalid status"}), 400

    try:
        cursor.execute("SELECT id FROM resume_reviews WHERE id = %s AND mentor_id = %s", (review_id, mentor_id))
        if not cursor.fetchone():
            return jsonify({"error": "Review not found or unauthorized"}), 404

        cursor.execute("""
            UPDATE resume_reviews 
            SET status = %s, feedback = %s
            WHERE id = %s AND mentor_id = %s
        """, (status, feedback, review_id, mentor_id))
        
        db.commit()
        return jsonify({"message": "Feedback submitted successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@login_required # Ideally also check if the viewer is the student himself OR a mentor/faculty
def resume_view(student_id):
    try:
        cursor.execute("SELECT resume_data, template_name FROM student_resumes WHERE student_id = %s", (student_id,))
        row = cursor.fetchone()
        if not row:
            return "Resume not found", 404
        
        resume_data = json.loads(row[0])
        template_name = row[1]
        
        cursor.execute("SELECT name FROM users WHERE id = %s", (student_id,))
        student_user = cursor.fetchone()
        student_name = student_user[0] if student_user else "Student"

        return render_template("resume_view.html", resume_data=resume_data, template_name=template_name, student_name=student_name)
    except Exception as e:
        return str(e), 500
def api_upload_profile_pic_legacy():
    if 'user_id' not in session:
        return jsonify({'message': 'Unauthorized'}), 401

    data = request.get_json()
    if not data or 'profile_pic' not in data:
        return jsonify({'message': 'Profile picture data is required'}), 400

    user_id = session['user_id']
    profile_pic = data['profile_pic']

    try:
        cursor.execute("UPDATE users SET profile_pic=%s WHERE id=%s", (profile_pic, user_id))
        db.commit()
        # Important: update the session so /api/me reflects the change immediately
        session['profile_pic'] = profile_pic
        session.modified = True
        return jsonify({'message': 'Profile picture updated successfully!'}), 200
    except Exception as e:
        db.rollback()
        return jsonify({'message': f'Error updating profile picture: {str(e)}'}), 500

@app.route('/forgot-password/legacy', methods=['POST'])
def forgot_password_legacy():
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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

<<<<<<< HEAD
@app.route('/verify-otp', methods=['POST'])
def verify_otp():
=======
@app.route('/verify-otp/legacy', methods=['POST'])
def verify_otp_legacy():
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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

<<<<<<< HEAD
@app.route('/reset-password', methods=['POST'])
def reset_password():
=======
@app.route('/reset-password/legacy', methods=['POST'])
def reset_password_legacy():
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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

<<<<<<< HEAD
@app.before_request
def before_request():
    pass # Managed dynamically by LocalProxy

def get_db():
    if 'db' not in g:
=======
@app.route('/api/forgot-password', methods=['POST'])
def api_forgot_password():
    return forgot_password_legacy()

@app.route('/api/verify-otp', methods=['POST'])
def api_verify_otp():
    return verify_otp_legacy()

@app.route('/api/reset-password', methods=['POST'])
def api_reset_password():
    return reset_password_legacy()
def before_request():
    pass # Managed dynamically by LocalProxy

@app.route("/api/get-faculty", methods=["GET"])
@login_required
def api_get_faculty():
    try:
        cursor.execute("SELECT id, name, email, department, profile_pic FROM users WHERE role = 'Faculty'")
        faculty_users = cursor.fetchall()
        faculty_list = []
        for f in faculty_users:
            faculty_list.append({
                "id": f[0], "name": f[1], "email": f[2],
                "department": f[3] if f[3] else "Not Specified",
                "profile_pic": f[4]
            })
        return jsonify({"faculty": faculty_list}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/send-join-request", methods=["POST"])
@login_required
def api_send_join_request():
    data = request.get_json()
    faculty_id = data.get("faculty_id")
    request_type = data.get("request_type", "CLASS") # Default to CLASS
    student_id = session.get('user_id')
    if not faculty_id:
        return jsonify({"error": "Faculty ID is required"}), 400
    if request_type not in ['CLASS', 'MENTORSHIP']:
        return jsonify({"error": "Invalid request type"}), 400

    try:
        cursor.execute("SELECT id FROM join_requests WHERE student_id = %s AND faculty_id = %s AND request_type = %s AND status = 'PENDING'", (student_id, faculty_id, request_type))
        if cursor.fetchone():
            return jsonify({"message": f"{request_type.title()} request already sent"}), 400
        
        cursor.execute("INSERT INTO join_requests (student_id, faculty_id, status, request_type) VALUES (%s, %s, 'PENDING', %s)", (student_id, faculty_id, request_type))
        db.commit()
        return jsonify({"message": f"{request_type.title()} request sent successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/api/faculty/requests", methods=["GET"])
@role_required(['Faculty'])
def api_faculty_get_requests():
    faculty_id = session.get('user_id')
    try:
        cursor.execute("""
            SELECT jr.id, u.name, u.register_number, u.email, jr.request_type, jr.status, jr.created_at
            FROM join_requests jr
            JOIN users u ON jr.student_id = u.id
            WHERE jr.faculty_id = %s AND jr.status = 'PENDING'
            ORDER BY jr.created_at DESC
        """, (faculty_id,))
        requests_data = cursor.fetchall()
        reqs = []
        for r in requests_data:
            reqs.append({
                "id": r[0],
                "student_name": r[1],
                "register_number": r[2],
                "email": r[3],
                "request_type": r[4],
                "status": r[5],
                "created_at": str(r[6])
            })
        return jsonify({"requests": reqs}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/faculty/handle-request", methods=["POST"])
@role_required(['Faculty'])
def api_faculty_handle_request():
    data = request.get_json()
    request_id = data.get("request_id")
    action = data.get("action") # 'APPROVE' or 'REJECT'
    
    if not request_id or action not in ['APPROVE', 'REJECT']:
        return jsonify({"error": "Invalid request data"}), 400

    new_status = 'APPROVED' if action == 'APPROVE' else 'REJECTED'
    
    try:
        # Check if request belongs to this faculty
        faculty_id = session.get('user_id')
        cursor.execute("SELECT student_id FROM join_requests WHERE id = %s AND faculty_id = %s", (request_id, faculty_id))
        row = cursor.fetchone()
        if not row:
            return jsonify({"error": "Unauthorized or request not found"}), 403
        
        student_id = row[0]

        if action == 'APPROVE':
            # Check if an approved request already exists for this pair
            cursor.execute("SELECT id FROM join_requests WHERE student_id = %s AND faculty_id = %s AND status = 'APPROVED'", (student_id, faculty_id))
            if cursor.fetchone():
                # If already approved, mark current as REJECTED to avoid duplicates
                cursor.execute("UPDATE join_requests SET status = %s WHERE id = %s", ('REJECTED', request_id))
                db.commit()
                return jsonify({"message": "Student already connected. Duplicate request rejected."}), 200

        cursor.execute("UPDATE join_requests SET status = %s WHERE id = %s", (new_status, request_id))
        db.commit()
        return jsonify({"message": f"Request {new_status.lower()} successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
        
@app.route("/api/technical/questions/<topic>", methods=["GET"])
@login_required
def api_get_technical_questions(topic):
    try:
        cursor.execute("""
            SELECT id, question_text, option1, option2, option3, option4, correct_answer 
            FROM questions 
            WHERE category = %s
        """, (topic,))
        questions = cursor.fetchall()
        result = []
        for q in questions:
            result.append({
                "id": q[0],
                "question": q[1],
                "options": [q[2], q[3], q[4], q[5]],
                "answer": q[6]
            })
        return jsonify({"questions": result}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/get-resources", methods=["GET"])
@login_required
def api_get_resources():
    user_id = session.get('user_id')
    role = session.get('role', '').upper()
    faculty_only = request.args.get('faculty_only') == 'true'

    try:
        # Base query to get resources with explicit columns for consistent indexing
        cols = "id, title, description, file_link, category, resource_type, faculty_id, created_at"
        if role == 'ADMIN':
            query = f"SELECT {cols} FROM resources ORDER BY id DESC"
            cursor.execute(query)
        elif role == 'FACULTY' or faculty_only:
            query = f"SELECT {cols} FROM resources WHERE faculty_id = %s ORDER BY id DESC"
            cursor.execute(query, (user_id,))
        else: # Student roles
            query = f"""
                SELECT DISTINCT r.id, r.title, r.description, r.file_link, r.category, r.resource_type, r.faculty_id, r.created_at
                FROM resources r
                JOIN join_requests jr ON r.faculty_id = jr.faculty_id
                WHERE jr.student_id = %s AND jr.status = 'APPROVED'
                ORDER BY r.id DESC
            """
            cursor.execute(query, (user_id,))
            
        res_data = cursor.fetchall()
        resources_list = []
        for r in res_data:
            resources_list.append({
                "id": r[0], "title": r[1], "description": r[2], "file_link": r[3],
                "category": r[4], "resource_type": r[5], "faculty_id": r[6], "created_at": str(r[7])
            })
        return jsonify({"resources": resources_list}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/delete-resource/<int:resource_id>", methods=["DELETE"])
@role_required(['Faculty', 'Admin'])
def api_delete_resource(resource_id):
    user_id = session.get('user_id')
    role = session.get('role', '').upper()
    try:
        if role == 'ADMIN':
            cursor.execute("DELETE FROM resources WHERE id = %s", (resource_id,))
        else:
            # Faculty can only delete their own resources
            cursor.execute("DELETE FROM resources WHERE id = %s AND faculty_id = %s", (resource_id, user_id))
        
        db.commit()
        return jsonify({"message": "Resource deleted successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

@app.route("/api/get-rankings", methods=["GET"])
@login_required
def api_get_rankings():
    role = request.args.get("role")
    try:
        table_name = "test_results"
        if role == "Higher Education":
            table_name = "higher_edu_test_results"
            
        if role:
            cursor.execute(f"""
                SELECT u.id, u.name, u.register_number, u.profile_pic, SUM(tr.marks) as total_score
                FROM users u
                JOIN {table_name} tr ON u.id = tr.student_id
                WHERE u.role = %s
                GROUP BY u.id
                ORDER BY total_score DESC
                LIMIT 50
            """, (role,))
        else:
            cursor.execute(f"""
                SELECT u.id, u.name, u.register_number, u.profile_pic, SUM(tr.marks) as total_score
                FROM users u
                JOIN {table_name} tr ON u.id = tr.student_id
                WHERE u.role IN ('Placement Student', 'Student', 'Higher Education')
                GROUP BY u.id
                ORDER BY total_score DESC
                LIMIT 50
            """)
        rank_data = cursor.fetchall()
        rankings_list = []
        for r in rank_data:
            rankings_list.append({
                "id": r[0], "name": r[1], "register_number": r[2],
                "profile_pic": r[3], "total_score": float(r[4]) if r[4] else 0
            })
        return jsonify({"rankings": rankings_list}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def get_db():
    if 'db' not in g:
        if connection_pool is None:
            raise RuntimeError("Database connection error: Please ensure XAMPP/MySQL is running.")
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
def placement_login():
=======
@app.route("/higher-login", methods=["POST"])
@app.route("/app-login", methods=["POST"])
def app_login():
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
    data = request.get_json()

    if not data or "id" not in data or "password" not in data:
        return jsonify({"error": "Missing id or password"}), 400

<<<<<<< HEAD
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
=======
    user_id_input = str(data.get("id")).strip()
    password = data.get("password")

    # Basic Validations
    if not user_id_input:
        return jsonify({'error': 'ID or Email is required'}), 400
    if not password:
        return jsonify({'error': 'Password is required'}), 400

    # Email format validation if input looks like an email
    if '@' in user_id_input:
        if not re.match(r"[^@]+@[^@]+\.[^@]+", user_id_input):
            return jsonify({'error': 'Invalid email format.'}), 400

    try:
        # Check against 'register_number' OR 'email'
        cursor.execute("SELECT * FROM users WHERE (register_number = %s OR email = %s) AND password = %s", (user_id_input, user_id_input, password))
        user = cursor.fetchone()

        if user:
            role = user[8] # Role column index
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
            
            # Check Maintenance Mode
            cursor.execute("SELECT maintenance_mode FROM app_settings WHERE id = 1")
            maintenance_rec = cursor.fetchone()
            if maintenance_rec and bool(maintenance_rec[0]):
<<<<<<< HEAD
                if role != "Admin":
=======
                if role.upper() != "ADMIN":
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
    role = data.get("role", "Student") # Student or Faculty
=======
    raw_role = data.get("role", "Student")
    if raw_role.lower() == "placement":
        role = "Placement Student"
    elif raw_role.lower() == "higher":
        role = "Higher Education"
    elif raw_role == "Student":
        if register_id.lower().startswith("sse"):
            role = "Placement Student"
        elif register_id.lower().startswith("h"):
            role = "Higher Education"
        else:
            role = "Student"
    else:
        role = raw_role
        
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
    age = data.get("age")
    gender = data.get("gender")
    department = data.get("department")

<<<<<<< HEAD
    # VALIDATION
    if not (re.match(r"^\d{9}$", register_id) or re.match(r"(?i)^sse\d{6}$", register_id) or re.match(r"(?i)^admin\d{4}$", register_id)):
        return jsonify({"error": "Invalid ID format. Must be 9 digits, sse+6 digits, or admin+4 digits."}), 400
=======
    # VALIDATION: support sse (placement), h (higher ed), and admin prefixes
    if not (re.match(r"^\d{9}$", register_id) or 
            re.match(r"(?i)^sse\d{6}$", register_id) or 
            re.match(r"(?i)^h\d{6}$", register_id) or 
            re.match(r"(?i)^admin\d{4}$", register_id)):
        return jsonify({"error": "Invalid ID format. Must be 9 digits, sse/h+6 digits, or admin+4 digits."}), 400
>>>>>>> d9735d9379170e10cb007872f2986563967dd971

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
<<<<<<< HEAD
            SELECT cs.student_id, u.name, u.department, u.register_number, cs.joined_at 
=======
            SELECT 
                cs.student_id, 
                u.name, 
                u.department, 
                u.register_number, 
                cs.joined_at,
                COALESCE((SELECT AVG(marks * 100.0 / total_marks) FROM test_results WHERE student_id = cs.student_id), 0) as overall_score,
                COALESCE((SELECT AVG(tr.marks * 100.0 / tr.total_marks) FROM test_results tr JOIN mock_tests m ON tr.test_id = m.id WHERE tr.student_id = cs.student_id AND m.category = 'Aptitude'), 0) as aptitude_score,
                COALESCE((SELECT AVG(tr.marks * 100.0 / tr.total_marks) FROM test_results tr JOIN mock_tests m ON tr.test_id = m.id WHERE tr.student_id = cs.student_id AND m.category = 'Coding'), 0) as coding_score
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
                "joined_at": s[4].strftime("%Y-%m-%d %H:%M:%S") if s[4] else ""
=======
                "joined_at": s[4].strftime("%Y-%m-%d %H:%M:%S") if s[4] else "",
                "overall_score": float(s[5]),
                "aptitude_score": float(s[6]),
                "coding_score": float(s[7])
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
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
=======
    user_id = request.args.get("student_id") or session.get("user_id")
    role = session.get("role", "").upper()

    try:
        if role in ["ADMIN", "FACULTY"]:
            # Admins and Faculty can see all resources or their own (simplified to all for now)
            if category:
                cursor.execute("""
                    SELECT r.id, r.title, r.description, r.tags, r.resource_type, r.file_link, u.name as author_name, r.created_at, r.category
                    FROM resources r
                    JOIN users u ON r.faculty_id = u.id
                    WHERE r.category = %s
                    ORDER BY r.created_at DESC
                """, (category,))
            else:
                cursor.execute("""
                    SELECT r.id, r.title, r.description, r.tags, r.resource_type, r.file_link, u.name as author_name, r.created_at, r.category
                    FROM resources r
                    JOIN users u ON r.faculty_id = u.id
                    ORDER BY r.created_at DESC
                """)
        else:
            # Students only see resources from faculty they are connected to
            if category:
                cursor.execute("""
                    SELECT r.id, r.title, r.description, r.tags, r.resource_type, r.file_link, u.name as author_name, r.created_at, r.category
                    FROM resources r
                    JOIN users u ON r.faculty_id = u.id
                    WHERE r.category = %s AND r.faculty_id IN (
                        SELECT faculty_id FROM join_requests WHERE student_id = %s AND status = 'APPROVED'
                    )
                    ORDER BY r.created_at DESC
                """, (category, user_id))
            else:
                cursor.execute("""
                    SELECT r.id, r.title, r.description, r.tags, r.resource_type, r.file_link, u.name as author_name, r.created_at, r.category
                    FROM resources r
                    JOIN users u ON r.faculty_id = u.id
                    WHERE r.faculty_id IN (
                        SELECT faculty_id FROM join_requests WHERE student_id = %s AND status = 'APPROVED'
                    )
                    ORDER BY r.created_at DESC
                """, (user_id,))
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
        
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
<<<<<<< HEAD
        
        resume_list = []
        for r in resumes_data:
=======
        base_url = request.host_url.rstrip('/')
        resume_list = []
        for r in resumes_data:
            resume_url = r[4]
            if resume_url and resume_url.startswith('/'):
                resume_url = f"{base_url}{resume_url}"
                
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
            resume_list.append({
                "review_id": r[0],
                "student_id": r[1],
                "student_name": r[2],
                "department": r[3] if r[3] else "Not Specified",
<<<<<<< HEAD
                "resume_url": r[4],
=======
                "resume_url": resume_url,
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
        
        resume_list = []
        for r in resumes_data:
=======
        base_url = request.host_url.rstrip('/')
        resume_list = []
        for r in resumes_data:
            resume_url = r[3]
            if resume_url and resume_url.startswith('/'):
                resume_url = f"{base_url}{resume_url}"
                
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
            resume_list.append({
                "review_id": r[0],
                "mentor_id": r[1],
                "mentor_name": r[2],
<<<<<<< HEAD
                "resume_url": r[3],
=======
                "resume_url": resume_url,
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
        base_url = request.host_url.rstrip('/')
        file_url = f"{base_url}/static/uploads/{filename}"
        
        return jsonify({
            "message": "File uploaded successfully",
            "file_url": file_url
=======
        # Handle cases where request.host_url might not be what we want (e.g. behind proxy)
        # But for this app, host_url is usually fine.
        base_url = request.host_url.rstrip('/')
        file_url = f"{base_url}/static/uploads/{filename}"
        
        # Also return the filename for reference
        return jsonify({
            "message": "File uploaded successfully",
            "file_url": file_url,
            "filename": filename
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
=======

    # Ensure columns exist for Android app too
    for col in ["sample_input", "sample_output"]:
        try:
            cursor.execute(f"ALTER TABLE company_questions ADD COLUMN {col} TEXT")
            db.commit()
        except:
            pass
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
    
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
<<<<<<< HEAD
         cursor.execute("SELECT id, company, title, difficulty, description, constraints, input_format, created_at FROM company_questions ORDER BY created_at DESC")
=======
         cursor.execute("SELECT id, company, title, difficulty, description, constraints, input_format, created_at, COALESCE(sample_input, ''), COALESCE(sample_output, '') FROM company_questions ORDER BY created_at DESC")
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
                 "created_at": r[7].strftime("%Y-%m-%d %H:%M:%S") if r[7] else None
=======
                 "created_at": r[7].strftime("%Y-%m-%d %H:%M:%S") if r[7] else None,
                 "sample_input": r[8],
                 "sample_output": r[9]
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
             })
         return jsonify({"message": "Success", "questions": questions}), 200
    except Exception as e:
         return jsonify({"error": str(e)}), 500

<<<<<<< HEAD
=======
@app.route("/delete-company-question/<int:question_id>", methods=["DELETE"])
def android_delete_company_question(question_id):
    try:
        cursor.execute("DELETE FROM company_questions WHERE id = %s", (question_id,))
        db.commit()
        return jsonify({"message": "Question deleted successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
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
=======
        m_type = m.get("type", "MCQ")
        m_name = m.get("name", "General")
        if m_type == "CODING":
            prompt += f"- {m_name} (CODING MODULE): Generate {m.get('coding', 0)} coding challenges. These must be programming problems requiring code implementation.\n"
        else:
            prompt += f"- {m_name} (MCQ MODULE): Generate {m.get('easy', 0)} Easy, {m.get('medium', 0)} Medium, {m.get('hard', 0)} Hard MCQs.\n"
    
    prompt += """
    Output STRICTLY in the following JSON format as a list of objects. Do not include any markdown formatting like ```json.
    
    CRITICAL RULES:
    1. For MCQ: 'question_type' must be 'MCQ'. Options A-D must be provided.
    2. For CODING: 'question_type' must be 'CODING'. YOU MUST provide 'constraints', 'sample_input', and 'sample_output'. Correct options for coding should be null.
    3. 'question_text' should be descriptive. For coding, include a clear problem statement.
    4. 'constraints' example: "1 <= N <= 10^5", "Time Limit: 1s".
    5. 'sample_input' and 'sample_output' should be string formatted as they would appear in standard console.

    JSON Structure:
    [
        {
            "module_name": "Name of the module",
            "question_type": "MCQ" or "CODING",
            "question_text": "...",
            "option_a": "...", "option_b": "...", "option_c": "...", "option_d": "...",
            "correct_option": "A", "B", "C", or "D" (null for CODING),
            "difficulty": "EASY", "MEDIUM", or "HARD",
            "explanation": "...",
            "constraints": "...", // null for MCQ
            "sample_input": "...", // null for MCQ
            "sample_output": "..." // null for MCQ
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
         return jsonify({"error": str(e)}), 500
=======
         error_msg = str(e)
         status_code = 500
         if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
             error_msg = "Gemini API Quota Limit Reached. Please try again later or use a different API key."
             status_code = 429
         elif "API_KEY_INVALID" in error_msg:
             error_msg = "Invalid Gemini API Key. Please check your configuration."
             status_code = 401
         return jsonify({"error": error_msg}), status_code
>>>>>>> d9735d9379170e10cb007872f2986563967dd971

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
<<<<<<< HEAD
         return jsonify({"error": str(e)}), 500
=======
         error_msg = str(e)
         status_code = 500
         if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
             error_msg = "Gemini API Quota Limit Reached. Please try again later."
             status_code = 429
         elif "API_KEY_INVALID" in error_msg:
             error_msg = "Invalid Gemini API Key. Please check your configuration."
             status_code = 401
         return jsonify({"error": error_msg}), status_code
>>>>>>> d9735d9379170e10cb007872f2986563967dd971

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
<<<<<<< HEAD
            cursor.execute("SELECT id, name, email, role, status, placement_status, gender, age, department, register_number FROM users WHERE role = %s ORDER BY id DESC", (role_filter,))
=======
            role_map = {
                'student': ['Student', 'Placement Student', 'Higher Education'],
                'placement': ['Placement Student'],
                'higher': ['Higher Education']
            }
            target_roles = role_map.get(role_filter.lower(), [role_filter])
            
            format_strings = ','.join(['%s'] * len(target_roles))
            cursor.execute(f"SELECT id, name, email, role, status, placement_status, gender, age, department, register_number FROM users WHERE role IN ({format_strings}) ORDER BY id DESC", tuple(target_roles))
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
        else:
            cursor.execute("SELECT id, name, email, role, status, placement_status, gender, age, department, register_number FROM users ORDER BY id DESC")
        
        users_data = cursor.fetchall()
        user_list = []
        for u in users_data:
<<<<<<< HEAD
=======
            role = u[3]
            if role in ["Placement Student", "Higher Education"]:
                role = "Student"
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
            user_list.append({
                "id": str(u[0]),
                "name": u[1],
                "email": u[2],
<<<<<<< HEAD
                "role": u[3],
=======
                "role": role,
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score
=======
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score, u.profile_pic
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
                FROM higher_edu_test_results tr
                JOIN users u ON tr.student_id = u.id
                JOIN mock_tests mt ON tr.test_id = mt.id
                WHERE mt.category = %s
<<<<<<< HEAD
                GROUP BY u.id, u.name, u.register_number
=======
                GROUP BY u.id, u.name, u.register_number, u.profile_pic
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
                ORDER BY total_score DESC
            """, (category,))
        elif category:
            cursor.execute("""
<<<<<<< HEAD
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score
=======
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score, u.profile_pic
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
                FROM test_results tr
                JOIN users u ON tr.student_id = u.id
                JOIN mock_tests mt ON tr.test_id = mt.id
                WHERE mt.category = %s
<<<<<<< HEAD
                GROUP BY u.id, u.name, u.register_number
=======
                GROUP BY u.id, u.name, u.register_number, u.profile_pic
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
                ORDER BY total_score DESC
            """, (category,))
        else:
            # Sum all marks per student_id and sort descending
            cursor.execute("""
<<<<<<< HEAD
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score
                FROM test_results tr
                JOIN users u ON tr.student_id = u.id
                GROUP BY u.id, u.name, u.register_number
=======
                SELECT u.id, u.name, u.register_number, SUM(tr.marks) as total_score, u.profile_pic
                FROM test_results tr
                JOIN users u ON tr.student_id = u.id
                GROUP BY u.id, u.name, u.register_number, u.profile_pic
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
                ORDER BY total_score DESC
            """)
        records = cursor.fetchall()
        
        leaderboard = []
        for r in records:
            leaderboard.append({
                "student_id": r[0],
                "name": r[1],
                "register_number": r[2] if r[2] else "",
<<<<<<< HEAD
                "score": int(r[3])
=======
                "score": int(r[3]),
                "profile_pic": r[4]
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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
<<<<<<< HEAD
def admin_stats():
=======
@app.route("/admin-stats/legacy", methods=["GET"])
def admin_stats_legacy():
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
    try:
        cursor.execute("SELECT COUNT(*) FROM users")
        total_users = cursor.fetchone()[0]

<<<<<<< HEAD
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'Student'")
=======
        cursor.execute("SELECT COUNT(*) FROM users WHERE role IN ('Student', 'Placement Student', 'Higher Education')")
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
        total_students = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'Faculty'")
        total_faculty = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM resources")
        total_resources = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM announcements")
        total_announcements = cursor.fetchone()[0]

<<<<<<< HEAD
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'Student' AND placement_status = 'Placed'")
=======
        cursor.execute("SELECT COUNT(*) FROM users WHERE role IN ('Student', 'Placement Student') AND placement_status = 'Placed'")
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
        placed_students = cursor.fetchone()[0]

        placement_perc = (placed_students / total_students * 100) if total_students > 0 else 0

<<<<<<< HEAD
        return jsonify({
            "total_users": total_users,
            "placement_percentage": round(placement_perc, 1),
            "active_tasks": 12, # Still mock for now
=======
        cursor.execute("SELECT COUNT(*) FROM mock_tests")
        active_tasks = cursor.fetchone()[0]

        return jsonify({
            "total_users": total_users,
            "total_students": total_students,
            "placed_count": placed_students,
            "placement_percentage": round(placement_perc, 1),
            "active_tasks": active_tasks,
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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

<<<<<<< HEAD
@app.route("/student-stats/<int:student_id>", methods=["GET"])
def student_stats(student_id):
=======
@app.route("/student-stats/<int:student_id>/legacy", methods=["GET"])
def student_stats_legacy(student_id):
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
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

<<<<<<< HEAD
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
=======
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
>>>>>>> d9735d9379170e10cb007872f2986563967dd971
