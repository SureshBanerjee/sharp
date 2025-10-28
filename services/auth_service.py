import jwt
import datetime
from flask import current_app
from models import db, User, Role, RoleEnum


class AuthService:
    @staticmethod
    def register_user(username: str, password: str, role_name: str):
        """Register new user with role"""
        try:
            role_enum = RoleEnum(role_name.lower())
        except ValueError:
            return {"error": f"Invalid role. Choose from {[r.value for r in RoleEnum]}"}, 400

        if User.query.filter_by(username=username).first():
            return {"error": "Username already exists"}, 400

        role = Role.query.filter_by(name=role_enum).first()
        if not role:
            role = Role(name=role_enum)
            db.session.add(role)
            db.session.commit()

        user = User(username=username, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        # Optional: issue token immediately after register
        token = AuthService._generate_token(user)

        return {
            "message": "User registered successfully",
            "user": user.to_dict(),
            "token": token
        }, 201

    @staticmethod
    def login_user(username: str, password: str):
        """Authenticate user and issue JWT token"""
        user = User.query.filter_by(username=username).first()

        if not user or not user.check_password(password):
            return {"error": "Invalid username or password"}, 401

        token = AuthService._generate_token(user)

        return {
            "message": f"Welcome, {user.username}!",
            "role": user.role.name.value,
            "user": user.to_dict(),
            "token": token
        }, 200

    @staticmethod
    def _generate_token(user):
        """Generate JWT token"""
        payload = {
            "user_id": user.id,
            "username": user.username,
            "role": user.role.name.value,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=6),
            "iat": datetime.datetime.utcnow(),
        }
        secret = current_app.config["SECRET_KEY"]
        token = jwt.encode(payload, secret, algorithm="HS256")
        return token
