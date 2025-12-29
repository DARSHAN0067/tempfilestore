#!/usr/bin/env python3
"""
Test script to verify file upload functionality to Telegram
"""

import os
import io
import telebot
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

def test_document_upload():
    """Test uploading a simple text document to Telegram"""
    
    if not BOT_TOKEN or not CHAT_ID:
        print("❌ Missing bot token or chat ID")
        return False
    
    try:
        # Initialize bot
        bot = telebot.TeleBot(BOT_TOKEN)
        
        # Create a simple test file in memory
        test_content = "This is a test file for Telegram upload."
        test_file = io.BytesIO(test_content.encode('utf-8'))
        test_file.name = "test.txt"
        
        print(f"📤 Testing document upload to chat ID: {CHAT_ID}")
        
        # Try to send document
        message = bot.send_document(
            chat_id=CHAT_ID,
            document=test_file,
            caption="Test upload from bot"
        )
        
        print(f"✅ Document uploaded successfully!")
        print(f"   Message ID: {message.message_id}")
        print(f"   File ID: {message.document.file_id}")
        
        # Clean up - delete the test message
        try:
            bot.delete_message(CHAT_ID, message.message_id)
            print(f"🗑️ Test message deleted successfully")
        except Exception as e:
            print(f"⚠️ Could not delete test message: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Document upload failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Telegram document upload functionality...\n")
    success = test_document_upload()
    if success:
        print("\n✅ All tests passed! The bot can upload documents.")
    else:
        print("\n❌ Upload test failed. Please check the error messages above.")
