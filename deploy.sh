#!/usr/bin/env bash
# Quick deployment script for Render

echo "🚀 SHARP API - Render Deployment Helper"
echo "========================================"
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    echo "✅ Git initialized"
else
    echo "✅ Git repository already exists"
fi

# Check if .gitignore exists
if [ ! -f ".gitignore" ]; then
    echo "⚠️  Warning: .gitignore not found!"
else
    echo "✅ .gitignore exists"
fi

# Make build.sh executable
echo "🔧 Making build.sh executable..."
chmod +x build.sh
echo "✅ build.sh is now executable"

# Check if requirements.txt exists
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: requirements.txt not found!"
    exit 1
else
    echo "✅ requirements.txt exists"
fi

# Check if render.yaml exists
if [ ! -f "render.yaml" ]; then
    echo "❌ Error: render.yaml not found!"
    exit 1
else
    echo "✅ render.yaml exists"
fi

echo ""
echo "📋 Checking required files..."
required_files=("app.py" "config.py" "models.py" "init_db.py" "build.sh" "Procfile" "render.yaml")
for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ $file (missing!)"
    fi
done

echo ""
echo "🔍 Git Status:"
git status --short

echo ""
echo "📝 Next steps:"
echo "1. Review your changes above"
echo "2. Commit your changes:"
echo "   git add ."
echo "   git commit -m 'Ready for Render deployment'"
echo ""
echo "3. Add your GitHub remote (if not done):"
echo "   git remote add origin https://github.com/yourusername/your-repo.git"
echo ""
echo "4. Push to GitHub:"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "5. Go to Render Dashboard:"
echo "   https://dashboard.render.com"
echo ""
echo "6. Click 'New +' → 'Blueprint'"
echo "7. Connect your GitHub repository"
echo "8. Render will auto-detect render.yaml and deploy!"
echo ""
echo "📖 For detailed instructions, see: RENDER_DEPLOYMENT.md"
echo "✅ For checklist, see: DEPLOYMENT_CHECKLIST.md"
