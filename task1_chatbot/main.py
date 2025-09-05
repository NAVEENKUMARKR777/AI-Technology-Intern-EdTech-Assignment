from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Iron Lady Chatbot", description="AI-powered chatbot for Iron Lady's leadership programs")

# Initialize Groq client
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class ChatMessage(BaseModel):
    message: str

# Iron Lady FAQ Knowledge Base
IRON_LADY_KNOWLEDGE = """
Iron Lady Leadership Programs - FAQ Knowledge Base:

1. What programs does Iron Lady offer?
- Executive Leadership Development Program
- Women in Leadership Bootcamp
- Strategic Leadership Certification
- Digital Transformation Leadership Course
- Entrepreneurship and Innovation Program
- Public Speaking and Communication Mastery

2. What is the program duration?
- Executive Leadership Development: 12 weeks
- Women in Leadership Bootcamp: 8 weeks
- Strategic Leadership Certification: 6 weeks
- Digital Transformation Leadership: 10 weeks
- Entrepreneurship and Innovation: 16 weeks
- Public Speaking and Communication: 4 weeks

3. Is the program online or offline?
- All programs are offered in hybrid format (both online and offline options available)
- Online sessions include live interactive workshops and recorded modules
- Offline sessions are conducted at our state-of-the-art facilities in major cities
- Students can choose their preferred mode or combine both

4. Are certificates provided?
- Yes, all completed programs provide industry-recognized certificates
- Certificates are digitally verifiable and accredited
- Additional LinkedIn skill badges are provided
- Top performers receive special distinction certificates

5. Who are the mentors/coaches?
- Dr. Sarah Mitchell - Former Fortune 500 CEO, 20+ years experience
- Maria Rodriguez - Executive Coach and Leadership Consultant
- Prof. James Chen - Business Strategy Expert and Author
- Lisa Thompson - Digital Transformation Specialist
- David Kumar - Entrepreneurship Mentor and Startup Founder
- Dr. Emily Watson - Communication and Public Speaking Expert

Additional Information:
- All programs include 1-on-1 mentoring sessions
- Networking opportunities with industry leaders
- Career placement assistance
- Lifetime access to alumni network
- Flexible payment plans available
- Scholarships available for deserving candidates
"""

@app.get("/", response_class=HTMLResponse)
async def get_chatbot():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Iron Lady Chatbot</title>
        <style>
            body {
                font-family: 'Arial', sans-serif;
                margin: 0;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
                overflow: hidden;
            }
            .header {
                background: linear-gradient(135deg, #ff6b6b, #ee5a52);
                color: white;
                padding: 30px;
                text-align: center;
            }
            .header h1 {
                margin: 0;
                font-size: 2.5em;
                font-weight: bold;
            }
            .header p {
                margin: 10px 0 0 0;
                opacity: 0.9;
                font-size: 1.2em;
            }
            .chat-container {
                height: 400px;
                overflow-y: auto;
                padding: 20px;
                background: #f8f9fa;
            }
            .message {
                margin: 15px 0;
                padding: 15px;
                border-radius: 10px;
                max-width: 80%;
                word-wrap: break-word;
            }
            .user-message {
                background: #007bff;
                color: white;
                margin-left: auto;
                text-align: right;
            }
            .bot-message {
                background: white;
                border: 2px solid #e9ecef;
                margin-right: auto;
            }
            .input-container {
                padding: 20px;
                background: white;
                border-top: 1px solid #e9ecef;
            }
            .input-group {
                display: flex;
                gap: 10px;
            }
            input[type="text"] {
                flex: 1;
                padding: 15px;
                border: 2px solid #e9ecef;
                border-radius: 25px;
                font-size: 16px;
                outline: none;
                transition: border-color 0.3s;
            }
            input[type="text"]:focus {
                border-color: #007bff;
            }
            button {
                padding: 15px 30px;
                background: linear-gradient(135deg, #007bff, #0056b3);
                color: white;
                border: none;
                border-radius: 25px;
                cursor: pointer;
                font-size: 16px;
                font-weight: bold;
                transition: transform 0.2s;
            }
            button:hover {
                transform: translateY(-2px);
            }
            .loading {
                display: none;
                text-align: center;
                padding: 10px;
                color: #666;
            }
            .quick-questions {
                padding: 20px;
                background: #f8f9fa;
                border-top: 1px solid #e9ecef;
            }
            .quick-questions h3 {
                margin: 0 0 15px 0;
                color: #333;
            }
            .question-btn {
                display: inline-block;
                margin: 5px;
                padding: 8px 15px;
                background: #e9ecef;
                border: none;
                border-radius: 20px;
                cursor: pointer;
                font-size: 14px;
                transition: background 0.3s;
            }
            .question-btn:hover {
                background: #007bff;
                color: white;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🌟 Iron Lady Chatbot</h1>
                <p>Your AI Assistant for Leadership Programs</p>
            </div>
            
            <div class="chat-container" id="chatContainer">
                <div class="message bot-message">
                    👋 Hello! I'm here to help you learn about Iron Lady's leadership programs. Ask me anything about our courses, mentors, duration, certificates, and more!
                </div>
            </div>
            
            <div class="loading" id="loading">
                🤖 Thinking...
            </div>
            
            <div class="input-container">
                <div class="input-group">
                    <input type="text" id="messageInput" placeholder="Ask me about Iron Lady's programs..." onkeypress="handleKeyPress(event)">
                    <button onclick="sendMessage()">Send</button>
                </div>
            </div>
            
            <div class="quick-questions">
                <h3>💡 Quick Questions:</h3>
                <button class="question-btn" onclick="askQuestion('What programs does Iron Lady offer?')">Programs Offered</button>
                <button class="question-btn" onclick="askQuestion('What is the program duration?')">Duration</button>
                <button class="question-btn" onclick="askQuestion('Is the program online or offline?')">Format</button>
                <button class="question-btn" onclick="askQuestion('Are certificates provided?')">Certificates</button>
                <button class="question-btn" onclick="askQuestion('Who are the mentors?')">Mentors</button>
            </div>
        </div>

        <script>
            function handleKeyPress(event) {
                if (event.key === 'Enter') {
                    sendMessage();
                }
            }

            function askQuestion(question) {
                document.getElementById('messageInput').value = question;
                sendMessage();
            }

            async function sendMessage() {
                const input = document.getElementById('messageInput');
                const message = input.value.trim();
                
                if (!message) return;

                // Add user message to chat
                addMessage(message, 'user');
                input.value = '';

                // Show loading
                document.getElementById('loading').style.display = 'block';

                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({message: message})
                    });

                    const data = await response.json();
                    
                    // Hide loading
                    document.getElementById('loading').style.display = 'none';
                    
                    if (response.ok) {
                        addMessage(data.response, 'bot');
                    } else {
                        addMessage('Sorry, I encountered an error. Please try again.', 'bot');
                    }
                } catch (error) {
                    document.getElementById('loading').style.display = 'none';
                    addMessage('Sorry, I encountered an error. Please try again.', 'bot');
                }
            }

            function addMessage(message, sender) {
                const chatContainer = document.getElementById('chatContainer');
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${sender}-message`;
                messageDiv.textContent = message;
                chatContainer.appendChild(messageDiv);
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }
        </script>
    </body>
    </html>
    """
    return html_content

@app.post("/chat")
async def chat(message: ChatMessage):
    try:
        # Create a context-aware prompt
        prompt = f"""
        You are an AI assistant for Iron Lady's leadership programs. Use the following knowledge base to answer questions accurately and helpfully.

        Knowledge Base:
        {IRON_LADY_KNOWLEDGE}

        User Question: {message.message}

        Instructions:
        1. Answer based on the knowledge base provided
        2. Be friendly, professional, and enthusiastic about Iron Lady's programs
        3. If the question is not related to Iron Lady's programs, politely redirect the conversation
        4. Keep responses concise but informative
        5. Use emojis sparingly to make responses engaging
        6. If you don't have specific information, mention that they can contact careers@iamironlady.com

        Provide a helpful response:
        """

        # Make API call to Groq
        response = groq_client.chat.completions.create(
            model="meta-llama/llama-4-maverick-17b-128e-instruct",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant for Iron Lady's leadership programs."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )

        bot_response = response.choices[0].message.content.strip()
        return {"response": bot_response}

    except Exception as e:
        print(f"Error: {e}")
        # Fallback response
        user_msg = message.message.lower()
        
        if "program" in user_msg and "offer" in user_msg:
            return {"response": "🌟 Iron Lady offers 6 main programs: Executive Leadership Development (12 weeks), Women in Leadership Bootcamp (8 weeks), Strategic Leadership Certification (6 weeks), Digital Transformation Leadership (10 weeks), Entrepreneurship and Innovation (16 weeks), and Public Speaking & Communication Mastery (4 weeks). All programs are available in hybrid format!"}
        elif "duration" in user_msg:
            return {"response": "⏰ Program durations vary: Executive Leadership (12 weeks), Women in Leadership (8 weeks), Strategic Leadership (6 weeks), Digital Transformation (10 weeks), Entrepreneurship (16 weeks), and Public Speaking (4 weeks)."}
        elif "online" in user_msg or "offline" in user_msg:
            return {"response": "💻 All our programs are offered in hybrid format! You can choose online sessions with live workshops, offline sessions at our facilities, or combine both based on your preference."}
        elif "certificate" in user_msg:
            return {"response": "🏆 Yes! All completed programs provide industry-recognized certificates that are digitally verifiable and accredited. You'll also receive LinkedIn skill badges and top performers get special distinction certificates."}
        elif "mentor" in user_msg or "coach" in user_msg:
            return {"response": "👥 Our expert mentors include Dr. Sarah Mitchell (Former Fortune 500 CEO), Maria Rodriguez (Executive Coach), Prof. James Chen (Business Strategy Expert), Lisa Thompson (Digital Transformation Specialist), David Kumar (Entrepreneurship Mentor), and Dr. Emily Watson (Communication Expert). All programs include 1-on-1 mentoring!"}
        else:
            return {"response": "I'm here to help you learn about Iron Lady's leadership programs! Ask me about our programs, duration, format, certificates, or mentors. For detailed inquiries, contact careers@iamironlady.com 😊"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
