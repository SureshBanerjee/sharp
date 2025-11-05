"""
Setup Verification Script
Run this to verify all components are properly configured
"""

import os
import sys
from dotenv import load_dotenv

def check_environment():
    """Check if .env file exists and has required variables"""
    print("🔍 Checking environment configuration...")
    
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("   Create one from .env.example")
        return False
    
    load_dotenv()
    
    required_vars = ['DB_HOST', 'DB_NAME', 'DB_USER', 'DB_PASS', 'SECRET_KEY']
    missing = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        print(f"❌ Missing environment variables: {', '.join(missing)}")
        return False
    
    print("✅ Environment configuration OK")
    return True

def check_database_connection():
    """Check if database connection works"""
    print("\n🔍 Checking database connection...")
    
    try:
        from app import app, db
        with app.app_context():
            db.engine.connect()
        print("✅ Database connection OK")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        return False

def check_tables():
    """Check if required tables exist"""
    print("\n🔍 Checking database tables...")
    
    try:
        from app import app, db
        from models import User, Role
        
        with app.app_context():
            # Try to query tables
            role_count = Role.query.count()
            user_count = User.query.count()
            
            print(f"✅ Tables exist - Roles: {role_count}, Users: {user_count}")
            return True
    except Exception as e:
        print(f"❌ Tables not found: {str(e)}")
        print("   Run: python init_db.py")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("\n🔍 Checking Python dependencies...")
    
    required_packages = [
        'flask',
        'flask_sqlalchemy',
        'flask_cors',
        'flask_migrate',
        'psycopg2',
        'werkzeug',
        'jwt',
        'dotenv'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("   Run: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies installed")
    return True

def main():
    print("=" * 60)
    print("Sharp API - Setup Verification")
    print("=" * 60)
    
    checks = [
        check_dependencies(),
        check_environment(),
        check_database_connection(),
        check_tables()
    ]
    
    print("\n" + "=" * 60)
    if all(checks):
        print("✅ All checks passed! You're ready to run the application.")
        print("\nTo start the server, run:")
        print("   python app.py")
        print("\nThen visit: http://localhost:5000")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        sys.exit(1)
    print("=" * 60)

if __name__ == "__main__":
    main()
