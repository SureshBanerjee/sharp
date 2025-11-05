from flask import Blueprint, request, jsonify, session
from services.auth_service import AuthService
from flask import current_app
import jwt

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    role = data.get("role")

    if not username or not password or not role:
        return jsonify({"error": "Username, password, and role are required"}), 400

    response, status = AuthService.register_user(username, password, role)
    return jsonify(response), status


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    response, status = AuthService.login_user(username, password)
    
    # Store user info in session for role-based routing
    if status == 200:
        session['user_id'] = response['user']['id']
        session['username'] = response['user']['username']
        session['role'] = response['role']
        
        # Return redirect URL based on role
        role = response['role']
        if role == 'student':
            response['redirect_url'] = '/student'
        elif role == 'teacher':
            response['redirect_url'] = '/teacher'
        elif role == 'principal':
            response['redirect_url'] = '/principal'
        else:
            response['redirect_url'] = '/dashboard'
    
    return jsonify(response), status


@auth_bp.route("/verify", methods=["GET"])
def verify_token():
    """Verify a JWT token or accept a demo token for offline mode."""
    token = request.args.get('token')
    if not token:
        return jsonify({"valid": False, "error": "token required"}), 400

    # Support offline demo token for static preview
    if token == "demo-token":
        # populate a lightweight session for demo mode so protected routes work
        session['user_id'] = session.get('user_id', 0)
        session['username'] = session.get('username', 'Demo User')
        session['role'] = session.get('role', 'student')
        return jsonify({"valid": True, "user": {"username": session.get('username')}, "role": session.get('role')}), 200

    # Verify real JWT
    try:
        secret = current_app.config.get('SECRET_KEY')
        payload = jwt.decode(token, secret, algorithms=["HS256"])
        # Populate Flask session from JWT so subsequent protected endpoints can use session-based checks
        session['user_id'] = payload.get('user_id')
        session['username'] = payload.get('username')
        session['role'] = payload.get('role')
        return jsonify({"valid": True, "user": {"username": payload.get('username')}, "role": payload.get('role')}), 200
    except jwt.ExpiredSignatureError:
        return jsonify({"valid": False, "error": "token expired"}), 401
    except Exception as e:
        return jsonify({"valid": False, "error": str(e)}), 401
