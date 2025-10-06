@echo off
echo 🚀 Starting Career Recommendation System Backend...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.11+ and try again
    pause
    exit /b 1
)

REM Check if we're in the right directory
if not exist "main.py" (
    echo ❌ main.py not found
    echo Please run this script from the backend directory
    pause
    exit /b 1
)

REM Check if requirements are installed
python -c "import fastapi, uvicorn, pydantic" >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing requirements...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install requirements
        pause
        exit /b 1
    )
)

echo ✅ Starting server on http://localhost:8000
echo 📚 API docs will be available at http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

python main.py