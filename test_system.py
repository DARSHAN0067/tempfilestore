#!/usr/bin/env python3
"""
Comprehensive test script to verify the entire file sharing system
"""

import os
import io
import time
import requests
import telebot
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_flask_app():
    """Test if Flask app is running and responsive"""
    print("🌐 Testing Flask application...")
    
    try:
        response = requests.get('http://localhost:5000/stats', timeout=5)
        if response.status_code == 200:
            print("✅ Flask app is running and responsive")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"⚠️ Flask app responded with status: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Flask app not accessible: {e}")
        print("💡 Start the Flask app with: python app.py")
        return False

def test_file_upload():
    """Test file upload via the Flask API"""
    print("\n📤 Testing file upload via Flask API...")
    
    try:
        # Create a test file
        test_content = "This is a test file for the AI image sharing service."
        test_file = io.BytesIO(test_content.encode('utf-8'))
        test_file.name = "test.txt"
        
        # Upload file
        files = {'file': test_file}
        response = requests.post('http://localhost:5000/upload', files=files, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ File upload successful!")
            print(f"   Upload URL: {result.get('url', 'N/A')}")
            print(f"   Public ID: {result.get('public_id', 'N/A')}")
            print(f"   Expires at: {result.get('expires_at', 'N/A')}")
            
            # Test file download
            public_id = result.get('public_id')
            if public_id:
                download_url = f"http://localhost:5000/f/{public_id}"
                print(f"\n📥 Testing file download...")
                download_response = requests.get(download_url)
                
                if download_response.status_code == 200:
                    print("✅ File download successful!")
                    print(f"   Downloaded {len(download_response.content)} bytes")
                else:
                    print(f"❌ File download failed with status: {download_response.status_code}")
            
            return True
        else:
            print(f"❌ File upload failed with status: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Upload test failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Upload test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing AI Image File Sharing System\n")
    print("=" * 50)
    
    # Test Flask app
    flask_running = test_flask_app()
    
    if not flask_running:
        print("\n💡 To start the Flask app:")
        print("   1. Open a new terminal")
        print("   2. Run: python app.py")
        print("   3. The app will run on http://localhost:5000")
        print("   4. Then run this test again")
        return
    
    # Test file upload functionality
    upload_success = test_file_upload()
    
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY:")
    print(f"   Flask App: {'✅ Running' if flask_running else '❌ Not Running'}")
    print(f"   File Upload: {'✅ Working' if upload_success else '❌ Failed'}")
    
    if flask_running and upload_success:
        print("\n🎉 ALL TESTS PASSED! Your file sharing service is working correctly.")
    elif flask_running:
        print("\n⚠️ Flask app is running but upload test failed. Check error messages above.")
    else:
        print("\n❌ Flask app is not running. Start it first and try again.")

if __name__ == "__main__":
    main()
