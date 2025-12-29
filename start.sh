#!/bin/bash
# Startup script for Temporary File Sharing Service (Linux/Mac)

echo "========================================"
echo "Temporary File Sharing Service"
echo "========================================"
echo ""

# Check if environment variables are set
if [ -z "$TELEGRAM_BOT_TOKEN" ]; then
    echo "ERROR: TELEGRAM_BOT_TOKEN is not set!"
    echo ""
    echo "Please set environment variables:"
    echo "  export TELEGRAM_BOT_TOKEN='your_token'"
    echo "  export TELEGRAM_CHAT_ID='your_chat_id'"
    echo ""
    echo "Or source a .env file"
    exit 1
fi

if [ -z "$TELEGRAM_CHAT_ID" ]; then
    echo "ERROR: TELEGRAM_CHAT_ID is not set!"
    echo ""
    echo "Please set environment variables:"
    echo "  export TELEGRAM_BOT_TOKEN='your_token'"
    echo "  export TELEGRAM_CHAT_ID='your_chat_id'"
    echo ""
    echo "Or source a .env file"
    exit 1
fi

echo "Configuration:"
echo "  Bot Token: ${TELEGRAM_BOT_TOKEN:0:10}..."
echo "  Chat ID: $TELEGRAM_CHAT_ID"
echo "  Expiry Hours: ${EXPIRY_HOURS:-24}"
echo ""

echo "Checking dependencies..."
if ! pip show Flask >/dev/null 2>&1; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

echo ""
echo "Starting Flask application..."
echo "Server will be available at: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
