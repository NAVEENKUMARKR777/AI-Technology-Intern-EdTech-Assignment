#!/usr/bin/env python3
"""
Iron Lady Chatbot Launcher
Run this script to start the chatbot application
"""

import os
import sys
import subprocess

def check_requirements():
    """Check if required packages are installed"""
    try:
        import fastapi
        import uvicorn
        import groq
        from dotenv import load_dotenv
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_env():
    """Check if environment variables are set"""
    from dotenv import load_dotenv
    load_dotenv()
    
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key or groq_key == "placeholder_for_demo":
        print("⚠️  Warning: GROQ_API_KEY not set properly")
        print("   Create a .env file with your Groq API key:")
        print("   GROQ_API_KEY=your_actual_key_here")
        print("   Get a free key at: https://console.groq.com/")
        print("   The app will still run with fallback responses")
        return False
    else:
        print("✅ Environment variables configured")
        return True

def main():
    print("🚀 Starting Iron Lady Chatbot...")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check environment
    check_env()
    
    print("\n📱 Starting application...")
    print("   URL: http://localhost:8000")
    print("   API Docs: http://localhost:8000/docs")
    print("   Press Ctrl+C to stop\n")
    
    # Change to task1 directory and run
    os.chdir("task1_chatbot")
    subprocess.run([sys.executable, "main.py"])

if __name__ == "__main__":
    main()
