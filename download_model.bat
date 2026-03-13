@echo off
echo ========================================
echo   Downloading AI Model for MantriMitra
echo ========================================
echo.
echo This will download llama2 model (~4GB)
echo It may take 5-15 minutes depending on your internet speed.
echo.
pause
echo.
echo Starting download...
echo.

cd /d C:\Users\jpswe\AppData\Local\Programs\Ollama
ollama.exe pull llama2

echo.
echo ========================================
if errorlevel 1 (
    echo ERROR: Download failed!
    echo Please check your internet connection.
) else (
    echo SUCCESS: Model downloaded!
    echo You can now use MantriMitra.
)
echo ========================================
echo.
pause
