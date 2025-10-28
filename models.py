import enum
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class RoleEnum(enum.Enum):
    STUDENT = "student"
    TEACHER = "teacher"
    PRINCIPAL = "principal"


class BaseModel(db.Model):
    """Base model with timestamps"""
    __abstract__ = True

    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Role(BaseModel):
    """Role table to store available roles"""
    __tablename__ = "roles"

    name = db.Column(db.Enum(RoleEnum), unique=True, nullable=False)

    def __repr__(self):
        return f"<Role {self.name.value}>"


class User(BaseModel):
    """Single user table with FK to roles"""
    __tablename__ = "users"

    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)

    role = db.relationship("Role", backref=db.backref("users", lazy=True))

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "role": self.role.name.value if self.role else None,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
