"""
Temporary File Sharing Service using Telegram as Storage
Backend: Flask + telebot (pyTelegramBotAPI)
"""

import os
import uuid
import time
import io
import requests
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, send_file, render_template
import telebot
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 20 * 1024 * 1024  # 20MB limit

# Configuration
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')  # Private group where files are stored
EXPIRY_HOURS = int(os.getenv('EXPIRY_HOURS', '24'))  # Default 24 hours

# Allowed file types
ALLOWED_EXTENSIONS = {
    'png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp',  # Images
    'pdf', 'doc', 'docx', 'txt', 'zip', 'rar',   # Documents
    'mp4', 'avi', 'mov', 'mkv',                   # Videos
    'mp3', 'wav', 'ogg'                           # Audio
}

# In-memory storage: public_id → {telegram_file_id, telegram_message_id, expiry_time, filename, mime_type}
file_storage = {}

# Initialize Telegram Bot
bot = telebot.TeleBot(BOT_TOKEN)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def cleanup_expired_files():
    """Remove expired files from storage and Telegram"""
    current_time = datetime.now()
    expired_ids = []
    
    for public_id, file_data in file_storage.items():
        if current_time > file_data['expiry_time']:
            expired_ids.append(public_id)
            # Delete message from Telegram
            try:
                bot.delete_message(CHAT_ID, file_data['telegram_message_id'])
            except Exception as e:
                print(f"Error deleting Telegram message: {e}")
    
    # Remove from storage
    for public_id in expired_ids:
        del file_storage[public_id]

def upload_to_telegram(file_stream, filename):
    """Upload file to Telegram group and return file_id and message_id"""
    try:
        # Reset stream position
        file_stream.seek(0)
        
        # Create a temporary file object for telebot
        file_stream.name = filename
        
        # Send document using telebot
        message = bot.send_document(
            chat_id=CHAT_ID,
            document=file_stream
        )
        
        return message.document.file_id, message.message_id
    except Exception as e:
        raise Exception(f"Telegram upload failed: {str(e)}")

def download_from_telegram(file_id):
    """Download file from Telegram and return as bytes stream"""
    try:
        # Get file info
        file_info = bot.get_file(file_id)
        file_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_info.file_path}"
        
        # Download file
        response = requests.get(file_url)
        response.raise_for_status()
        
        return io.BytesIO(response.content)
    except Exception as e:
        raise Exception(f"Telegram download failed: {str(e)}")

@app.route('/')
def index():
    """Serve frontend"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Upload endpoint: receives file, uploads to Telegram, returns public URL
    """
    cleanup_expired_files()  # Clean up before processing
    
    # Validate request
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400
    
    try:
        # Read file into memory
        file_stream = io.BytesIO(file.read())
        file_size = file_stream.getbuffer().nbytes
        
        # Check file size
        if file_size > 20 * 1024 * 1024:
            return jsonify({'error': 'File too large (max 20MB)'}), 400
        
        # Generate UUID-based filename
        original_extension = file.filename.rsplit('.', 1)[1].lower()
        uuid_filename = f"{uuid.uuid4()}.{original_extension}"
        
        # Upload to Telegram
        telegram_file_id, telegram_message_id = upload_to_telegram(file_stream, uuid_filename)
        
        # Generate public ID
        public_id = str(uuid.uuid4())
        
        # Calculate expiry
        expiry_time = datetime.now() + timedelta(hours=EXPIRY_HOURS)
        
        # Store mapping
        file_storage[public_id] = {
            'telegram_file_id': telegram_file_id,
            'telegram_message_id': telegram_message_id,
            'expiry_time': expiry_time,
            'filename': uuid_filename,
            'mime_type': file.content_type or 'application/octet-stream'
        }
        
        # Generate public URL
        public_url = f"{request.host_url}f/{public_id}"
        
        return jsonify({
            'success': True,
            'url': public_url,
            'public_id': public_id,
            'expires_at': expiry_time.isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@app.route('/f/<public_id>')
def get_file(public_id):
    """
    Download endpoint: streams file from Telegram via Flask
    """
    cleanup_expired_files()  # Clean up before processing
    
    # Check if file exists
    if public_id not in file_storage:
        return jsonify({'error': 'File not found or expired'}), 410
    
    file_data = file_storage[public_id]
    
    # Check if expired
    if datetime.now() > file_data['expiry_time']:
        # Delete from Telegram and storage
        try:
            bot.delete_message(CHAT_ID, file_data['telegram_message_id'])
        except:
            pass
        del file_storage[public_id]
        return jsonify({'error': 'File expired'}), 410
    
    try:
        # Download from Telegram
        file_stream = download_from_telegram(file_data['telegram_file_id'])
        
        # Stream to user
        return send_file(
            file_stream,
            mimetype=file_data['mime_type'],
            as_attachment=False,
            download_name=file_data['filename']
        )
        
    except Exception as e:
        return jsonify({'error': f'Download failed: {str(e)}'}), 500

@app.route('/stats')
def stats():
    """Simple stats endpoint for debugging"""
    cleanup_expired_files()
    return jsonify({
        'active_files': len(file_storage),
        'expiry_hours': EXPIRY_HOURS
    })

if __name__ == '__main__':
    # Check if required environment variables are set
    if not BOT_TOKEN or not CHAT_ID:
        raise ValueError("TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set")
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
