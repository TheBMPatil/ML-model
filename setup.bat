@echo off
echo Setting up ML Chatbot Environment...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install -r requirements.txt

echo Training the model...
python train_model.py

echo Setup complete! 
echo.
echo To run the application:
echo 1. Activate environment: venv\Scripts\activate.bat
echo 2. Start server: python app.py
echo 3. Open browser: http://localhost:5000
pause