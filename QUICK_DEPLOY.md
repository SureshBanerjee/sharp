# 🚀 Quick Deploy to Render - Commands

## Step 1: Commit Your Code
```powershell
git add .
git commit -m "Ready for Render deployment"
```

## Step 2: Create GitHub Repository & Push

### First time setup:
```powershell
# Create a new repository on GitHub first, then:
git remote add origin https://github.com/YOUR-USERNAME/sharp-api.git
git branch -M main
git push -u origin main
```

### Already have a remote:
```powershell
git push
```

## Step 3: Deploy on Render

1. Visit: **https://dashboard.render.com**
2. Click: **New +** → **Blueprint**
3. Connect your GitHub repository
4. Wait 5-10 minutes
5. Done! ✅

## Your App Will Be Live At:
```
https://sharp-api.onrender.com
```

## After Deployment:

### Update Frontend API URL:
```javascript
// In your frontend code or static/script.js
const API_BASE_URL = 'https://sharp-api.onrender.com';
```

### Test Your API:
```powershell
# Test login page
curl https://sharp-api.onrender.com/login

# Test registration
curl -X POST https://sharp-api.onrender.com/auth/register `
  -H "Content-Type: application/json" `
  -d '{"username":"testuser","password":"test123","role":"student"}'
```

## Troubleshooting

### Build fails?
- Check Render logs
- Verify all files are committed
- See `DEPLOYMENT_CHECKLIST.md`

### App won't start?
- Check environment variables are set
- Verify DATABASE_URL is connected
- Review logs in Render dashboard

### Database errors?
- Go to Render Shell tab
- Run: `python init_db.py`
- Run: `flask db upgrade`

## File Checklist ✅
- [x] render.yaml
- [x] build.sh
- [x] Procfile
- [x] runtime.txt
- [x] requirements.txt (with gunicorn)
- [x] config.py (supports DATABASE_URL)
- [x] app.py (uses PORT from env)

## Resources
- 📖 Full Guide: `RENDER_DEPLOYMENT.md`
- ✅ Checklist: `DEPLOYMENT_CHECKLIST.md`
- 📝 Summary: `RENDER_SETUP_SUMMARY.md`

---

**Need help?** Read the detailed guides or check Render documentation.
