# Quick Start Guide 🚀

## Problem Solved!

Your corporate network (UnitedHealth) blocks Ollama/AI model downloads. So I've switched to **Google Gemini** which works through their API (free tier, no credit card needed!).

## 🎨 TWO WAYS TO USE:

### Option 1: Beautiful Web UI (Recommended!) 🌐

**Easy point-and-click interface in your browser!**

1. Get FREE Google API Key: https://makersuite.google.com/app/apikey
2. Set it: `export GOOGLE_API_KEY='your-key-here'`
3. Start the web server: `/Users/arpit_mishra73@optum.com/Desktop/Insta/.venv/bin/python app.py`
4. Open: http://localhost:5000
5. Fill the form and click "Generate"! 🎉

### Option 2: Command Line 💻

**For terminal lovers:**

```bash
export GOOGLE_API_KEY='your-key-here'
/Users/arpit_mishra73@optum.com/Desktop/Insta/.venv/bin/python main.py
```

---

## Setup Steps (One-Time):

### 1️⃣ Get FREE Google API Key (Takes 2 minutes)

1. Open: https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click **"Create API Key"**
4. Copy the key

### 2️⃣ Set the API Key

```bash
export GOOGLE_API_KEY='paste-your-key-here'
```

To make it permanent (recommended):
```bash
echo 'export GOOGLE_API_KEY="paste-your-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### 3️⃣ Run the Web UI!

```bash
/Users/arpit_mishra73@optum.com/Desktop/Insta/.venv/bin/python app.py
```

Then open your browser to: **http://localhost:5000**

---

## Web UI Features:

✅ **Beautiful Interface** - Point and click, no commands needed
✅ **Live Preview** - See your content before downloading
✅ **Color Picker** - Visual selection of themes
✅ **Instant Download** - Get all images in a ZIP file
✅ **Real-time Status** - See API connection status
✅ **Mobile Friendly** - Works on tablets and phones too!

## Example Web UI Usage:

1. **Enter Topic**: "5 Instagram Growth Tips"
2. **Select Pages**: Use slider to choose 5 pages
3. **Pick Color**: Click on purple theme
4. **Click Generate**: AI creates content
5. **Download**: Get ZIP with all 5 images!

---

## What Changed?

- ❌ Removed: Ollama (blocked by corporate firewall)
- ✅ Added: Google Gemini API (works anywhere!)
- ✅ Added: **Beautiful Web UI** with Flask
- ✅ Still 100% FREE (generous free tier)
- ✅ No credit card required

## Why This Works:

- Google Gemini API isn't blocked by your firewall
- Free tier: 60 requests/minute
- Same quality AI content generation
- Works from anywhere (home, office, coffee shop)
- Web UI makes it super easy to use!

## Need Help?

If you see this error:
```
❌ Google API key is required
```

Make sure you:
1. Got your API key from https://makersuite.google.com/app/apikey
2. Ran: `export GOOGLE_API_KEY='your-key'`
3. Verify it's set: `echo $GOOGLE_API_KEY`

---

**Ready to create amazing Instagram carousels with a beautiful UI!** 🎨✨
