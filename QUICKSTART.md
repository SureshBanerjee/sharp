# Quick Start Guide - Sharp API

## Step-by-Step Setup

### 1. Install PostgreSQL
Download and install PostgreSQL from https://www.postgresql.org/download/

### 2. Create Database
Open PostgreSQL command line (psql) and run:
```sql
CREATE DATABASE sharp_db;
```

Or using pgAdmin:
- Right-click on "Databases"
- Select "Create" > "Database"
- Name it "sharp_db"

### 3. Configure Environment
Copy `.env.example` to `.env` and update with your database credentials:
```bash
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sharp_db
DB_USER=postgres
DB_PASS=your_actual_password
SECRET_KEY=generate-a-random-secret-key
```

### 4. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 5. Initialize Database
Option A - Using Flask-Migrate:
```bash
flask db upgrade
```

Option B - Using init script:
```bash
python init_db.py
```

### 6. Run the Application
```bash
python app.py
```

### 7. Access the Application
Open your browser and go to: http://localhost:5000

## Testing the Login Flow

### Register Users
1. Go to http://localhost:5000/login
2. Click "Register"
3. Create accounts for each role:
   - Username: `student1`, Password: `pass123`, Role: `student`
   - Username: `teacher1`, Password: `pass123`, Role: `teacher`
   - Username: `principal1`, Password: `pass123`, Role: `principal`

### Test Login Redirects
1. Login as `student1` → Should redirect to `/student` (Student Dashboard)
2. Login as `teacher1` → Should redirect to `/teacher` (Teacher Dashboard)
3. Login as `principal1` → Should redirect to `/principal` (Principal Dashboard)

## How Role-Based Login Works

1. **User logs in** through `/login` page (index.html)
2. **JavaScript** sends credentials to `/auth/login` endpoint
3. **Backend** (auth_controller.py):
   - Validates credentials
   - Checks user role from database
   - Returns JWT token + role + redirect URL
4. **Frontend** receives response:
   - Stores token in localStorage
   - Redirects to appropriate dashboard based on role
5. **Dashboard routes** check session:
   - Verify user is logged in
   - Verify user has correct role
   - Display appropriate dashboard

## Troubleshooting

### Error: "Module not found"
```bash
pip install -r requirements.txt --upgrade
```

### Error: "Database connection failed"
- Check PostgreSQL service is running
- Verify `.env` credentials
- Test connection: `psql -U postgres -d sharp_db`

### Error: "No such table: users"
```bash
python init_db.py
# OR
flask db upgrade
```

### Port 5000 already in use
Edit `app.py` and change the port:
```python
app.run(host="0.0.0.0", port=5001, debug=True)
```

## API Testing with cURL

### Register
```bash
curl -X POST http://localhost:5000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "testpass",
    "role": "student"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "testpass"
  }'
```

## Project File Overview

| File | Purpose |
|------|---------|
| `app.py` | Main Flask app with routes |
| `models.py` | Database models (User, Role) |
| `config.py` | Configuration & DB connection |
| `controllers/auth_controller.py` | Login/Register API endpoints |
| `services/auth_service.py` | Authentication business logic |
| `static/script.js` | Frontend login handling |
| `templates/index.html` | Login/Register page |
| `templates/student.html` | Student dashboard |
| `templates/teacher.html` | Teacher dashboard |
| `templates/principal.html` | Principal dashboard |

## Next Steps

- Customize dashboards for each role
- Add more features (attendance, grades, etc.)
- Implement password reset
- Add profile management
- Deploy to production server
