"""
Database Initialization Script
Run this script to initialize the database with default roles
"""

from app import app, db
from models import Role, RoleEnum

def init_database():
    """Initialize database with tables and default roles"""
    with app.app_context():
        # Create all tables
        print("Creating database tables...")
        db.create_all()
        
        # Check if roles already exist
        existing_roles = Role.query.all()
        if existing_roles:
            print(f"Database already initialized with {len(existing_roles)} roles")
            return
        
        # Create default roles
        print("Creating default roles...")
        roles = [
            Role(name=RoleEnum.STUDENT),
            Role(name=RoleEnum.TEACHER),
            Role(name=RoleEnum.PRINCIPAL)
        ]
        
        for role in roles:
            db.session.add(role)
        
        db.session.commit()
        print("✓ Database initialized successfully!")
        print("✓ Created roles: student, teacher, principal")

if __name__ == "__main__":
    init_database()
