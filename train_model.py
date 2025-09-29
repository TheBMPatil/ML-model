from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

# Expanded training data for chatbot
training_data = [
    # Greetings
    ("hello", "greeting"), ("hi", "greeting"), ("hey", "greeting"), ("good morning", "greeting"),
    ("good afternoon", "greeting"), ("good evening", "greeting"), ("how are you", "greeting"),
    ("what's up", "greeting"), ("howdy", "greeting"), ("greetings", "greeting"),
    
    # Identity
    ("what's your name", "identity"), ("who are you", "identity"), ("tell me about yourself", "identity"),
    ("what are you", "identity"), ("are you human", "identity"), ("are you a bot", "identity"),
    
    # Capabilities
    ("what can you do", "capability"), ("how can you help", "capability"), ("what are your features", "capability"),
    ("what's your purpose", "capability"), ("what do you know", "capability"),
    
    # Help
    ("help me", "help"), ("I need help", "help"), ("can you help", "help"), ("assist me", "help"),
    ("I'm stuck", "help"), ("support", "help"), ("I need assistance", "help"),
    
    # Gratitude
    ("thank you", "gratitude"), ("thanks", "gratitude"), ("appreciate it", "gratitude"),
    ("thanks a lot", "gratitude"), ("much appreciated", "gratitude"), ("cheers", "gratitude"),
    
    # Goodbye
    ("bye", "goodbye"), ("goodbye", "goodbye"), ("see you later", "goodbye"), ("farewell", "goodbye"),
    ("catch you later", "goodbye"), ("take care", "goodbye"), ("until next time", "goodbye"),
    
    # Time
    ("what time is it", "time"), ("what day is it", "time"), ("current time", "time"),
    ("what's the date", "time"), ("today's date", "time"), ("tell me the time", "time"),
    ("show me the date", "time"), ("what's today", "time"), ("current date", "time"),
    
    # Math
    ("calculate 5 + 3", "math"), ("what is 10 - 4", "math"), ("multiply 6 by 7", "math"),
    ("divide 20 by 4", "math"), ("solve 15 + 25", "math"), ("compute 100 / 5", "math"),
    ("what's 8 * 9", "math"), ("calculate", "math"), ("do math", "math"),
    
    # App launching
    ("open chrome", "app"), ("launch vs code", "app"), ("start notepad", "app"),
    ("open calculator", "app"), ("launch youtube", "app"), ("open browser", "app"),
    ("start vscode", "app"), ("open visual studio code", "app"), ("launch chrome", "app"),
    
    # Weather
    ("what's the weather", "weather"), ("how's the weather", "weather"), ("weather forecast", "weather"),
    ("is it raining", "weather"), ("temperature today", "weather"), ("weather update", "weather"),
    
    # Entertainment
    ("tell me a joke", "entertainment"), ("make me laugh", "entertainment"), ("something funny", "entertainment"),
    ("entertain me", "entertainment"), ("tell me a story", "entertainment"), ("fun fact", "entertainment"),
    
    # Questions
    ("how old are you", "personal"), ("where are you from", "personal"), ("do you have feelings", "personal"),
    ("are you smart", "personal"), ("what do you think", "personal"),
    
    # Technology
    ("what is AI", "tech"), ("explain machine learning", "tech"), ("how do you work", "tech"),
    ("what is programming", "tech"), ("tell me about computers", "tech"),
    
    # Small talk
    ("how's your day", "smalltalk"), ("what's new", "smalltalk"), ("how are things", "smalltalk"),
    ("what's happening", "smalltalk"), ("nice to meet you", "smalltalk"),
    
    # FAQs
    ("how do I use this bot", "faq"), ("what commands work", "faq"), ("bot instructions", "faq"),
    ("help commands", "faq"), ("what can I ask", "faq"), ("bot features", "faq"),
    ("how to calculate", "faq"), ("math examples", "faq"), ("app list", "faq"),
    
    # Context
    ("remember this", "context"), ("do you remember", "context"), ("what did I say", "context"),
    ("previous message", "context"), ("conversation history", "context"), ("forget that", "context")
]

# Responses for each intent
responses = {
    "greeting": ["Hello! How can I help you today?", "Hi there! What can I do for you?", "Great to see you! How are you doing?", "Hello! Nice to chat with you!"],
    "identity": ["I'm NEXUS, your AI assistant!", "I'm NEXUS - a helpful chatbot created to assist you!", "I'm NEXUS, an AI-powered assistant here to help!", "I'm NEXUS, your intelligent companion!"],
    "capability": ["I can chat, tell time, do math calculations, and open applications!", "I can help with conversations, calculations, system time, and launching apps!", "I'm here for chat, math, time info, and opening programs!"],
    "help": ["I'm here to help! What do you need assistance with?", "Sure! How can I assist you?", "I'd be happy to help! What's on your mind?", "Let me know what you need help with!"],
    "gratitude": ["You're welcome!", "Happy to help!", "Glad I could assist!", "Anytime! That's what I'm here for!", "My pleasure!"],
    "goodbye": ["Goodbye! Have a great day!", "See you later!", "Take care!", "Until next time!", "Farewell! Come back anytime!"],
    "time": ["Let me get the current time for you!"],
    "math": ["I can help with that calculation!"],
    "app": ["I'll try to open that application for you!"],
    "weather": ["I don't have weather data, but you can check a weather app!", "Try checking your local weather service!", "I wish I could tell you, but I don't have weather access!"],
    "entertainment": ["Why don't scientists trust atoms? Because they make up everything!", "What do you call a fake noodle? An impasta!", "Why did the scarecrow win an award? He was outstanding in his field!", "What's the best thing about Switzerland? I don't know, but the flag is a big plus!"],
    "personal": ["I'm just a computer program, so I don't have personal experiences like humans do!", "As an AI, I don't have age, feelings, or a physical location!", "I exist only as software to help and chat with you!"],
    "tech": ["AI is technology that enables machines to simulate human intelligence!", "Machine learning helps computers learn from data without explicit programming!", "I work by processing your text and finding the best response based on my training!"],
    "smalltalk": ["I'm doing well, thanks for asking!", "Things are going great! How about you?", "Nice to meet you too!", "I'm here and ready to chat whenever you are!"],
    "faq": ["I can help with: Chat, Time/Date, Math (+ - * /), Open Apps (Chrome, VS Code, Calculator, Notepad, YouTube). Try: 'What time is it?', 'Calculate 5+3', 'Open Chrome'"],
    "context": ["I can remember our conversation during this session, but I don't store data between sessions for privacy."]
}

def train_model():
    # Prepare data
    texts = [item[0] for item in training_data]
    labels = [item[1] for item in training_data]
    
    # Create pipeline
    model = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('classifier', MultinomialNB())
    ])
    
    # Train model
    model.fit(texts, labels)
    
    # Save model and responses
    joblib.dump(model, 'chatbot_model.pkl')
    joblib.dump(responses, 'responses.pkl')
    
    print(f"Model trained successfully with {len(training_data)} examples!")
    return model

if __name__ == "__main__":
    train_model()