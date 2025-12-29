@echo off
REM Startup script for Temporary File Sharing Service (Windows)

echo ========================================
echo Temporary File Sharing Service
echo ========================================
echo.

REM Check if environment variables are set
if "%TELEGRAM_BOT_TOKEN%"=="" (
    echo ERROR: TELEGRAM_BOT_TOKEN is not set!
    echo.
    echo Please set environment variables:
    echo   set TELEGRAM_BOT_TOKEN=your_token
    echo   set TELEGRAM_CHAT_ID=your_chat_id
    echo.
    echo Or create a .env file and load it manually.
    pause
    exit /b 1
)

if "%TELEGRAM_CHAT_ID%"=="" (
    echo ERROR: TELEGRAM_CHAT_ID is not set!
    echo.
    echo Please set environment variables:
    echo   set TELEGRAM_BOT_TOKEN=your_token
    echo   set TELEGRAM_CHAT_ID=your_chat_id
    echo.
    echo Or create a .env file and load it manually.
    pause
    exit /b 1
)

echo Configuration:
echo   Bot Token: %TELEGRAM_BOT_TOKEN:~0,10%...
echo   Chat ID: %TELEGRAM_CHAT_ID%
echo   Expiry Hours: %EXPIRY_HOURS%
echo.

echo Checking dependencies...
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

echo.
echo Starting Flask application...
echo Server will be available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py
