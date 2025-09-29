@echo off
echo Setting up ML Chatbot Environment (Simple Version)...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies (this may take a few minutes)...
pip install --only-binary=all flask scikit-learn joblib flask-cors

echo Training the model...
python train_model.py

echo Setup complete! 
echo.
echo To run the application:
echo 1. Run: run.bat
echo 2. Open browser: http://localhost:5000
pause