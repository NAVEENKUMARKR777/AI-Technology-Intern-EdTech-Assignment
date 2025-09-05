#!/usr/bin/env python3
"""
AI-Powered To-Do Manager Launcher
Run this script to start the todo application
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
        print("   The app will still run with fallback task generation")
        return False
    else:
        print("✅ Environment variables configured")
        return True

def main():
    print("🚀 Starting AI-Powered To-Do Manager...")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check environment
    check_env()
    
    print("\n📱 Starting application...")
    print("   URL: http://localhost:8001")
    print("   API Docs: http://localhost:8001/docs")
    print("   Press Ctrl+C to stop\n")
    
    # Change to task2 directory and run
    os.chdir("task2_todo_app")
    subprocess.run([sys.executable, "main.py"])

if __name__ == "__main__":
    main()
