# Temporary File Sharing Service

A temporary file/image sharing service that uses Telegram as cloud storage. Files are stored in a private Telegram group and served via clean URLs with automatic expiry.

## Features

- Upload files up to 20MB
- Files stored securely in private Telegram group
- Clean hosted URLs: `/f/<public_id>`
- Automatic file expiry with cleanup
- No files saved on server disk (RAM streaming only)
- Supports images, documents, videos, and audio files
- Modern, responsive web interface

## Tech Stack

- **Backend**: Python + Flask
- **Storage**: Telegram Bot API
- **Frontend**: Plain HTML, CSS, JavaScript
- **Library**: python-telegram-bot

## Setup Instructions

### 1. Create Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow instructions to create a bot
4. Copy the **Bot Token** (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 2. Create Private Telegram Group

1. Create a new private group in Telegram
2. Add your bot to the group (search by bot username)
3. Make the bot an admin (required for message deletion)
4. Get the **Chat ID**:
   - Forward a message from the group to `@userinfobot`
   - Or use this method:
     - Send a message in the group
     - Visit: `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates`
     - Look for `"chat":{"id":-1234567890}` (negative number for groups)

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file or set environment variables:

```bash
# Copy example file
cp .env.example .env

# Edit .env with your values:
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
EXPIRY_HOURS=24
```

**Windows (PowerShell)**:
```powershell
$env:TELEGRAM_BOT_TOKEN="your_bot_token"
$env:TELEGRAM_CHAT_ID="your_chat_id"
$env:EXPIRY_HOURS="24"
```

**Windows (CMD)**:
```cmd
set TELEGRAM_BOT_TOKEN=your_bot_token
set TELEGRAM_CHAT_ID=your_chat_id
set EXPIRY_HOURS=24
```

**Linux/Mac**:
```bash
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"
export EXPIRY_HOURS=24
```

### 5. Run Application

```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### POST /upload

Upload a file to Telegram storage.

**Request**:
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: `file` (file upload)

**Response** (Success):
```json
{
  "success": true,
  "url": "http://localhost:5000/f/abc123-uuid",
  "public_id": "abc123-uuid",
  "expires_at": "2024-01-02T12:00:00"
}
```

**Response** (Error):
```json
{
  "error": "Error message"
}
```

### GET /f/<public_id>

Download/stream file from Telegram storage.

**Response**:
- Status 200: File stream
- Status 410: File expired or not found

### GET /stats

Get basic statistics (for debugging).

**Response**:
```json
{
  "active_files": 5,
  "expiry_hours": 24
}
```

## File Support

**Allowed file types**:
- Images: png, jpg, jpeg, gif, webp, bmp
- Documents: pdf, doc, docx, txt, zip, rar
- Videos: mp4, avi, mov, mkv
- Audio: mp3, wav, ogg

**Size limit**: 20MB per file

## Architecture

### Data Flow

1. **Upload**:
   - User uploads file via web UI
   - File loaded into RAM (no disk storage)
   - Backend generates UUID-based filename
   - File uploaded to private Telegram group
   - Mapping stored: `public_id → telegram_file_id, message_id, expiry`
   - Clean URL returned: `/f/<public_id>`

2. **Download**:
   - User visits `/f/<public_id>`
   - Backend checks expiry
   - File downloaded from Telegram CDN to RAM
   - File streamed to user (no redirect)

3. **Expiry**:
   - Automatic cleanup on each request
   - Expired files deleted from Telegram
   - URL returns 410 Gone

### Storage Mapping

```python
file_storage = {
    'public_id': {
        'telegram_file_id': 'unique_telegram_id',
        'telegram_message_id': 123456,
        'expiry_time': datetime_object,
        'filename': 'uuid.extension',
        'mime_type': 'image/png'
    }
}
```

## Security Notes

- Files never stored on server disk (RAM only)
- Original filenames replaced with UUIDs
- Files stored in private Telegram group
- Automatic expiry and cleanup
- File type validation
- Size limit enforcement (20MB)

## Production Deployment

For production deployment:

1. **Use a production WSGI server**:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Use persistent storage** for `file_storage` dict:
   - Redis for distributed systems
   - SQLite for single-server setup
   - PostgreSQL for production

3. **Set up scheduled cleanup**:
   - Cron job or background task
   - Periodic cleanup of expired files

4. **Enable HTTPS**:
   - Use Nginx/Apache as reverse proxy
   - SSL certificate via Let's Encrypt

5. **Environment variables**:
   - Never commit `.env` to git
   - Use secure secrets management

## Limitations

- In-memory storage (data lost on restart)
- Single-server design (no load balancing without shared storage)
- Telegram Bot API rate limits apply
- 20MB file size limit (Telegram Bot API constraint)

## Troubleshooting

**Bot can't send messages**:
- Ensure bot is added to the group
- Verify CHAT_ID is correct (negative for groups)

**Bot can't delete messages**:
- Make bot an admin in the group

**File upload fails**:
- Check file size (max 20MB)
- Verify file type is allowed
- Check Telegram Bot API status

**Import errors**:
- Install dependencies: `pip install -r requirements.txt`

## License

MIT License - Free to use and modify
