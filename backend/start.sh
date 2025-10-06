#!/bin/bash

echo "🚀 Starting Career Recommendation System Backend..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed or not in PATH"
    echo "Please install Python 3.11+ and try again"
    exit 1
fi

# Check if we're in the right directory
if [[ ! -f "main.py" ]]; then
    echo "❌ main.py not found"
    echo "Please run this script from the backend directory"
    exit 1
fi

# Check if virtual environment exists, create if not
if [[ ! -d "venv" ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
python -c "import fastapi, uvicorn, pydantic" 2>/dev/null
if [[ $? -ne 0 ]]; then
    echo "📦 Installing requirements..."
    pip install -r requirements.txt
    if [[ $? -ne 0 ]]; then
        echo "❌ Failed to install requirements"
        exit 1
    fi
fi

echo "✅ Starting server on http://localhost:8000"
echo "📚 API docs will be available at http://localhost:8000/docs"
echo
echo "Press Ctrl+C to stop the server"
echo

python main.py