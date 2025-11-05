# 🔄 Sharp API - System Flow Diagram

## Authentication & Routing Flow

```
┌─────────────────────────────────────────────────────────────┐
│                     USER VISITS WEBSITE                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    http://localhost:5000                     │
│                  (renders wlcomePage.html)                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                 User clicks "Login/Register"                 │
│                  → Redirect to /login                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   /login (index.html)                        │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Username: [___________]                              │  │
│  │  Password: [___________]                              │  │
│  │  Role: [▼ Select role]                                │  │
│  │         - Student                                     │  │
│  │         - Teacher                                     │  │
│  │         - Principal                                   │  │
│  │  [Login Button]                                       │  │
│  └───────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│               JavaScript (script.js) captures form          │
│              POST /auth/login with credentials              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│         auth_controller.py → auth_service.py                 │
│  1. Validate username/password                               │
│  2. Query database for user                                  │
│  3. Check password hash                                      │
│  4. Get user's role from database                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
                ┌────────┴────────┐
                │   Valid Login?   │
                └────────┬────────┘
                         │
        ┌────────────────┼────────────────┐
        │ NO             │             YES │
        ▼                │                 ▼
┌──────────────┐         │         ┌──────────────────┐
│ Return Error │         │         │  Create Session  │
│   401        │         │         │  & Generate JWT  │
└──────────────┘         │         └────────┬─────────┘
                         │                  │
                         │                  ▼
                         │         ┌──────────────────────────┐
                         │         │ Store in session:        │
                         │         │  - user_id               │
                         │         │  - username              │
                         │         │  - role                  │
                         │         └────────┬─────────────────┘
                         │                  │
                         │                  ▼
                         │         ┌──────────────────────────┐
                         │         │ Determine redirect_url:  │
                         │         │  role = 'student'        │
                         │         │    → '/student'          │
                         │         │  role = 'teacher'        │
                         │         │    → '/teacher'          │
                         │         │  role = 'principal'      │
                         │         │    → '/principal'        │
                         │         └────────┬─────────────────┘
                         │                  │
                         │                  ▼
                         │         ┌──────────────────────────┐
                         │         │ Return JSON response:    │
                         │         │  {                       │
                         │         │    "token": "...",       │
                         │         │    "role": "student",    │
                         │         │    "redirect_url": "/st" │
                         │         │    "message": "Welcome!" │
                         │         │  }                       │
                         │         └────────┬─────────────────┘
                         │                  │
                         │                  ▼
                         │         ┌──────────────────────────┐
                         │         │ JavaScript receives      │
                         │         │ response:                │
                         │         │  - Store token in        │
                         │         │    localStorage          │
                         │         │  - Store role in         │
                         │         │    localStorage          │
                         │         │  - Redirect to           │
                         │         │    redirect_url          │
                         │         └────────┬─────────────────┘
                         │                  │
                         │                  ▼
                         │    ┌─────────────┴─────────────┐
                         │    │     Which role?           │
                         │    └─────────────┬─────────────┘
                         │                  │
        ┌────────────────┼──────────────────┼──────────────────┐
        │                │                  │                  │
        ▼                ▼                  ▼                  ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│   /student   │ │   /teacher   │ │  /principal  │ │  /dashboard  │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │                │
       ▼                ▼                ▼                ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ app.py checks│ │ app.py checks│ │ app.py checks│ │ app.py checks│
│ session:     │ │ session:     │ │ session:     │ │ session:     │
│ - user_id ✓ │ │ - user_id ✓ │ │ - user_id ✓ │ │ - user_id ✓ │
│ - role =    │ │ - role =    │ │ - role =    │ │ Any role    │
│   'student'?│ │   'teacher'?│ │  'principal'?│ │             │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │                │
       ▼                ▼                ▼                ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│  Render:     │ │  Render:     │ │  Render:     │ │  Render:     │
│ student.html │ │ teacher.html │ │ principal.   │ │ dashboard.   │
│              │ │              │ │ html         │ │ html         │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
```

## Database Schema

```
┌─────────────────────────────────┐
│           ROLES TABLE           │
├─────────────────────────────────┤
│ id (PK)         │ INTEGER       │
│ name            │ ENUM          │
│                 │ - student     │
│                 │ - teacher     │
│                 │ - principal   │
│ created_at      │ DATETIME      │
│ updated_at      │ DATETIME      │
└─────────────────────────────────┘
               ▲
               │
               │ Foreign Key
               │
┌──────────────────────────────────┐
│           USERS TABLE            │
├──────────────────────────────────┤
│ id (PK)         │ INTEGER        │
│ username        │ STRING (unique)│
│ password_hash   │ STRING         │
│ role_id (FK)    │ INTEGER        │
│ created_at      │ DATETIME       │
│ updated_at      │ DATETIME       │
└──────────────────────────────────┘
```

## File Interaction Diagram

```
┌──────────────┐
│  index.html  │ ◄─── User Interface (Login Form)
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  script.js   │ ◄─── Handles form submission
└──────┬───────┘      Sends AJAX request
       │
       ▼
┌──────────────────────┐
│   auth_controller.py │ ◄─── Receives login request
└──────┬───────────────┘      Validates & creates session
       │
       ▼
┌──────────────────────┐
│   auth_service.py    │ ◄─── Business logic
└──────┬───────────────┘      Database queries
       │                      Password validation
       ▼
┌──────────────────────┐
│     models.py        │ ◄─── Database models
│  - User model        │      (User, Role)
│  - Role model        │
└──────┬───────────────┘
       │
       ▼
┌──────────────────────┐
│   PostgreSQL DB      │ ◄─── Persistent storage
│  - users table       │
│  - roles table       │
└──────────────────────┘
       │
       ▲
       │ Query result
       │
┌──────┴───────────────┐
│   auth_controller.py │ ◄─── Returns response with
└──────┬───────────────┘      redirect_url
       │
       ▼
┌──────────────┐
│  script.js   │ ◄─── Redirects to correct page
└──────┬───────┘
       │
       ▼
┌──────────────────────┬──────────────────────┬──────────────────────┐
│   student.html       │   teacher.html       │   principal.html     │
│   (Student Dashboard)│   (Teacher Dashboard)│   (Principal Dash)   │
└──────────────────────┴──────────────────────┴──────────────────────┘
```

## Session Management Flow

```
┌─────────────────────────────────────────────────────────────┐
│                        LOGIN SUCCESS                         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Server creates session (Flask)                  │
│  session['user_id'] = 123                                    │
│  session['username'] = 'student1'                            │
│  session['role'] = 'student'                                 │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Client stores token (Browser)                   │
│  localStorage.setItem('jwt_token', 'eyJ...')                 │
│  localStorage.setItem('user_role', 'student')                │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                User navigates to /student                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│         Server checks session (app.py route)                 │
│  if 'user_id' not in session:                                │
│      redirect to login ❌                                     │
│  if session.get('role') != 'student':                        │
│      redirect to login ❌                                     │
│  else:                                                       │
│      render student.html ✅                                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Student Dashboard Displayed                     │
└─────────────────────────────────────────────────────────────┘
```

## Security Layers

```
┌───────────────────────────────────────────────────────────┐
│  Layer 1: Password Hashing (Werkzeug)                     │
│  Plain text → SHA-256 → Salted → Stored in DB             │
└───────────────────────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────┐
│  Layer 2: JWT Token (PyJWT)                               │
│  User info → Signed with SECRET_KEY → Expires 6h          │
└───────────────────────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────┐
│  Layer 3: Session Management (Flask Session)              │
│  Server-side session → Signed cookies → Auto-expire        │
└───────────────────────────────────────────────────────────┘
                         │
                         ▼
┌───────────────────────────────────────────────────────────┐
│  Layer 4: Route Protection (app.py)                        │
│  Check session exists → Check role matches → Allow access  │
└───────────────────────────────────────────────────────────┘
```

---

**Legend:**
- `→` : Flow direction
- `✅` : Success/Allowed
- `❌` : Failure/Denied
- `▼` : Next step
- `◄───` : Relationship
