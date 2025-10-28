from flask import Flask, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from models import db, Role, RoleEnum
import config

# Import controllers
from controllers.auth_controller import auth_bp

app = Flask(__name__)
app.config.from_object(config)
db.init_app(app)
CORS(app)
migrate = Migrate(app, db)

# Register Blueprint
app.register_blueprint(auth_bp, url_prefix="/auth")

@app.route("/")
def home():
    return jsonify({"status": "Flask API with auth controller/service ready"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
