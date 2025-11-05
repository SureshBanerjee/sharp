# SHARP API - Render Deployment Helper (PowerShell)
# Run this script: .\deploy.ps1

Write-Host "SHARP API - Render Deployment Helper" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is initialized
if (-not (Test-Path ".git")) {
    Write-Host "Initializing Git repository..." -ForegroundColor Yellow
    git init
    Write-Host "Git initialized" -ForegroundColor Green
} else {
    Write-Host "Git repository already exists" -ForegroundColor Green
}

# Check if .gitignore exists
if (-not (Test-Path ".gitignore")) {
    Write-Host "Warning: .gitignore not found!" -ForegroundColor Yellow
} else {
    Write-Host ".gitignore exists" -ForegroundColor Green
}

# Check if requirements.txt exists
if (-not (Test-Path "requirements.txt")) {
    Write-Host "Error: requirements.txt not found!" -ForegroundColor Red
    exit 1
} else {
    Write-Host "requirements.txt exists" -ForegroundColor Green
}

# Check if render.yaml exists
if (-not (Test-Path "render.yaml")) {
    Write-Host "Error: render.yaml not found!" -ForegroundColor Red
    exit 1
} else {
    Write-Host "render.yaml exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "Checking required files..." -ForegroundColor Cyan
$required_files = @("app.py", "config.py", "models.py", "init_db.py", "build.sh", "Procfile", "render.yaml")
foreach ($file in $required_files) {
    if (Test-Path $file) {
        Write-Host "  [OK] $file" -ForegroundColor Green
    } else {
        Write-Host "  [MISSING] $file" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Git Status:" -ForegroundColor Cyan
git status --short

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Review your changes above"
Write-Host "2. Commit your changes:"
Write-Host "   git add ." -ForegroundColor White
Write-Host "   git commit -m 'Ready for Render deployment'" -ForegroundColor White
Write-Host ""
Write-Host "3. Add your GitHub remote (if not done):"
Write-Host "   git remote add origin https://github.com/yourusername/your-repo.git" -ForegroundColor White
Write-Host ""
Write-Host "4. Push to GitHub:"
Write-Host "   git branch -M main" -ForegroundColor White
Write-Host "   git push -u origin main" -ForegroundColor White
Write-Host ""
Write-Host "5. Go to Render Dashboard:"
Write-Host "   https://dashboard.render.com" -ForegroundColor Cyan
Write-Host ""
Write-Host "6. Click 'New +' -> 'Blueprint'"
Write-Host "7. Connect your GitHub repository"
Write-Host "8. Render will auto-detect render.yaml and deploy!"
Write-Host ""
Write-Host "For detailed instructions, see: RENDER_DEPLOYMENT.md" -ForegroundColor Green
Write-Host "For checklist, see: DEPLOYMENT_CHECKLIST.md" -ForegroundColor Green
