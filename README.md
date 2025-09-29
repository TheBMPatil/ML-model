# ML Chatbot Project

A complete machine learning chatbot with training, deployment, and web interface.

## Features
- Intent classification using Naive Bayes
- Flask REST API backend
- Interactive web frontend
- Local deployment ready

## Quick Start

### Option 1: Automated Setup
```bash
setup.bat
```

### Option 2: Manual Setup
1. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate.bat
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Train the model:
   ```bash
   python train_model.py
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open browser: http://localhost:5000

## Project Structure
```
ML model/
├── app.py              # Flask backend API
├── train_model.py      # ML model training
├── requirements.txt    # Dependencies
├── templates/
│   └── index.html     # Frontend interface
├── setup.bat          # Automated setup
├── run.bat            # Quick run script
└── README.md          # This file
```

## API Endpoints
- `GET /` - Web interface
- `POST /chat` - Chat with bot
- `GET /health` - Health check

## System Requirements
- Python 3.7+
- 4GB+ RAM
- Windows OS