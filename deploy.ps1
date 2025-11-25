# Quick Deployment Script for Recovery Aid App
# Run this in PowerShell from your project directory

Write-Host "🚀 Recovery Aid App - Quick Deployment"  -ForegroundColor Cyan
Write-Host "========================================"  -ForegroundColor Cyan
Write-Host ""

# Step 1: Check if we're in the right directory
Write-Host "Step 1: Verifying project directory..." -ForegroundColor Yellow
if (-not (Test-Path "app.py")) {
    Write-Host "❌ Error: app.py not found. Please run this script from your project root directory." -ForegroundColor Red
    exit 1
}
Write-Host "✅ Project directory verified"  -ForegroundColor Green
Write-Host ""

# Step 2: Check if .env exists and is in gitignore
Write-Host "Step 2: Verifying .env file is protected..." -ForegroundColor Yellow
if (Test-Path ".env") {
    $gitignoreContent = Get-Content ".gitignore" -Raw
    if ($gitignoreContent -match "\.env") {
        Write-Host "✅ .env file is properly ignored"  -ForegroundColor Green
    } else {
        Write-Host "❌ Warning: .env is not in .gitignore!" -ForegroundColor Red
        Write-Host "   Adding .env to .gitignore for security..."  -ForegroundColor Yellow
        Add-Content ".gitignore" "`n.env"
    }
} else {
    Write-Host "⚠️  Warning: .env file not found. You'll need to configure secrets in Streamlit Cloud."  -ForegroundColor Yellow
}
Write-Host ""

# Step 3: Check git status
Write-Host "Step 3: Checking git status..." -ForegroundColor Yellow
$gitStatus = git status --short
if ($gitStatus) {
    Write-Host "📝 Files to be committed:" -ForegroundColor Cyan
    git status --short
} else {
    Write-Host "✅ No changes to commit"  -ForegroundColor Green
}
Write-Host ""

# Step 4: Add all files
Write-Host "Step 4: Adding files to git..." -ForegroundColor Yellow
git add .
Write-Host "✅ Files staged for commit"  -ForegroundColor Green
Write-Host ""

# Step 5: Commit
Write-Host "Step 5: Committing changes..." -ForegroundColor Yellow
$commitMessage = Read-Host "Enter commit message (or press Enter for default)"
if ([string]::IsNullOrWhiteSpace($commitMessage)) {
    $commitMessage = "Deploy Recovery Aid app v2.0 - Modular architecture with AI integration"
}
git commit -m "$commitMessage"
Write-Host "✅ Changes committed"  -ForegroundColor Green
Write-Host ""

# Step 6: Check remote
Write-Host "Step 6: Checking GitHub remote..." -ForegroundColor Yellow
$remote = git remote get-url origin 2>$null
if ($remote) {
    Write-Host "✅ Remote repository: $remote"  -ForegroundColor Green
    
    # Step 7: Push to GitHub
    Write-Host ""
    Write-Host "Step 7: Pushing to GitHub..." -ForegroundColor Yellow
    git push origin main
    Write-Host "✅ Pushed to GitHub successfully!"  -ForegroundColor Green
    
} else {
    Write-Host "⚠️  No remote repository configured." -ForegroundColor Yellow
    Write-Host "   You need to create a GitHub repository first."  -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Quick steps:" -ForegroundColor Cyan
    Write-Host "1. Go to https://github.com/new"  -ForegroundColor White
    Write-Host "2. Create a new repository (e.g., 'recovery-aid-app')"  -ForegroundColor White
    Write-Host "3. Copy the repository URL"  -ForegroundColor White
    Write-Host "4. Run: git remote add origin YOUR-REPO-URL"  -ForegroundColor White
    Write-Host "5. Run this script again"  -ForegroundColor White
    exit 0
}

Write-Host ""
Write-Host "========================================"  -ForegroundColor Cyan
Write-Host "🎉 Deployment to GitHub Complete!"  -ForegroundColor Green
Write-Host "========================================"  -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "1. Go to https://share.streamlit.io"  -ForegroundColor White
Write-Host "2. Click 'New app'"  -ForegroundColor White
Write-Host "3. Select your GitHub repository"  -ForegroundColor White
Write-Host "4. Set main file: app.py"  -ForegroundColor White
Write-Host "5. Add your OPENAI_API_KEY in Secrets (TOML format)"  -ForegroundColor White
Write-Host "6. Click 'Deploy!'"  -ForegroundColor White
Write-Host ""
Write-Host "Your app will be live in 2-5 minutes! 🚀"  -ForegroundColor Cyan
Write-Host ""

# Optional: Open browser
$openBrowser = Read-Host "Open Streamlit Cloud in browser? (y/n)"
if ($openBrowser -eq "y" -or $openBrowser -eq "Y") {
    Start-Process "https://share.streamlit.io"
}
