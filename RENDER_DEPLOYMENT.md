# Deploying SHARP API to Render

This guide walks you through deploying your Flask application to Render with PostgreSQL database.

## Prerequisites

1. A [Render account](https://render.com) (free tier available)
2. Git repository with your code pushed to GitHub/GitLab/Bitbucket
3. All your code committed and pushed

## Quick Deploy Steps

### Option 1: Using render.yaml (Recommended - Infrastructure as Code)

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit - ready for Render deployment"
   git remote add origin https://github.com/yourusername/your-repo.git
   git push -u origin main
   ```

2. **Connect to Render**
   - Go to [Render Dashboard](https://dashboard.render.com/)
   - Click "New +" → "Blueprint"
   - Connect your GitHub/GitLab repository
   - Render will automatically detect `render.yaml` and set up both:
     - PostgreSQL database (`sharp-db`)
     - Web service (`sharp-api`)

3. **Wait for deployment**
   - Render will automatically:
     - Create the database
     - Install dependencies
     - Run migrations
     - Start your app
   - This takes 5-10 minutes for first deployment

4. **Your app is live!**
   - Visit the URL provided (e.g., `https://sharp-api.onrender.com`)

### Option 2: Manual Setup

If you prefer manual setup:

#### Step 1: Create PostgreSQL Database

1. From Render Dashboard → "New +" → "PostgreSQL"
2. Configure:
   - Name: `sharp-db`
   - Database: `sharp_db`
   - User: `sharp_user`
   - Region: Choose closest to your users
   - Plan: Free (or Starter for production)
3. Click "Create Database"
4. **Save the connection details** (Internal/External Database URL)

#### Step 2: Create Web Service

1. From Render Dashboard → "New +" → "Web Service"
2. Connect your Git repository
3. Configure:
   - **Name**: `sharp-api`
   - **Region**: Same as database
   - **Branch**: `main` (or your default branch)
   - **Root Directory**: Leave blank (or path to your app)
   - **Runtime**: Python 3
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --timeout 120`

4. **Add Environment Variables**:
   Click "Advanced" → "Add Environment Variable":
   
   - `DATABASE_URL`: Use "Add from Database" → select `sharp-db` → connection string
   - `SECRET_KEY`: Generate a strong random key
   - `PYTHON_VERSION`: `3.11.0`
   - `DB_HOST`: Use "Add from Database" → select `sharp-db` → host
   - `DB_PORT`: Use "Add from Database" → select `sharp-db` → port  
   - `DB_NAME`: Use "Add from Database" → select `sharp-db` → database
   - `DB_USER`: Use "Add from Database" → select `sharp-db` → user
   - `DB_PASS`: Use "Add from Database" → select `sharp-db` → password

5. Click "Create Web Service"

## Important Notes

### Build Script Permissions

After first deployment, if build fails with permission error, make build.sh executable:

```bash
# On your local machine or in Render Shell
chmod +x build.sh
git add build.sh
git commit -m "Make build.sh executable"
git push
```

### Database Migrations

The build script (`build.sh`) automatically:
1. Installs dependencies
2. Initializes the database (`init_db.py`)
3. Runs migrations (`flask db upgrade`)

If migrations fail, you can manually run them from Render Shell:
- Go to your web service → "Shell" tab
- Run: `python init_db.py` or `flask db upgrade`

### Free Tier Limitations

Render free tier includes:
- ✅ 750 hours/month web service
- ✅ PostgreSQL database (expires after 90 days)
- ⚠️ Services spin down after 15 min of inactivity (first request takes ~30s)
- ⚠️ 512 MB RAM limit

For production, upgrade to Starter plan ($7/month).

### Connecting Frontend to Deployed API

Update your frontend API base URL to:
```javascript
const API_BASE_URL = 'https://sharp-api.onrender.com';
// or use your custom domain
```

### Custom Domain (Optional)

1. Go to your web service → "Settings" → "Custom Domain"
2. Add your domain (e.g., `api.yourschool.com`)
3. Update DNS records as instructed by Render

## Monitoring & Logs

- **View Logs**: Service page → "Logs" tab (live tail)
- **Metrics**: Service page → "Metrics" tab (CPU, memory, requests)
- **Shell Access**: Service page → "Shell" tab (run commands)

## Updating Your App

After making code changes:

```bash
git add .
git commit -m "Your update message"
git push
```

Render auto-deploys on every push to your connected branch.

## Troubleshooting

### Build Fails

Check build logs for errors. Common issues:
- Missing dependencies in `requirements.txt`
- Database connection errors (check env vars)
- Migration errors (check `init_db.py` and migrations)

### App Crashes on Start

- Check "Logs" tab for Python errors
- Verify all environment variables are set correctly
- Ensure `gunicorn` is in `requirements.txt`

### Database Connection Issues

- Verify `DATABASE_URL` environment variable is set
- Check if database service is running
- Confirm `config.py` correctly handles `DATABASE_URL`

### "Cannot find module" errors

Add missing packages to `requirements.txt`:
```bash
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update dependencies"
git push
```

## Rolling Back

If deployment breaks:
1. Go to service → "Events" tab
2. Find last working deployment
3. Click "Rollback" next to that deployment

## Environment Variables Reference

| Variable | Source | Description |
|----------|--------|-------------|
| `DATABASE_URL` | From Database | Full PostgreSQL connection string |
| `DB_HOST` | From Database | Database host |
| `DB_PORT` | From Database | Database port (usually 5432) |
| `DB_NAME` | From Database | Database name |
| `DB_USER` | From Database | Database user |
| `DB_PASS` | From Database | Database password |
| `SECRET_KEY` | Generate | Flask secret key (auto-generated by Render) |
| `PORT` | Auto-set | Port Render assigns (don't set manually) |
| `PYTHON_VERSION` | Manual | Python version (3.11.0) |

## Next Steps

After successful deployment:

1. ✅ Test all endpoints using your live URL
2. ✅ Update frontend to use production API URL  
3. ✅ Set up custom domain (optional)
4. ✅ Configure CORS for your frontend domain
5. ✅ Monitor logs for errors
6. ✅ Set up Render disk for persistent file storage (if needed)

## Support

- [Render Documentation](https://render.com/docs)
- [Render Community Forum](https://community.render.com)
- [Flask Deployment Guide](https://flask.palletsprojects.com/en/2.3.x/deploying/)

---

**Note**: Keep your `.env` file local and never commit it to Git. Render uses environment variables for configuration.
