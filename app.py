from flask import Flask, jsonify, render_template, send_from_directory
from flask_cors import CORS
from flask_migrate import Migrate
from models import db, Role, RoleEnum
import config
from controllers.auth_controller import auth_bp

app = Flask(__name__, static_folder="static", template_folder="templates")
app.config.from_object(config)
db.init_app(app)
CORS(app)
migrate = Migrate(app, db)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/auth")


# -------------------- Routes --------------------

@app.route("/")
def index():
    """Render login/register UI"""
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    """Render protected dashboard page"""
    return render_template("dashboard.html")


# Serve JS / Static
@app.route("/static/<path:filename>")
def static_files(filename):
    """Serve JS, CSS, or image files"""
    return send_from_directory(app.static_folder, filename)


# -------------------- Run --------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
