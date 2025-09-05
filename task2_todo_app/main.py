from fastapi import FastAPI, HTTPException, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
import json
import os
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI-Powered To-Do Manager", description="Smart task management with AI features")

# Initialize Groq client for AI features
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# In-memory storage (in production, use a database)
todos = []
next_id = 1

class Todo(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = ""
    completed: bool = False
    priority: str = "medium"  # low, medium, high
    created_at: Optional[str] = None
    due_date: Optional[str] = None

class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    priority: str = "medium"
    due_date: Optional[str] = None

class AIGenerateRequest(BaseModel):
    topic: str
    count: int = 5

@app.get("/", response_class=HTMLResponse)
async def get_todo_app():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI-Powered To-Do Manager</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                box-shadow: 0 15px 40px rgba(0,0,0,0.1);
                overflow: hidden;
            }
            .header {
                background: linear-gradient(135deg, #6c5ce7, #a29bfe);
                color: white;
                padding: 30px;
                text-align: center;
            }
            .header h1 {
                font-size: 2.5em;
                margin-bottom: 10px;
                font-weight: 700;
            }
            .header p {
                font-size: 1.2em;
                opacity: 0.9;
            }
            .main-content {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 30px;
                padding: 30px;
            }
            .form-section {
                background: #f8f9fa;
                padding: 25px;
                border-radius: 15px;
                border: 2px solid #e9ecef;
            }
            .form-section h2 {
                color: #2d3436;
                margin-bottom: 20px;
                font-size: 1.5em;
            }
            .form-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                margin-bottom: 8px;
                font-weight: 600;
                color: #2d3436;
            }
            input, textarea, select {
                width: 100%;
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 14px;
                transition: border-color 0.3s;
            }
            input:focus, textarea:focus, select:focus {
                outline: none;
                border-color: #6c5ce7;
            }
            textarea {
                height: 80px;
                resize: vertical;
            }
            .btn {
                padding: 12px 24px;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-size: 14px;
                font-weight: 600;
                transition: all 0.3s;
                text-decoration: none;
                display: inline-block;
                text-align: center;
            }
            .btn-primary {
                background: linear-gradient(135deg, #6c5ce7, #a29bfe);
                color: white;
            }
            .btn-success {
                background: linear-gradient(135deg, #00b894, #00cec9);
                color: white;
            }
            .btn-danger {
                background: linear-gradient(135deg, #e17055, #fd79a8);
                color: white;
            }
            .btn-warning {
                background: linear-gradient(135deg, #fdcb6e, #e84393);
                color: white;
            }
            .btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            }
            .todos-section {
                max-height: 600px;
                overflow-y: auto;
            }
            .todo-item {
                background: white;
                border: 2px solid #e9ecef;
                border-radius: 12px;
                padding: 20px;
                margin-bottom: 15px;
                transition: all 0.3s;
                position: relative;
            }
            .todo-item:hover {
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
                transform: translateY(-2px);
            }
            .todo-item.completed {
                opacity: 0.7;
                background: #f1f3f4;
            }
            .todo-item.completed .todo-title {
                text-decoration: line-through;
            }
            .todo-title {
                font-size: 1.2em;
                font-weight: 600;
                margin-bottom: 8px;
                color: #2d3436;
            }
            .todo-description {
                color: #636e72;
                margin-bottom: 12px;
                line-height: 1.5;
            }
            .todo-meta {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 10px;
                margin-bottom: 15px;
            }
            .priority {
                padding: 4px 12px;
                border-radius: 20px;
                font-size: 12px;
                font-weight: 600;
                text-transform: uppercase;
            }
            .priority.high {
                background: #ff7675;
                color: white;
            }
            .priority.medium {
                background: #fdcb6e;
                color: #2d3436;
            }
            .priority.low {
                background: #55a3ff;
                color: white;
            }
            .todo-date {
                font-size: 12px;
                color: #636e72;
            }
            .todo-actions {
                display: flex;
                gap: 8px;
                flex-wrap: wrap;
            }
            .todo-actions .btn {
                padding: 6px 12px;
                font-size: 12px;
            }
            .ai-section {
                grid-column: 1 / -1;
                background: linear-gradient(135deg, #ff7675, #fd79a8);
                color: white;
                padding: 25px;
                border-radius: 15px;
                margin-top: 20px;
            }
            .ai-section h2 {
                margin-bottom: 20px;
                font-size: 1.5em;
            }
            .ai-form {
                display: flex;
                gap: 15px;
                align-items: end;
                flex-wrap: wrap;
            }
            .ai-form input {
                flex: 1;
                min-width: 200px;
                background: rgba(255,255,255,0.9);
            }
            .ai-form select {
                background: rgba(255,255,255,0.9);
            }
            .empty-state {
                text-align: center;
                padding: 40px;
                color: #636e72;
            }
            .empty-state h3 {
                margin-bottom: 10px;
                font-size: 1.3em;
            }
            .loading {
                display: none;
                text-align: center;
                padding: 20px;
                color: #6c5ce7;
            }
            @media (max-width: 768px) {
                .main-content {
                    grid-template-columns: 1fr;
                }
                .ai-form {
                    flex-direction: column;
                }
                .ai-form input {
                    min-width: auto;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🚀 AI-Powered To-Do Manager</h1>
                <p>Smart task management with artificial intelligence</p>
            </div>
            
            <div class="main-content">
                <div class="form-section">
                    <h2>📝 Add New Task</h2>
                    <form id="todoForm">
                        <div class="form-group">
                            <label for="title">Task Title *</label>
                            <input type="text" id="title" name="title" required placeholder="Enter task title...">
                        </div>
                        <div class="form-group">
                            <label for="description">Description</label>
                            <textarea id="description" name="description" placeholder="Enter task description..."></textarea>
                        </div>
                        <div class="form-group">
                            <label for="priority">Priority</label>
                            <select id="priority" name="priority">
                                <option value="low">🟢 Low</option>
                                <option value="medium" selected>🟡 Medium</option>
                                <option value="high">🔴 High</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label for="due_date">Due Date</label>
                            <input type="date" id="due_date" name="due_date">
                        </div>
                        <button type="submit" class="btn btn-primary">Add Task</button>
                    </form>
                </div>
                
                <div class="todos-section">
                    <h2>📋 Your Tasks</h2>
                    <div id="todosContainer">
                        <div class="empty-state">
                            <h3>No tasks yet!</h3>
                            <p>Add your first task or use AI to generate some ideas.</p>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="ai-section">
                <h2>🤖 AI Task Generator</h2>
                <p style="margin-bottom: 20px;">Let AI help you brainstorm tasks based on a topic or project!</p>
                <div class="ai-form">
                    <div style="flex: 1;">
                        <label for="aiTopic" style="color: white; margin-bottom: 8px;">Topic or Project</label>
                        <input type="text" id="aiTopic" placeholder="e.g., 'Learning Python', 'Home renovation', 'Wedding planning'">
                    </div>
                    <div>
                        <label for="aiCount" style="color: white; margin-bottom: 8px;">Number of Tasks</label>
                        <select id="aiCount">
                            <option value="3">3 tasks</option>
                            <option value="5" selected>5 tasks</option>
                            <option value="7">7 tasks</option>
                            <option value="10">10 tasks</option>
                        </select>
                    </div>
                    <button onclick="generateAITasks()" class="btn btn-success">✨ Generate Tasks</button>
                </div>
                <div class="loading" id="aiLoading">
                    🤖 AI is generating your tasks...
                </div>
            </div>
        </div>

        <script>
            let editingTodoId = null;

            // Load todos on page load
            window.onload = function() {
                loadTodos();
            }

            async function loadTodos() {
                try {
                    const response = await fetch('/todos');
                    const todos = await response.json();
                    displayTodos(todos);
                } catch (error) {
                    console.error('Error loading todos:', error);
                }
            }

            function displayTodos(todos) {
                const container = document.getElementById('todosContainer');
                
                if (todos.length === 0) {
                    container.innerHTML = `
                        <div class="empty-state">
                            <h3>No tasks yet!</h3>
                            <p>Add your first task or use AI to generate some ideas.</p>
                        </div>
                    `;
                    return;
                }

                container.innerHTML = todos.map(todo => `
                    <div class="todo-item ${todo.completed ? 'completed' : ''}">
                        <div class="todo-title">${todo.title}</div>
                        ${todo.description ? `<div class="todo-description">${todo.description}</div>` : ''}
                        <div class="todo-meta">
                            <span class="priority ${todo.priority}">${todo.priority}</span>
                            <span class="todo-date">Created: ${new Date(todo.created_at).toLocaleDateString()}</span>
                            ${todo.due_date ? `<span class="todo-date">Due: ${new Date(todo.due_date).toLocaleDateString()}</span>` : ''}
                        </div>
                        <div class="todo-actions">
                            <button onclick="toggleComplete(${todo.id})" class="btn ${todo.completed ? 'btn-warning' : 'btn-success'}">
                                ${todo.completed ? '↩️ Undo' : '✅ Complete'}
                            </button>
                            <button onclick="editTodo(${todo.id})" class="btn btn-primary">✏️ Edit</button>
                            <button onclick="deleteTodo(${todo.id})" class="btn btn-danger">🗑️ Delete</button>
                        </div>
                    </div>
                `).join('');
            }

            // Handle form submission
            document.getElementById('todoForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const formData = new FormData(e.target);
                const todoData = {
                    title: formData.get('title'),
                    description: formData.get('description'),
                    priority: formData.get('priority'),
                    due_date: formData.get('due_date') || null
                };

                try {
                    let response;
                    if (editingTodoId) {
                        response = await fetch(`/todos/${editingTodoId}`, {
                            method: 'PUT',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify(todoData)
                        });
                        editingTodoId = null;
                        document.querySelector('button[type="submit"]').textContent = 'Add Task';
                    } else {
                        response = await fetch('/todos', {
                            method: 'POST',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify(todoData)
                        });
                    }

                    if (response.ok) {
                        e.target.reset();
                        loadTodos();
                    }
                } catch (error) {
                    console.error('Error saving todo:', error);
                }
            });

            async function toggleComplete(id) {
                try {
                    await fetch(`/todos/${id}/toggle`, {method: 'PUT'});
                    loadTodos();
                } catch (error) {
                    console.error('Error toggling todo:', error);
                }
            }

            async function deleteTodo(id) {
                if (confirm('Are you sure you want to delete this task?')) {
                    try {
                        await fetch(`/todos/${id}`, {method: 'DELETE'});
                        loadTodos();
                    } catch (error) {
                        console.error('Error deleting todo:', error);
                    }
                }
            }

            async function editTodo(id) {
                try {
                    const response = await fetch(`/todos/${id}`);
                    const todo = await response.json();
                    
                    document.getElementById('title').value = todo.title;
                    document.getElementById('description').value = todo.description || '';
                    document.getElementById('priority').value = todo.priority;
                    document.getElementById('due_date').value = todo.due_date || '';
                    
                    editingTodoId = id;
                    document.querySelector('button[type="submit"]').textContent = 'Update Task';
                    
                    document.getElementById('title').focus();
                } catch (error) {
                    console.error('Error loading todo for edit:', error);
                }
            }

            async function generateAITasks() {
                const topic = document.getElementById('aiTopic').value.trim();
                const count = parseInt(document.getElementById('aiCount').value);
                
                if (!topic) {
                    alert('Please enter a topic or project!');
                    return;
                }

                document.getElementById('aiLoading').style.display = 'block';

                try {
                    const response = await fetch('/ai/generate-tasks', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({topic: topic, count: count})
                    });

                    const result = await response.json();
                    document.getElementById('aiLoading').style.display = 'none';

                    if (response.ok) {
                        alert(`✨ Generated ${result.generated_count} tasks for "${topic}"!`);
                        loadTodos();
                        document.getElementById('aiTopic').value = '';
                    } else {
                        alert('Error generating tasks. Please try again!');
                    }
                } catch (error) {
                    document.getElementById('aiLoading').style.display = 'none';
                    console.error('Error generating AI tasks:', error);
                    alert('Error generating tasks. Please try again!');
                }
            }
        </script>
    </body>
    </html>
    """
    return html_content

@app.get("/todos")
async def get_todos():
    return sorted(todos, key=lambda x: x["created_at"], reverse=True)

@app.post("/todos")
async def create_todo(todo: TodoCreate):
    global next_id, todos
    new_todo = {
        "id": next_id,
        "title": todo.title,
        "description": todo.description,
        "completed": False,
        "priority": todo.priority,
        "created_at": datetime.now().isoformat(),
        "due_date": todo.due_date
    }
    todos.append(new_todo)
    next_id += 1
    return new_todo

@app.get("/todos/{todo_id}")
async def get_todo(todo_id: int):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@app.put("/todos/{todo_id}")
async def update_todo(todo_id: int, todo: TodoCreate):
    existing_todo = next((t for t in todos if t["id"] == todo_id), None)
    if not existing_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    existing_todo.update({
        "title": todo.title,
        "description": todo.description,
        "priority": todo.priority,
        "due_date": todo.due_date
    })
    return existing_todo

@app.put("/todos/{todo_id}/toggle")
async def toggle_todo(todo_id: int):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todo["completed"] = not todo["completed"]
    return todo

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return {"message": "Todo deleted successfully"}

@app.post("/ai/generate-tasks")
async def generate_ai_tasks(request: AIGenerateRequest):
    global next_id, todos
    try:
        prompt = f"""
        Generate {request.count} specific, actionable tasks for the topic: "{request.topic}"
        
        Return ONLY a JSON array of tasks in this exact format:
        [
            {{"title": "Task title", "description": "Brief description", "priority": "high|medium|low"}},
            ...
        ]
        
        Make the tasks:
        1. Specific and actionable
        2. Relevant to the topic
        3. Varied in priority levels
        4. Practical and achievable
        5. Well-described but concise
        
        Topic: {request.topic}
        Number of tasks: {request.count}
        """

        response = groq_client.chat.completions.create(
            model="meta-llama/llama-4-maverick-17b-128e-instruct",
            messages=[
                {"role": "system", "content": "You are a helpful AI that generates practical task lists. Always respond with valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )

        # Parse the AI response
        ai_response = response.choices[0].message.content.strip()
        
        # Clean up the response to extract JSON
        if "```json" in ai_response:
            ai_response = ai_response.split("```json")[1].split("```")[0]
        elif "```" in ai_response:
            ai_response = ai_response.split("```")[1].split("```")[0]
        
        generated_tasks = json.loads(ai_response)
        
        # Add the generated tasks to our todo list
        created_count = 0
        
        for task in generated_tasks:
            new_todo = {
                "id": next_id,
                "title": task.get("title", "Generated Task"),
                "description": task.get("description", ""),
                "completed": False,
                "priority": task.get("priority", "medium"),
                "created_at": datetime.now().isoformat(),
                "due_date": None
            }
            todos.append(new_todo)
            next_id += 1
            created_count += 1

        return {"message": f"Generated {created_count} tasks successfully", "generated_count": created_count}

    except Exception as e:
        print(f"AI Error: {e}")
        # Fallback: generate some basic tasks
        fallback_tasks = [
            {"title": f"Research {request.topic}", "description": "Gather information and resources", "priority": "high"},
            {"title": f"Plan {request.topic} approach", "description": "Create a strategy and timeline", "priority": "high"},
            {"title": f"Start working on {request.topic}", "description": "Begin the first steps", "priority": "medium"},
            {"title": f"Review progress on {request.topic}", "description": "Evaluate what's been accomplished", "priority": "medium"},
            {"title": f"Complete {request.topic}", "description": "Finish and review the final outcome", "priority": "low"}
        ]
        
        # Add fallback tasks
        created_count = 0
        
        for i, task in enumerate(fallback_tasks[:request.count]):
            new_todo = {
                "id": next_id,
                "title": task["title"],
                "description": task["description"],
                "completed": False,
                "priority": task["priority"],
                "created_at": datetime.now().isoformat(),
                "due_date": None
            }
            todos.append(new_todo)
            next_id += 1
            created_count += 1

        return {"message": f"Generated {created_count} tasks successfully", "generated_count": created_count}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
