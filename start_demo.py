#!/usr/bin/env python3
"""
Iron Lady EdTech Assignment Demo Launcher
This script helps you run both applications for demonstration
"""

import os
import sys
import time
import subprocess
import threading
import webbrowser

def print_banner():
    print("=" * 60)
    print("🚀 IRON LADY EDTECH ASSIGNMENT DEMO")
    print("=" * 60)
    print("📝 Task 1: Iron Lady Chatbot (Port 8000)")
    print("📋 Task 2: AI-Powered To-Do Manager (Port 8001)")
    print("=" * 60)

def check_requirements():
    """Check if all requirements are met"""
    try:
        import fastapi
        import uvicorn
        import groq
        from dotenv import load_dotenv
        print("✅ All required packages are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Please run: python -m pip install fastapi uvicorn groq python-multipart jinja2 python-dotenv pydantic")
        return False

def run_app(app_name, port, directory):
    """Run an application in a specific directory"""
    try:
        os.chdir(directory)
        print(f"🚀 Starting {app_name} on port {port}...")
        subprocess.run([sys.executable, "main.py"], check=True)
    except KeyboardInterrupt:
        print(f"\n⏹️  {app_name} stopped")
    except Exception as e:
        print(f"❌ Error running {app_name}: {e}")
    finally:
        # Return to original directory
        os.chdir("..")

def main():
    print_banner()
    
    # Check if we're in the right directory
    if not os.path.exists("task1_chatbot") or not os.path.exists("task2_todo_app"):
        print("❌ Error: task1_chatbot and task2_todo_app directories not found!")
        print("   Please run this script from the assignment root directory.")
        return
    
    # Check requirements
    if not check_requirements():
        return
    
    print("\n🔧 SETUP INSTRUCTIONS:")
    print("1. Create a .env file with your Groq API key:")
    print("   GROQ_API_KEY=your_actual_key_here")
    print("2. Get a free key at: https://console.groq.com/")
    print("3. Both apps will work with fallback responses if no API key is provided")
    
    print("\n🎯 CHOOSE AN OPTION:")
    print("1. Run Iron Lady Chatbot (Task 1)")
    print("2. Run To-Do Manager (Task 2)")
    print("3. Show application URLs")
    print("4. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == "1":
                print("\n🤖 Starting Iron Lady Chatbot...")
                print("📱 URL: http://localhost:8000")
                print("📚 API Docs: http://localhost:8000/docs")
                print("⏹️  Press Ctrl+C to stop\n")
                
                # Open browser after a short delay
                def open_browser():
                    time.sleep(3)
                    try:
                        webbrowser.open("http://localhost:8000")
                    except:
                        pass
                
                browser_thread = threading.Thread(target=open_browser)
                browser_thread.daemon = True
                browser_thread.start()
                
                run_app("Iron Lady Chatbot", 8000, "task1_chatbot")
                break
                
            elif choice == "2":
                print("\n📋 Starting To-Do Manager...")
                print("📱 URL: http://localhost:8001")
                print("📚 API Docs: http://localhost:8001/docs")
                print("⏹️  Press Ctrl+C to stop\n")
                
                # Open browser after a short delay
                def open_browser():
                    time.sleep(3)
                    try:
                        webbrowser.open("http://localhost:8001")
                    except:
                        pass
                
                browser_thread = threading.Thread(target=open_browser)
                browser_thread.daemon = True
                browser_thread.start()
                
                run_app("AI-Powered To-Do Manager", 8001, "task2_todo_app")
                break
                
            elif choice == "3":
                print("\n🌐 APPLICATION URLS:")
                print("┌─────────────────────────────────────────────┐")
                print("│ Iron Lady Chatbot:    http://localhost:8000 │")
                print("│ To-Do Manager:        http://localhost:8001 │")
                print("│                                             │")
                print("│ API Documentation:                          │")
                print("│ Chatbot API:          /docs on port 8000   │")
                print("│ To-Do API:            /docs on port 8001   │")
                print("└─────────────────────────────────────────────┘")
                print("\n💡 To run applications:")
                print("   Option 1: Use this script (python start_demo.py)")
                print("   Option 2: Use individual launchers (python run_chatbot.py)")
                print("   Option 3: Direct execution (cd task1_chatbot && python main.py)")
                
            elif choice == "4":
                print("\n👋 Thanks for checking out the Iron Lady EdTech Assignment!")
                print("📧 Contact: careers@iamironlady.com")
                break
                
            else:
                print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
