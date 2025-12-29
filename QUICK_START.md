# Quick Start Guide

## Prerequisites

- Python 3.8+
- Telegram account
- pip package manager

## Setup (5 minutes)

### 1. Create Telegram Bot (2 minutes)

```
1. Open Telegram → Search @BotFather
2. Send: /newbot
3. Choose name and username
4. Copy the bot token (looks like: 123456789:ABC...)
```

### 2. Create Private Group (2 minutes)

```
1. Create new private group in Telegram
2. Add your bot to the group
3. Make bot an admin (Settings → Administrators → Add Admin)
4. Send any message in the group
5. Visit: https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates
6. Find "chat":{"id":-1234567890} (copy this negative number)
```

### 3. Install & Configure (1 minute)

**Windows (CMD)**:
```cmd
cd d:\ai-image
pip install -r requirements.txt
set TELEGRAM_BOT_TOKEN=your_bot_token_here
set TELEGRAM_CHAT_ID=your_chat_id_here
python app.py
```

**Windows (PowerShell)**:
```powershell
cd d:\ai-image
pip install -r requirements.txt
$env:TELEGRAM_BOT_TOKEN="your_bot_token_here"
$env:TELEGRAM_CHAT_ID="your_chat_id_here"
python app.py
```

**Linux/Mac**:
```bash
cd /path/to/ai-image
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="your_bot_token_here"
export TELEGRAM_CHAT_ID="your_chat_id_here"
python app.py
```

### 4. Access Application

```
Open browser: http://localhost:5000
Upload a file and get a shareable link!
```

## File Structure

```
ai-image/
├── app.py                 # Flask backend (main application)
├── templates/
│   └── index.html        # Frontend UI
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore          # Git ignore rules
├── start.bat           # Windows startup script
├── start.sh            # Linux/Mac startup script
├── README.md           # Full documentation
└── QUICK_START.md      # This file
```

## How It Works

1. **Upload**: File → RAM → Telegram Group → Get URL
2. **Download**: URL → Fetch from Telegram → Stream to user
3. **Expiry**: Auto-delete after 24 hours (configurable)

## Key Features

✅ No files stored on disk (RAM only)  
✅ UUID-based filenames (security)  
✅ Clean URLs: `/f/<uuid>`  
✅ Auto-expiry with cleanup  
✅ 20MB file limit  
✅ Modern drag-and-drop UI  

## Troubleshooting

**"TELEGRAM_BOT_TOKEN must be set"**
→ Set environment variables before running

**"Bot can't send messages"**
→ Add bot to group and verify CHAT_ID

**"Bot can't delete messages"**
→ Make bot an admin in the group

**"ModuleNotFoundError: No module named 'telegram'"**
→ Run: `pip install -r requirements.txt`

## Production Tips

- Use `gunicorn` instead of Flask dev server
- Add persistent database (Redis/PostgreSQL)
- Enable HTTPS with reverse proxy
- Set up scheduled cleanup tasks
- Monitor Telegram API rate limits

## Support

See full documentation in `README.md`
