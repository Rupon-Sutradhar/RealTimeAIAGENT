# Automated GitHub Push Script
# This script will help you push your code to GitHub

Write-Host "🚀 GitHub Push Helper" -ForegroundColor Cyan
Write-Host "=====================`n" -ForegroundColor Cyan

# Get repository URL from user
Write-Host "Please enter your GitHub repository URL" -ForegroundColor Yellow
Write-Host "Example: https://github.com/yourusername/real-time-system-health-monitor.git" -ForegroundColor Gray
$repoUrl = Read-Host "Repository URL"

if ([string]::IsNullOrWhiteSpace($repoUrl)) {
    Write-Host "❌ Error: Repository URL cannot be empty!" -ForegroundColor Red
    exit 1
}

Write-Host "`n📋 Setting up remote repository..." -ForegroundColor Green

# Check if remote already exists
$remoteExists = git remote get-url origin 2>$null
if ($remoteExists) {
    Write-Host "⚠️  Remote 'origin' already exists. Updating it..." -ForegroundColor Yellow
    git remote set-url origin $repoUrl
} else {
    git remote add origin $repoUrl
}

Write-Host "✅ Remote repository configured!" -ForegroundColor Green

# Rename branch to main
Write-Host "`n📝 Renaming branch to 'main'..." -ForegroundColor Green
git branch -M main

# Push to GitHub
Write-Host "`n🚀 Pushing to GitHub..." -ForegroundColor Green
Write-Host "You will be prompted for your GitHub credentials:" -ForegroundColor Yellow
Write-Host "  - Username: Your GitHub username" -ForegroundColor Gray
Write-Host "  - Password: Your Personal Access Token (NOT your password!)" -ForegroundColor Gray
Write-Host ""

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ SUCCESS! Your code is now on GitHub! 🎉" -ForegroundColor Green
    Write-Host "Visit your repository: $repoUrl" -ForegroundColor Cyan
} else {
    Write-Host "`n❌ Push failed. Please check your credentials and try again." -ForegroundColor Red
    Write-Host "Need a Personal Access Token? Visit: https://github.com/settings/tokens" -ForegroundColor Yellow
}
