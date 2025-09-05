# Iron Lady EdTech Internship Assignment

This repository contains two AI-powered applications built for the Iron Lady EdTech internship assignment.

## 🚀 Applications Overview

### Task 1: Iron Lady Chatbot
An AI-powered chatbot that answers FAQs about Iron Lady's leadership programs using FastAPI and Groq AI.

**Features:**
- 🤖 AI-powered responses using Groq's Llama 4 Maverick model
- 📚 Comprehensive knowledge base about Iron Lady programs
- 💬 Interactive web interface with quick question buttons
- 🎨 Modern, responsive design
- ⚡ Real-time chat functionality

### Task 2: AI-Powered To-Do Manager
A smart task management web application with AI-enhanced features for productivity.

**Features:**
- ✅ Full CRUD operations (Create, Read, Update, Delete)
- 🤖 AI task generation based on topics/projects
- 📅 Due date tracking and priority management
- 🎯 Task completion tracking
- 📱 Responsive design for all devices
- ✨ Modern UI with smooth animations

## 🛠️ Tech Stack

- **Backend:** Python FastAPI
- **AI:** Groq API (Llama 4 Maverick 17B model)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Data:** In-memory storage (easily upgradeable to database)

## 📋 Prerequisites

- Python 3.8 or higher
- Groq API key (free at [console.groq.com](https://console.groq.com/))

## ⚙️ Installation & Setup

### 1. **Clone or Download the Repository**
```bash
git clone <repository-url>
cd "AI & Technology Intern (EdTech) – Assignment"
```

### 2. **Install Dependencies**
```bash
# Install required Python packages
pip install -r requirements.txt
# or alternatively:
python -m pip install fastapi uvicorn groq python-multipart jinja2 python-dotenv pydantic
```

### 3. **Set Up Groq API Key (Recommended)**

#### Option A: Create .env file (Recommended)
```bash
# Create a new file called .env in the project root
# Add the following content to the .env file:

GROQ_API_KEY=your_actual_groq_api_key_here
```

**Steps to create .env file:**
1. Create a new file named `.env` in the project root directory
2. Add the line: `GROQ_API_KEY=your_actual_groq_api_key_here`
3. Replace `your_actual_groq_api_key_here` with your real Groq API key

#### Option B: Set Environment Variable
```bash
# Windows (Command Prompt)
set GROQ_API_KEY=your_actual_groq_api_key_here

# Windows (PowerShell)
$env:GROQ_API_KEY="your_actual_groq_api_key_here"

# macOS/Linux
export GROQ_API_KEY=your_actual_groq_api_key_here
```

### 4. **Get Your Free Groq API Key**
1. Visit [https://console.groq.com/](https://console.groq.com/)
2. Sign up for a free account (no credit card required)
3. Navigate to "API Keys" section
4. Click "Create API Key"
5. Copy the generated key
6. Add it to your `.env` file or set as environment variable

**Note:** Both applications will work with intelligent fallback responses if no API key is provided, but you'll get much better AI responses with a valid key.

### 5. **Quick Setup Example**
Create a file named `.env` in your project root with this exact content:
```
GROQ_API_KEY=gsk_1234567890abcdef1234567890abcdef1234567890abcdef
```
(Replace with your actual Groq API key from [console.groq.com](https://console.groq.com/))

## 🚀 Running the Applications

### Option 1: Interactive Demo Launcher (Recommended)

```bash
python start_demo.py
```

This launches an interactive menu to choose and run either application with automatic browser opening.

### Option 2: Individual Launchers

```bash
# For Iron Lady Chatbot
python run_chatbot.py

# For AI-Powered To-Do Manager
python run_todo_app.py
```

### Option 3: Direct Execution

#### Task 1: Iron Lady Chatbot

```bash
cd task1_chatbot
python main.py
```

- **URL:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

**Test the chatbot with these sample questions:**
- "What programs does Iron Lady offer?"
- "What is the program duration?"
- "Are certificates provided?"
- "Who are the mentors?"

#### Task 2: To-Do Manager

```bash
cd task2_todo_app
python main.py
```

- **URL:** http://localhost:8001
- **API Docs:** http://localhost:8001/docs

**Try these features:**
- Add tasks with different priorities
- Use AI to generate tasks (try topics like "Learning Python" or "Wedding Planning")
- Mark tasks as complete
- Edit and delete tasks

## 🎯 Key Features Implemented

### Iron Lady Chatbot
✅ FastAPI backend with modern async/await patterns  
✅ Groq AI integration for intelligent responses  
✅ Comprehensive FAQ knowledge base  
✅ Beautiful responsive web interface  
✅ Error handling and fallback responses  
✅ Quick question buttons for easy interaction  

### To-Do Manager
✅ Complete CRUD operations  
✅ AI task generation using Groq API  
✅ Priority levels (High, Medium, Low)  
✅ Due date tracking  
✅ Task completion status  
✅ Edit functionality  
✅ Modern responsive UI  
✅ Real-time updates  

## 🎨 UI/UX Highlights

- **Modern Design:** Clean, professional interface with gradients and smooth animations
- **Responsive:** Works perfectly on desktop, tablet, and mobile devices
- **Intuitive:** User-friendly navigation and clear visual feedback
- **Accessible:** Proper contrast ratios and semantic HTML structure

## 🔧 API Endpoints

### Chatbot API
- `GET /` - Web interface
- `POST /chat` - Send message to chatbot

### To-Do Manager API
- `GET /` - Web interface
- `GET /todos` - Get all todos
- `POST /todos` - Create new todo
- `GET /todos/{id}` - Get specific todo
- `PUT /todos/{id}` - Update todo
- `DELETE /todos/{id}` - Delete todo
- `PUT /todos/{id}/toggle` - Toggle completion status
- `POST /ai/generate-tasks` - AI task generation

## 🚦 Error Handling

Both applications include comprehensive error handling:
- Graceful fallbacks when AI API is unavailable
- Input validation and sanitization
- User-friendly error messages
- Proper HTTP status codes

## 🔮 AI Features

### Chatbot Intelligence (Llama 4 Maverick)
- Context-aware responses about Iron Lady programs using advanced 17B parameter model
- Enhanced natural language understanding with 128e extended context
- Intelligent fallback responses for edge cases
- Professional and engaging tone with superior reasoning capabilities

### Task Generation AI (Llama 4 Maverick)
- Generates highly relevant, actionable tasks using cutting-edge Llama 4 architecture
- Smart priority assignment with contextual understanding
- Detailed, practical task descriptions
- Supports 3-10 tasks per generation with enhanced creativity

## 📱 Screenshots & Demo

The applications feature:
- Modern gradient backgrounds
- Card-based layouts
- Smooth hover effects
- Loading states
- Success/error feedback
- Mobile-responsive design

## 🧪 Testing

Both applications have been tested for:
- ✅ Core functionality
- ✅ API responses
- ✅ Error scenarios
- ✅ Mobile responsiveness
- ✅ Cross-browser compatibility

## 📝 Future Enhancements

Potential improvements for production:
- Database integration (PostgreSQL/MongoDB)
- User authentication and authorization
- Task categories and tags
- Email notifications for due dates
- Advanced AI features (task prioritization, time estimation)
- Real-time collaboration
- Mobile app development

## 👨‍💻 Development Notes

- **Code Quality:** Clean, well-commented code following Python best practices
- **Architecture:** Modular design with separation of concerns
- **Security:** Input validation and secure API practices
- **Performance:** Efficient async operations and optimized queries

## 🎯 Latest Updates

- **🚀 Llama 4 Maverick Integration**: Both applications now use the cutting-edge `meta-llama/llama-4-maverick-17b-128e-instruct` model
- **🎮 Interactive Launchers**: Multiple easy-to-use launcher scripts for seamless demo experience
- **⚡ Enhanced Performance**: 17B parameter model with extended 128e context window for superior AI responses
- **🛠️ Production Ready**: Comprehensive error handling and fallback systems

## 📁 Project Structure
```
📂 AI & Technology Intern (EdTech) – Assignment/
├── 📂 task1_chatbot/
│   └── main.py                  (Iron Lady Chatbot - Port 8000)
├── 📂 task2_todo_app/
│   └── main.py                  (AI Todo Manager - Port 8001)
├── 📋 requirements.txt          (Python dependencies)
├── 📖 README.md                 (This documentation)
├── 🚀 start_demo.py            (Interactive demo launcher)
├── 🤖 run_chatbot.py           (Chatbot launcher script)
├── 📋 run_todo_app.py          (Todo app launcher script)
└── 📝 .env                     (Your API keys - create this file)
```

### **File Descriptions:**
- **task1_chatbot/main.py**: Iron Lady FAQ chatbot with Llama 4 Maverick AI
- **task2_todo_app/main.py**: Smart todo manager with AI task generation
- **start_demo.py**: Interactive launcher with menu options
- **run_chatbot.py**: Quick launcher for chatbot only
- **run_todo_app.py**: Quick launcher for todo app only
- **.env**: Your API keys file (create this manually with `GROQ_API_KEY=your_key`)

## 📧 Contact

For questions about this assignment, please contact: careers@iamironlady.com

---

**Built with ❤️ for Iron Lady EdTech Internship Assignment**  
**Powered by Llama 4 Maverick AI** 🦙🚀
