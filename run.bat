@echo off
echo ========================================
echo   MantriMitra - Complete Setup
echo ========================================
echo.

set OLLAMA_PATH=C:\Users\jpswe\AppData\Local\Programs\Ollama

echo Step 1: Checking Ollama...
%OLLAMA_PATH%\ollama.exe --version
if errorlevel 1 (
    echo ERROR: Ollama not found!
    pause
    exit /b 1
)
echo Ollama is installed!
echo.

echo Step 2: Checking for models...
%OLLAMA_PATH%\ollama.exe list | find "llama2" >nul
if errorlevel 1 (
    echo No llama2 model found. Downloading now...
    echo This will take 5-15 minutes depending on your internet speed.
    echo Please wait...
    %OLLAMA_PATH%\ollama.exe pull llama2
    if errorlevel 1 (
        echo ERROR: Failed to download model
        pause
        exit /b 1
    )
    echo Model downloaded successfully!
) else (
    echo llama2 model already installed!
)
echo.

echo Step 3: Starting MantriMitra Web Application...
echo.
echo The application will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the server.
echo.

cd C:\mantrimitra
streamlit run app.py

pause
