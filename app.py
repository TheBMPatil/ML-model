from flask import Flask, request, jsonify, render_template, session
from flask_cors import CORS
import joblib
import random
import os
import re
import subprocess
from datetime import datetime
import traceback

app = Flask(__name__)
app.secret_key = 'chatbot_session_key_2024'
CORS(app)

# Session storage for context
user_sessions = {}

# Load model and responses
model = None
responses = None

def load_model():
    global model, responses
    try:
        model = joblib.load('chatbot_model.pkl')
        responses = joblib.load('responses.pkl')
        print("Model loaded successfully!")
    except FileNotFoundError:
        print("Model not found. Please train the model first.")

@app.route('/')
def home():
    return render_template('index.html')

def get_session_id():
    return request.remote_addr + '_' + str(hash(request.headers.get('User-Agent', '')))

def get_user_context(session_id):
    if session_id not in user_sessions:
        user_sessions[session_id] = {'messages': [], 'remember': None}
    return user_sessions[session_id]

def add_to_context(session_id, user_msg, bot_response):
    context = get_user_context(session_id)
    context['messages'].append({'user': user_msg, 'bot': bot_response})
    if len(context['messages']) > 10:  # Keep last 10 exchanges
        context['messages'].pop(0)

def handle_time():
    try:
        now = datetime.now()
        return f"Current time: {now.strftime('%I:%M %p')} | Date: {now.strftime('%B %d, %Y')} | Day: {now.strftime('%A')}"
    except Exception as e:
        return f"Sorry, couldn't get the time. Error: {str(e)}"

def handle_math(message):
    try:
        # Extract numbers and operators
        pattern = r'(\d+(?:\.\d+)?)\s*([+\-*/])\s*(\d+(?:\.\d+)?)'
        match = re.search(pattern, message)
        
        if match:
            num1, operator, num2 = match.groups()
            num1, num2 = float(num1), float(num2)
            
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    return "Cannot divide by zero!"
                result = num1 / num2
            
            return f"{num1} {operator} {num2} = {result}"
        
        return "Please provide a math expression like '5 + 3' or '10 * 2'"
    except Exception as e:
        return f"Math calculation error: {str(e)}"

def handle_app(message):
    try:
        apps = {
            'chrome': ['chrome.exe', 'google chrome'],
            'vscode': ['code.exe', 'code', 'visual studio code'],
            'notepad': ['notepad.exe', 'notepad'],
            'calculator': ['calc.exe', 'calculator'],
            'youtube': ['https://youtube.com']
        }
        
        message_lower = message.lower()
        
        for app_name, commands in apps.items():
            if any(cmd in message_lower for cmd in [app_name] + commands):
                if app_name == 'youtube':
                    subprocess.run(['start', commands[0]], shell=True)
                    return f"Opening YouTube in your default browser!"
                else:
                    subprocess.run([commands[0]], shell=True)
                    return f"Opening {app_name.title()}!"
        
        return "I can open: Chrome, VS Code, Notepad, Calculator, or YouTube. Just ask!"
    except Exception as e:
        return f"Couldn't open application: {str(e)}"

def handle_context(session_id, message):
    try:
        context = get_user_context(session_id)
        message_lower = message.lower()
        
        if 'remember this' in message_lower:
            # Extract what to remember
            remember_text = message.split(':', 1)[-1].strip() if ':' in message else message
            context['remember'] = remember_text
            return "I'll remember our conversation during this session!"
        elif 'forget' in message_lower:
            context['messages'] = []
            context['remember'] = None
            return "I've cleared our conversation history."
        elif any(word in message_lower for word in ['what did i say', 'previous', 'earlier']):
            if context['messages']:
                last_exchange = context['messages'][-1]
                return f"You last said: '{last_exchange['user']}'"
            return "We haven't talked about anything yet in this session."
        elif 'my name' in message_lower or 'whats my name' in message_lower:
            if 'remember' in context and 'name' in str(context.get('remember', '')).lower():
                return f"Based on what you told me: {context['remember']}"
            return "You haven't told me your name yet. Try saying 'Remember this: My name is [your name]'"
        
        return "I can remember our conversation during this session, but I don't store data between sessions for privacy."
    except Exception as e:
        return f"Context error: {str(e)}"

@app.route('/chat', methods=['POST'])
def chat():
    try:
        if model is None:
            return jsonify({"error": "Model not loaded. Please restart the server."}), 500
        
        user_message = request.json.get('message', '').strip()
        if not user_message:
            return jsonify({"error": "Empty message received"}), 400
        
        session_id = get_session_id()
        
        # Predict intent
        predicted_intent = model.predict([user_message])[0]
        
        # Check for context-related queries first
        message_lower = user_message.lower()
        if any(phrase in message_lower for phrase in ['remember this', 'what did i say', 'my name', 'whats my name', 'forget']):
            response = handle_context(session_id, user_message)
        # Handle other intents
        elif predicted_intent == 'time':
            response = handle_time()
        elif predicted_intent == 'math':
            response = handle_math(user_message)
        elif predicted_intent == 'app':
            response = handle_app(user_message)
        elif predicted_intent == 'context':
            response = handle_context(session_id, user_message)
        elif predicted_intent in responses:
            response = random.choice(responses[predicted_intent])
        else:
            response = "I'm not sure how to respond to that. Try asking about time, math, opening apps, or general chat!"
        
        # Add to conversation context
        add_to_context(session_id, user_message, response)
        
        return jsonify({
            "response": response,
            "intent": predicted_intent,
            "session_id": session_id[:8]  # Show partial session ID
        })
        
    except Exception as e:
        error_msg = f"Server error: {str(e)}"
        print(f"Chat error: {traceback.format_exc()}")
        return jsonify({"error": error_msg}), 500

@app.route('/health')
def health():
    try:
        return jsonify({
            "status": "healthy", 
            "model_loaded": model is not None,
            "active_sessions": len(user_sessions),
            "features": ["chat", "time", "math", "apps", "context"]
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    load_model()
    app.run(debug=True, host='0.0.0.0', port=5000)