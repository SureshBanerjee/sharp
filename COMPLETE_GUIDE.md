# 🎓 Sharp API - Complete Setup & Usage Guide

## ✨ What Was Changed

Your Flask application now has **complete role-based authentication** with automatic redirects!

### 📋 Summary of Changes

#### 1. **Backend (app.py)**
- ✅ Added session management imports
- ✅ Created 3 role-specific routes:
  - `/student` → Student Dashboard
  - `/teacher` → Teacher Dashboard  
  - `/principal` → Principal Dashboard
- ✅ Added session-based protection (must be logged in with correct role)
- ✅ Added `/logout` route

#### 2. **Authentication (auth_controller.py)**
- ✅ Stores user session on successful login
- ✅ Returns role-based `redirect_url` in login response
- ✅ Automatic role detection from database

#### 3. **Frontend (script.js)**
- ✅ Stores user role in localStorage
- ✅ Automatically redirects to correct dashboard based on role
- ✅ No more manual redirect selection!

#### 4. **Login Form (index.html)**
- ✅ Fixed role dropdown (id="role" added)
- ✅ Works with JavaScript properly now

#### 5. **Configuration (config.py)**
- ✅ Added default values for database connection
- ✅ Added session configuration
- ✅ Enhanced security settings

---

## 🚀 How to Run

### Step 1: Install Dependencies (if needed)
```powershell
pip install -r requirements.txt
```

### Step 2: Initialize Database (if not already done)
```powershell
python init_db.py
```

### Step 3: Verify Setup (optional but recommended)
```powershell
python verify_setup.py
```

### Step 4: Run the Application
```powershell
python app.py
```

### Step 5: Open in Browser
Navigate to: **http://localhost:5000/login**

---

## 🎯 How Login Works Now

### Registration
1. Go to http://localhost:5000/login
2. Click **"Register"**
3. Fill in:
   - Username: `student1`
   - Password: `password123`
   - Role: Select **"Student"**
4. Click Register

### Login - Automatic Redirect
1. Enter username: `student1`
2. Enter password: `password123`
3. Select role: **Student**
4. Click **Login**
5. ✨ **Automatically redirects to `/student` dashboard!**

### Different Roles Redirect to Different Pages:

| Role | Redirect URL | Dashboard |
|------|-------------|-----------|
| **Student** | `/student` | SmartAttend - AI-Powered Attendance |
| **Teacher** | `/teacher` | Smart Teacher Dashboard |
| **Principal** | `/principal` | Principal Dashboard |

---

## 🔒 Security Features

### Session-Based Protection
Each dashboard route checks:
1. ✅ User is logged in (session exists)
2. ✅ User has correct role (session.role matches)
3. ✅ If unauthorized → redirect to login

### JWT Token Authentication
- Token stored in localStorage
- Expires after 6 hours
- Used for API requests

### Password Security
- Passwords hashed with Werkzeug
- Never stored in plain text

---

## 📝 Testing Guide

### Create Test Users

**Student Account:**
```
Username: student1
Password: test123
Role: student
```

**Teacher Account:**
```
Username: teacher1
Password: test123
Role: teacher
```

**Principal Account:**
```
Username: principal1
Password: test123
Role: principal
```

### Test Each Role:

1. **Register** each user (or use API):
   ```powershell
   curl -X POST http://localhost:5000/auth/register -H "Content-Type: application/json" -d "{\"username\":\"student1\",\"password\":\"test123\",\"role\":\"student\"}"
   ```

2. **Login** as each user and verify:
   - Correct dashboard loads
   - URL shows correct path
   - Dashboard content matches role

3. **Test Protection**:
   - Try accessing `/teacher` while logged in as student
   - Should redirect to login

4. **Test Logout**:
   - Click logout button
   - Should clear session
   - Should redirect to login

---

## 🗄️ Database Schema

### Users Table
```
id (int, primary key)
username (string, unique)
password_hash (string)
role_id (int, foreign key → roles.id)
created_at (datetime)
updated_at (datetime)
```

### Roles Table
```
id (int, primary key)
name (enum: student, teacher, principal)
created_at (datetime)
updated_at (datetime)
```

---

## 🎨 Dashboard Pages

### Student Dashboard (`/student`)
- SmartAttend - AI-Powered Attendance System
- Sidebar with navigation
- User profile card
- Attendance tracking features

### Teacher Dashboard (`/teacher`)
- Smart Teacher Dashboard
- Class management
- Attendance tracking
- Student management

### Principal Dashboard (`/principal`)
- School Management System
- Teacher management
- Student management
- Reports and analytics
- Fee management

---

## 🔧 Troubleshooting

### "Database connection failed"
- ✅ Check `.env` file exists
- ✅ Verify database credentials
- ✅ Ensure PostgreSQL is running
- ✅ Test with: `python verify_setup.py`

### "No such table: users"
- Run: `python init_db.py`

### "Module not found"
- Run: `pip install -r requirements.txt`

### Role dropdown not working
- ✅ Fixed! Make sure you're using updated `index.html`

### Not redirecting after login
- ✅ Fixed! Make sure you're using updated `script.js`

### Session not persisting
- ✅ Fixed! Session configuration added to `config.py`

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main Flask app with all routes |
| `controllers/auth_controller.py` | Login/Register endpoints + role detection |
| `services/auth_service.py` | Authentication logic |
| `models.py` | Database models (User, Role) |
| `config.py` | Database + session configuration |
| `static/script.js` | Frontend login handling + redirects |
| `templates/index.html` | Login/Register page |
| `templates/student.html` | Student dashboard |
| `templates/teacher.html` | Teacher dashboard |
| `templates/principal.html` | Principal dashboard |

---

## 🎉 Ready to Use!

Your application is now fully connected with:
- ✅ Role-based authentication
- ✅ Automatic redirects
- ✅ Session management
- ✅ Database integration
- ✅ Secure password handling
- ✅ Protected routes
- ✅ Logout functionality

Just run `python app.py` and start testing! 🚀

---

## 💡 Next Steps

1. Customize each dashboard with role-specific features
2. Add more API endpoints for CRUD operations
3. Implement password reset functionality
4. Add profile editing
5. Deploy to production (Render, Heroku, etc.)

---

**Need Help?** Check:
- `README.md` - Full documentation
- `QUICKSTART.md` - Step-by-step guide
- `IMPLEMENTATION_SUMMARY.md` - Technical details
