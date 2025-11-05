from flask import Flask, jsonify, render_template, send_from_directory, session, redirect, url_for, request
from flask_cors import CORS
from flask_migrate import Migrate
from models import db, Role, RoleEnum
import config
import os
from controllers.auth_controller import auth_bp

app = Flask(__name__, static_folder="static", template_folder="templates")
app.config.from_object(config)
db.init_app(app)
CORS(app)
migrate = Migrate(app, db)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/auth")


# -------------------- Routes --------------------

@app.route('/', methods=["GET","POST"])
def home():
    """Render login/register UI"""
    return render_template("wlcomePage.html")

@app.route('/login', methods=["GET","POST"])
def login():
    """Render login page"""
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    """Render protected dashboard page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("dashboard.html")
@app.route("/teacher")
def teacher_dashboard():
    """Render teacher dashboard"""
    if 'user_id' not in session or session.get('role') != 'teacher':
        return redirect(url_for('login'))
    return render_template("teacher.html")


@app.route("/student")
def student_dashboard():
    """Render student dashboard"""
    if 'user_id' not in session or session.get('role') != 'student':
        return redirect(url_for('login'))
    return render_template("student.html")


@app.route("/analutics")
def analutics():
    """Render analytics page (note: template file is 'analutics.html')"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("analutics.html")


@app.route("/teacher/analytics")
def teacher_analytics():
    """Render teacher analytics page"""
    if 'user_id' not in session or session.get('role') != 'teacher':
        return redirect(url_for('login'))
    return render_template('teacherAnalytics.html')


@app.route("/teacher/students")
def teacher_students():
    """Render teacher student info page"""
    if 'user_id' not in session or session.get('role') != 'teacher':
        return redirect(url_for('login'))
    return render_template('studentInfo.html')


@app.route("/principal")
def principal_dashboard():
    """Render principal dashboard"""
    if 'user_id' not in session or session.get('role') != 'principal':
        return redirect(url_for('login'))
    return render_template("principal.html")


@app.route("/logout")
def logout():
    """Logout user and clear session"""
    session.clear()
    return redirect(url_for('login'))


@app.route("/ruti")
def ruti():
    """Render attendance/routine page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("Ruti.html")


@app.route("/attendance")
def attendance_page():
    """Render the attendance UI page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("attendance.html")


@app.route("/notifications")
def notifications():
    """Render notifications page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("notification.html")



# Serve JS / Static
@app.route("/static/<path:filename>")
def static_files(filename):
    """Serve JS, CSS, or image files"""
    return send_from_directory(app.static_folder, filename)


# -------------------- Run --------------------

if __name__ == "__main__":
    # Use PORT from environment (Render sets this) or default to 5000 for local dev
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
