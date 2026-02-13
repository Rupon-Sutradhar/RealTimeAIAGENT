# 🚀 Quick Start Guide

## How to Start the System Health Monitor

### Step 1: Start the Backend Server

Open a terminal/PowerShell in the backend directory and run:

```powershell
cd "d:\rupon121\4th semester\AIML\AIML Projects\Real Time AI AIGENT\backend"
python main.py
```

**You should see:**
```
🚀 System Health Monitor API started
📊 Monitoring system: RUPON
⚠️  Alert thresholds configured
INFO: Uvicorn running on http://0.0.0.0:8000
```

✅ **Keep this terminal window open!** The server needs to keep running.

### Step 2: Open the Dashboard

**Option A - Double Click (Easiest)**
1. Navigate to: `d:\rupon121\4th semester\AIML\AIML Projects\Real Time AI AIGENT\frontend`
2. Double-click `index.html`
3. Your browser will open the dashboard

**Option B - PowerShell Command**
```powershell
Start-Process "d:\rupon121\4th semester\AIML\AIML Projects\Real Time AI AIGENT\frontend\index.html"
```

### Step 3: Verify It's Working

Look for these signs:
- ✅ **Green dot** at the top showing "Connected"
- ✅ **CPU percentage** updating every second
- ✅ **Memory percentage** updating every second
- ✅ **Charts** growing from left to right
- ✅ **Process table** showing your running programs

## 🛑 How to Stop

1. Close the browser tab (dashboard)
2. In the terminal, press `Ctrl+C` to stop the backend server

## 🔄 Restart Anytime

Just repeat Step 1 and Step 2 above!

## ⚙️ Optional: Customize Alert Thresholds

1. Copy `.env.example` to `.env`
2. Edit the values:
   ```env
   CPU_WARNING_THRESHOLD=70
   CPU_CRITICAL_THRESHOLD=85
   MEMORY_WARNING_THRESHOLD=75
   MEMORY_CRITICAL_THRESHOLD=90
   ```
3. Restart the backend server

---

**That's it!** Your Real-Time System Health Monitor is ready to use. 🎉
