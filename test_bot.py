#!/usr/bin/env python3
"""
Test script to verify Telegram bot connectivity and get chat information
"""

import os
import telebot
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

if not BOT_TOKEN:
    print("❌ TELEGRAM_BOT_TOKEN not found in environment variables")
    exit(1)

print(f"🤖 Testing bot with token: {BOT_TOKEN[:20]}...")

try:
    # Initialize bot
    bot = telebot.TeleBot(BOT_TOKEN)
    
    # Test bot connectivity
    print("🔍 Testing bot connectivity...")
    bot_info = bot.get_me()
    print(f"✅ Bot connected successfully!")
    print(f"   Bot Username: @{bot_info.username}")
    print(f"   Bot Name: {bot_info.first_name}")
    print(f"   Bot ID: {bot_info.id}")
    
    # Test chat access
    if CHAT_ID:
        print(f"\n📋 Testing access to chat ID: {CHAT_ID}")
        try:
            chat = bot.get_chat(CHAT_ID)
            print(f"✅ Chat access successful!")
            print(f"   Chat Type: {chat.type}")
            print(f"   Chat Title: {getattr(chat, 'title', 'N/A')}")
            print(f"   Chat ID: {chat.id}")
        except Exception as e:
            print(f"❌ Chat access failed: {e}")
            print(f"\n💡 Possible solutions:")
            print(f"   1. Add the bot to the group/chat first")
            print(f"   2. Make the bot an admin of the group")
            print(f"   3. Check if the chat ID is correct")
    else:
        print(f"\n❌ TELEGRAM_CHAT_ID not found in environment variables")
        
except Exception as e:
    print(f"❌ Bot connection failed: {e}")
    print(f"\n💡 This might indicate:")
    print(f"   1. Invalid bot token")
    print(f"   2. Bot was deleted or disabled")
    print(f"   3. Network connectivity issues")
