import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Render provides DATABASE_URL, use it if available
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:
    # Render/Heroku style DATABASE_URL
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    # Fix for SQLAlchemy 1.4+ (postgres:// -> postgresql://)
    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace("postgres://", "postgresql://", 1)
else:
    # Local development - build from individual vars
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "sharp_db")
    DB_USER = os.getenv("DB_USER", "postgres")
    DB_PASS = os.getenv("DB_PASS", "")
    
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

SQLALCHEMY_TRACK_MODIFICATIONS = False
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey-change-in-production")

# Session Configuration
SESSION_TYPE = 'filesystem'
SESSION_PERMANENT = False
SESSION_USE_SIGNER = True
PERMANENT_SESSION_LIFETIME = 3600  # 1 hour
