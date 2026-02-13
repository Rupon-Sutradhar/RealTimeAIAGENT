# GitHub Push Instructions

## Step 1: Create a New Repository on GitHub

1. Go to [GitHub](https://github.com)
2. Click the **+** icon in the top right
3. Select **New repository**
4. Fill in:
   - **Repository name**: `real-time-system-health-monitor` (or your preferred name)
   - **Description**: Real-Time System Health Monitor with FastAPI and WebSocket
   - **Public** or **Private** (your choice)
   - ❌ **DO NOT** initialize with README (we already have one)
5. Click **Create repository**

## Step 2: Push Your Code

After creating the repository, GitHub will show you commands. Use these:

```powershell
# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/real-time-system-health-monitor.git

# Push your code
git branch -M main
git push -u origin main
```

## Step 3: Enter Your Credentials

When prompted:
- **Username**: Your GitHub username
- **Password**: Use a **Personal Access Token** (not your password)

### How to Create a Personal Access Token:
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click **Generate new token (classic)**
3. Give it a name (e.g., "System Monitor Project")
4. Select scopes: Check **repo** (full control of private repositories)
5. Click **Generate token**
6. **Copy the token** (you won't see it again!)
7. Use this token as your password when pushing

## Quick Commands (Copy-Paste Ready)

```powershell
# Navigate to project directory
cd "d:\rupon121\4th semester\AIML\AIML Projects\Real Time AI AIGENT"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/real-time-system-health-monitor.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## ✅ Verification

After pushing, visit your GitHub repository URL to see your code online!

## 🔄 Future Updates

When you make changes:
```powershell
git add .
git commit -m "Description of changes"
git push
```

---

**Note**: The `.gitignore` file is already configured to exclude:
- Virtual environment (`.venv/`)
- Python cache files (`__pycache__/`)
- Environment variables (`.env`)
