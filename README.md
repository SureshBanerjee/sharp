# Sharp API - School Management System

A Flask-based authentication and role management system with PostgreSQL database integration.

## Features

- **Role-Based Access Control**: Three user roles (Student, Teacher, Principal)
- **Secure Authentication**: JWT tokens and session management
- **Database**: PostgreSQL with Flask-Migrate for migrations
- **Role-Based Redirects**: 
  - Students → `/student` (student.html)
  - Teachers → `/teacher` (teacher.html)
  - Principals → `/principal` (principal.html)

## Setup Instructions

### 1. Prerequisites

- Python 3.8+
- PostgreSQL database
- pip (Python package manager)

### 2. Database Setup

1. Install PostgreSQL if not already installed
2. Create a database:
```sql
CREATE DATABASE sharp_db;
```

3. Create a `.env` file in the project root (copy from `.env.example`):
```bash
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sharp_db
DB_USER=postgres
DB_PASS=your_password_here
SECRET_KEY=your-secret-key-here
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize Database

Run migrations to create tables:
```bash
flask db upgrade
```

This will create:
- `roles` table (student, teacher, principal)
- `users` table with role relationships

### 5. Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Project Structure

```
sharp_api/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── models.py              # Database models (User, Role)
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this)
├── controllers/
│   └── auth_controller.py # Authentication endpoints
├── services/
│   └── auth_service.py    # Business logic
├── templates/
│   ├── index.html         # Login/Register page
│   ├── student.html       # Student dashboard
│   ├── teacher.html       # Teacher dashboard
│   └── principal.html     # Principal dashboard
├── static/
│   └── script.js          # Frontend JavaScript
└── migrations/            # Database migrations
```

## API Endpoints

### Authentication

**Register**
```
POST /auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "password": "secure_password",
  "role": "student"  // or "teacher" or "principal"
}
```

**Login**
```
POST /auth/login
Content-Type: application/json

{
  "username": "john_doe",
  "password": "secure_password"
}

Response includes:
- token (JWT)
- role
- redirect_url (based on role)
```

### Pages

- `/` or `/login` - Login/Register page
- `/student` - Student dashboard (requires student role)
- `/teacher` - Teacher dashboard (requires teacher role)
- `/principal` - Principal dashboard (requires principal role)
- `/logout` - Logout and clear session

## How It Works

1. **User Registration**: Users register with username, password, and role selection
2. **Login**: Users login and receive a JWT token
3. **Role-Based Redirect**: 
   - Backend checks user role in `auth_controller.py`
   - Returns appropriate `redirect_url` in login response
   - Frontend (`script.js`) redirects to the correct dashboard
4. **Session Management**: User info stored in Flask session
5. **Protected Routes**: Each dashboard checks session for proper role access

## Database Models

### User Model
- `id` - Primary key
- `username` - Unique username
- `password_hash` - Hashed password
- `role_id` - Foreign key to roles table
- `created_at`, `updated_at` - Timestamps

### Role Model
- `id` - Primary key
- `name` - Role enum (student, teacher, principal)

## Security Features

- Password hashing with Werkzeug
- JWT token authentication
- Session-based access control
- Role-based route protection
- CORS enabled for API access

## Troubleshooting

### Database Connection Issues
- Verify PostgreSQL is running
- Check `.env` credentials are correct
- Ensure database `sharp_db` exists

### Migration Issues
```bash
# Reset migrations if needed
flask db stamp head
flask db migrate -m "Initial migration"
flask db upgrade
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

## Development

To add new roles:
1. Add to `RoleEnum` in `models.py`
2. Create corresponding HTML template
3. Add route in `app.py`
4. Update redirect logic in `auth_controller.py`

## License

MIT License
