@echo off
echo ========================================
echo   MantriMitra - Setup Script
echo ========================================
echo.

echo Step 1: Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Step 2: Creating data directories...
if not exist "data" mkdir data
if not exist "data\reports" mkdir data\reports
if not exist "models" mkdir models

echo.
echo Step 3: Checking Ollama installation...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: Ollama is not installed!
    echo Please install Ollama from: https://ollama.ai/download
    echo.
) else (
    echo Ollama is installed!
    echo.
    echo Checking for models...
    ollama list
    echo.
    echo If no models are listed, run: ollama pull llama2
)

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure Ollama is running: ollama serve
echo 2. Pull a model if needed: ollama pull llama2
echo 3. Start the application: streamlit run app.py
echo    OR double-click start.bat
echo.

pause
