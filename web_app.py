# DEPRECATED: This file logic has been merged into app.py. 
# Please use python app.py instead.
import os
import random
import smtplib
from email.message import EmailMessage
from flask import Flask, render_template, request, jsonify, g, session, redirect, url_for
from werkzeug.local import LocalProxy
import mysql.connector
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask App
app = Flask(__name__, static_folder='static', static_url_path='/static')
app.secret_key = os.getenv("SECRET_KEY", "rankup_web_secret_key_123")
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB max upload limit

# MySQL Connection Pool (Same database as app.py)
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "rankup"
}

connection_pool = None
try:
    connection_pool = mysql.connector.pooling.MySQLConnectionPool(
        pool_name="rankup_web_pool",
        pool_size=10,
        pool_reset_session=True,
        **db_config
    )
    print("Database connection pool created successfully.")
except mysql.connector.Error as err:
    print(f"Error creating connection pool: {err}")

def get_db():
    if 'db' not in g:
        if connection_pool is None:
            raise RuntimeError("Database connection error: Please ensure XAMPP/MySQL is running.")
        g.db = connection_pool.get_connection()
    return g.db

def get_cursor():
    if 'cursor' not in g:
        g.cursor = get_db().cursor(dictionary=True)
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

# ==========================================
# Routes for Web Templates
# ==========================================

@app.route('/login', methods=['GET'])
def login_page():
    # If user is already logged in, redirect them to their dashboard
    if 'user_id' in session:
        role = session.get('role', '')
        if role == 'Admin':
            return redirect(url_for('admin_dashboard'))
        elif role == 'Faculty':
            return redirect(url_for('faculty_dashboard'))
        elif role == 'Higher Education':
            return redirect(url_for('higher_student_dashboard'))
        else:
            return redirect(url_for('student_dashboard'))
    return render_template("loginpage.html")

@app.route('/forgotpassword', methods=['GET'])
def forgot_password_page():
    return render_template("forgetpassword.html")

# Redirect root to login
@app.route('/', methods=['GET'])
def index():
    return render_template("index.html")

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    if not data or "id" not in data or "password" not in data:
        return jsonify({"error": "Missing id or password"}), 400

    login_id = str(data.get("id")).strip()
    password = data.get("password")

    # Prefix-based role assignment logic
    expected_role_prefix = None
    if login_id.lower().startswith('admin') and len(login_id) == 9: # e.g., admin1234
        pass # It's an admin
    elif login_id.lower().startswith('sse') and len(login_id) == 9: # e.g., sse123456
        pass # It's a faculty
    elif login_id.lower().startswith('h') and len(login_id) == 10: # e.g., h123456789
        pass # It's Higher Education
    elif login_id.isdigit() and len(login_id) == 9: # e.g., 123456789
        pass # It's Placement Student
    else:
        return jsonify({"error": "Invalid ID format. Must be 9 digits (Placement), sse+6 digits (Faculty), h+9 digits (Higher Ed), or admin+4 digits (Admin)."}), 400

    try:
        # Check against 'register_number' and 'password'
        cursor.execute("SELECT * FROM users WHERE register_number = %s AND password = %s", (login_id, password))
        user = cursor.fetchone()

        if user:
            # Login successful
            user_id = user['id']
            role = user['role']
            status = user.get('status', 'Active')

            if status == 'Blocked':
                return jsonify({"error": "Your account has been blocked by the admin."}), 403

            # Check Maintenance Mode (only blocks non-admins)
            cursor.execute("SELECT maintenance_mode FROM app_settings WHERE id = 1")
            maintenance_rec = cursor.fetchone()
            if maintenance_rec and bool(maintenance_rec['maintenance_mode']):
                if role.upper() != "ADMIN":
                    return jsonify({"error": "Platform is currently under maintenance. Only Admins can log in."}), 403

            # Set Session Data
            session['user_id'] = user_id
            session['role'] = role
            session['name'] = user['name']
            session['register_number'] = user['register_number']

            # Determine Redirect Path based on actual DB role
            # (Trusting DB role, but it should match the prefix)
            redirect_url = url_for('student_dashboard')
            db_role_upper = role.upper()
            if db_role_upper == 'ADMIN':
                redirect_url = url_for('admin_dashboard')
            elif db_role_upper == 'FACULTY':
                redirect_url = url_for('faculty_dashboard')
            elif db_role_upper == 'HIGHER EDUCATION':
                redirect_url = url_for('higher_student_dashboard')

            return jsonify({
                "message": "Login successful",
                "redirect": redirect_url,
                "user": {
                    "name": user['name'],
                    "role": role
                }
            }), 200
        else:
            return jsonify({"error": "Invalid ID or password"}), 401

    except Exception as e:
        print(f"Login Error: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/logout', methods=['GET'])
def logout():
    session.clear()
    return redirect(url_for('login_page'))

# ==========================================
# Protected Route Decorator
# ==========================================
from functools import wraps

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login_page', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def role_required(roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login_page', next=request.url))
            if session.get('role') not in roles:
                # Redirect to their respective dashboard if they try to access unauthorized area
                role = session.get('role')
                if role == 'Admin':
                    return redirect(url_for('admin_dashboard'))
                elif role == 'Faculty':
                    return redirect(url_for('faculty_dashboard'))
                elif role == 'Higher Education':
                    return redirect(url_for('higher_student_dashboard'))
                else:
                    return redirect(url_for('student_dashboard'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# ==========================================
# Dashboard Routes (Protected)
# ==========================================

@app.route('/studentdash', methods=['GET'])
@role_required(['Placement Student', 'Student'])
def student_dashboard():
    return render_template("studentdash.html")
    
@app.route('/higherstudentdash', methods=['GET'])
@role_required(['Higher Education'])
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

@app.route('/facultyprofile', methods=['GET'])
@role_required(['Faculty'])
def faculty_profile():
    return render_template("facultyprofile.html")

@app.route('/careerpath', methods=['GET'])
@login_required
def career_path():
    return render_template("careerpath.html")
    
@app.route('/codingdrill', methods=['GET'])
@role_required(['Placement Student', 'Student'])
def coding_drill():
    return render_template("codingdrill.html")
    
@app.route('/compiler', methods=['GET'])
@login_required
def compiler():
    return render_template("compiler.html")
    
@app.route('/communication', methods=['GET'])
@login_required
def communication():
    return render_template("communication.html")
    
@app.route('/findfaculty', methods=['GET'])
@role_required(['Placement Student', 'Student', 'Higher Education'])
def find_faculty():
    return render_template("findfaculty.html")
    

@app.route('/academicforge', methods=['GET'])
@role_required(['Placement Student', 'Student'])
def academic_forge():
    return render_template("studentacademic.html")

@app.route('/technicalhub', methods=['GET'])
@role_required(['Placement Student', 'Student'])
def technical_hub():
    return render_template("studenttechnical.html")

@app.route('/companyhub', methods=['GET'])
@role_required(['Placement Student', 'Student'])
def company_hub():
    return render_template("studentcompany.html")

@app.route('/rankings', methods=['GET'])
@login_required
def rankings():
    return render_template("rankings.html")

@app.route('/resources', methods=['GET'])
@login_required
def resources():
    return render_template("resources.html")

@app.route('/uploadresource', methods=['GET'])
@role_required(['Admin', 'Faculty'])
def upload_resource():
    return render_template("uploadresource.html")
    
@app.route('/resumecreate', methods=['GET'])
@login_required
def resume_create():
    return render_template("resumecreate.html")

# --- Admin Specific Pages ---

@app.route('/adminnotificationpanel', methods=['GET'])
@role_required(['Admin'])
def admin_notification_panel():
    return render_template("adminnotificationpanel.html")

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

# ==========================================
# ==========================================
# API Routes for Web App
# ==========================================

# --- Admin APIs ---
@app.route("/api/admin/users", methods=["GET"])
@login_required
def admin_get_users():
    if session.get('role') != 'Admin':
        return jsonify({"error": "Unauthorized"}), 403
    
    try:
        cursor.execute("SELECT id, name, register_number, email, role, status FROM users ORDER BY created_at DESC")
        users = cursor.fetchall()
        return jsonify({"users": users}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/admin/add-user", methods=["POST"])
@login_required
def admin_add_user():
    if session.get('role') != 'Admin':
        return jsonify({"error": "Unauthorized"}), 403
    
    data = request.get_json()
    if not data or not all(k in data for k in ("name", "register_number", "email", "password", "role")):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        # Check if user already exists
        cursor.execute("SELECT id FROM users WHERE register_number = %s OR email = %s", (data['register_number'], data['email']))
        if cursor.fetchone():
            return jsonify({"error": "User with this ID or Email already exists"}), 409

        # Insert new user
        cursor.execute("""
            INSERT INTO users (name, register_number, email, password, role, status)
            VALUES (%s, %s, %s, %s, %s, 'Active')
        """, (data['name'], data['register_number'], data['email'], data['password'], data['role']))
        
        db.commit()
        return jsonify({"message": "User added successfully"}), 201

    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

# --- General User APIs ---
@app.route("/get-profile/<int:user_id>", methods=["GET"])
@login_required
def get_profile(user_id):
    try:
        cursor.execute("SELECT id, name, register_number, email, role, age, gender, department, profile_pic, phone FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()

        if user:
            return jsonify({
                "message": "Success",
                "profile": {
                    "id": user['id'],
                    "name": user['name'],
                    "register_number": user['register_number'],
                    "email": user['email'],
                    "role": user['role'],
                    "age": user['age'],
                    "gender": user['gender'],
                    "department": user['department'],
                    "profile_pic": user['profile_pic'],
                    "phone": user.get('phone', '')
                }
            }), 200
        else:
            return jsonify({"error": "User not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/me", methods=["GET"])
@login_required
def get_current_user_profile():
    # Fetch details for the currently logged-in user
    return get_profile(session['user_id'])

@app.route("/api/upload-profile-pic", methods=["POST"])
@login_required
def upload_profile_pic():
    print("----- UPLOAD PROFILE PIC ENDPOINT HIT -----")
    data = request.get_json()
    if not data or "profile_pic" not in data:
        print("Error: Profile picture data missing in payload")
        return jsonify({"message": "Profile picture data is required"}), 400

    user_id = session['user_id']
    profile_pic = data["profile_pic"]
    
    print(f"User ID doing upload: {user_id}")
    print(f"Profile pic base64 length: {len(profile_pic)}")

    try:
        print("Executing UPDATE query...")
        cursor.execute("UPDATE users SET profile_pic=%s WHERE id=%s", (profile_pic, user_id))
        db.commit()
        print("UPDATE query successful!")
        return jsonify({"message": "Profile picture updated successfully!"}), 200
    except Exception as e:
        print(f"!!! DATABASE EXCEPTION DURING UPLOAD !!! : {str(e)}")
        db.rollback()
        return jsonify({"message": f"Error updating profile picture: {str(e)}"}), 500

# --- Forgot Password APIs ---
otp_store = {}  # Temporary storage for OTPs (In production, use Redis or a DB table)

@app.route('/api/forgot-password', methods=['POST'])
def forgot_password():
    data = request.get_json()
    email = data.get('email')

    if not email:
        return jsonify({"message": "Email is required"}), 400

    cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()

    if not user:
        return jsonify({"message": "Email not found"}), 404

    # Generate 6-digit OTP
    otp = str(random.randint(100000, 999999))
    otp_store[email] = otp

    # Send OTP via Email
    try:
        msg = EmailMessage()
        msg['Subject'] = 'RankUp - Password Reset OTP'
        msg['From'] = os.getenv('EMAIL_USER')
        msg['To'] = email
        msg.set_content(f"Your OTP for password reset is: {otp}\nThis OTP is valid for a short time.")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv('EMAIL_USER'), os.getenv('EMAIL_PASS'))
            server.send_message(msg)

        return jsonify({"message": "OTP sent successfully"}), 200

    except Exception as e:
        print(f"Failed to send email: {e}")
        return jsonify({"message": "Failed to send OTP email"}), 500

@app.route('/api/verify-otp', methods=['POST'])
def verify_otp():
    data = request.get_json()
    email = data.get('email')
    otp = data.get('otp')

    if not email or not otp:
        return jsonify({"message": "Email and OTP are required"}), 400

    if otp_store.get(email) == str(otp):
        # Verification successful, but we don't clear it yet so reset password can check
        return jsonify({"message": "OTP verified successfully"}), 200
    else:
        return jsonify({"message": "Invalid or expired OTP"}), 400

@app.route('/api/reset-password', methods=['POST'])
def reset_password():
    data = request.get_json()
    email = data.get('email')
    otp = data.get('otp')
    new_password = data.get('newPassword')

    if not email or not otp or not new_password:
        return jsonify({"message": "Email, OTP, and new password are required"}), 400

    if otp_store.get(email) != str(otp):
        return jsonify({"message": "Invalid OTP. Please request a new one."}), 400

    try:
        # Note: Depending on your app.py implementation, this might need bcrypt hashing
        # For now, keeping it consistent with the plain text (or however it's currently stored)
        cursor.execute("UPDATE users SET password = %s WHERE email = %s", (new_password, email))
        db.commit()

        # Clear the OTP
        del otp_store[email]


        return jsonify({"message": "Password updated successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"message": f"Error updating password: {str(e)}"}), 500

# --- General System APIs ---

@app.route("/api/get-faculty", methods=["GET"])
@login_required
def api_get_faculty():
    try:
        cursor.execute("SELECT id, name, email, department, profile_pic FROM users WHERE role = 'Faculty' AND status = 'Active'")
        faculty = cursor.fetchall()
        return jsonify({"faculty": faculty}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/send-join-request", methods=["POST"])
@login_required
def api_send_join_request():
    data = request.get_json()
    faculty_id = data.get("faculty_id")
    student_id = session.get('user_id')

    if not faculty_id:
        return jsonify({"error": "Faculty ID is required"}), 400

    try:
        # Check if request already exists
        cursor.execute("SELECT id FROM join_requests WHERE student_id = %s AND faculty_id = %s", (student_id, faculty_id))
        if cursor.fetchone():
            return jsonify({"message": "Join request already sent"}), 400

        cursor.execute("INSERT INTO join_requests (student_id, faculty_id, status) VALUES (%s, %s, 'Pending')", (student_id, faculty_id))
        db.commit()
        return jsonify({"message": "Join request sent successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500


@app.route("/api/get-rankings", methods=["GET"])
@login_required
def api_get_rankings():
    try:
        cursor.execute("""
            SELECT u.id, u.name, u.register_number, u.profile_pic, SUM(tr.marks) as total_score
            FROM users u
            JOIN test_results tr ON u.id = tr.student_id
            WHERE u.role = 'Placement Student' OR u.role = 'Student'
            GROUP BY u.id
            ORDER BY total_score DESC
            LIMIT 50
        """)
        rankings = cursor.fetchall()
        return jsonify({"rankings": rankings}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# --- Dashboard Stats APIs ---

@app.route("/api/admin/stats", methods=["GET"])
@role_required(['Admin'])
def admin_stats():
    try:
        # User Count
        cursor.execute("SELECT COUNT(*) as cnt FROM users")
        users_count = cursor.fetchone()['cnt']
        
        # Placed Count (Placeholder logic: users who have test results)
        cursor.execute("SELECT COUNT(DISTINCT student_id) as cnt FROM test_results")
        placed_count = cursor.fetchone()['cnt']
        
        # Tasks Count (Mock tests + Questions count as a proxy for 'Tasks')
        cursor.execute("SELECT COUNT(*) as cnt FROM mock_tests")
        mt_count = cursor.fetchone()['cnt']
        cursor.execute("SELECT COUNT(*) as cnt FROM questions")
        q_count = cursor.fetchone()['cnt']
        tasks_count = mt_count + q_count
        
        return jsonify({
            "users": users_count,
            "placed": placed_count,
            "tasks": tasks_count
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/student/stats", methods=["GET"])
@role_required(['Placement Student', 'Student', 'Higher Education'])
def student_stats():
    user_id = session['user_id']
    try:
        # Personal Rank
        cursor.execute("""
            SELECT student_id, total_score, rank_val FROM (
                SELECT student_id, SUM(marks) as total_score, 
                RANK() OVER (ORDER BY SUM(marks) DESC) as rank_val
                FROM test_results
                GROUP BY student_id
            ) as rankings WHERE student_id = %s
        """, (user_id,))
        rank_info = cursor.fetchone()
        
        rank = rank_info['rank_val'] if rank_info else "--"
        total_score = rank_info['total_score'] if rank_info else 0
        
        # Completed Tests
        cursor.execute("SELECT COUNT(*) as cnt FROM test_results WHERE student_id = %s", (user_id,))
        completed_tests = cursor.fetchone()['cnt']
        
        return jsonify({
            "rank": rank,
            "score": total_score,
            "completed_tests": completed_tests
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ==========================================
# Run the application
# ==========================================
if __name__ == '__main__':
    # Run on port 5001 to not conflict with app.py on 5000
    app.run(host='0.0.0.0', port=5001, debug=True)
