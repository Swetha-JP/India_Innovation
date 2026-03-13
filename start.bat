@echo off
echo ========================================
echo   MantriMitra - AI Co-Pilot Launcher
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo.
echo Checking if Ollama is running...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo WARNING: Ollama is not running!
    echo Please start Ollama in another terminal: ollama serve
    echo.
    pause
)

echo.
echo Starting MantriMitra...
echo.
echo The application will open in your default browser.
echo Press Ctrl+C to stop the server.
echo.

streamlit run app.py

pause
