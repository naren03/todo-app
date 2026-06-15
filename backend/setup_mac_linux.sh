#!/bin/bash
# Setup script for macOS/Linux - Creates venv and installs dependencies

echo ""
echo "========================================"
echo "  Todo App - macOS/Linux Setup Script"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python from https://www.python.org/downloads/"
    echo "Or use your package manager:"
    echo "  macOS: brew install python3"
    echo "  Ubuntu: sudo apt-get install python3 python3-pip python3-venv"
    exit 1
fi

echo "[1/4] Python found:"
python3 --version

# Check if we're in the backend directory
if [ ! -f "run.py" ]; then
    echo "ERROR: run.py not found. Please run this script from the backend/ directory"
    exit 1
fi

echo "[2/4] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

echo "[3/4] Activating virtual environment and installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "[4/4] Copying .env.example to .env (if not exists)..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env file from template"
else
    echo ".env already exists, skipping"
fi

echo ""
echo "========================================"
echo "  Setup Complete!"
echo "========================================"
echo ""
echo "To start the server, run:"
echo "  python run.py"
echo ""
echo "The app will be available at:"
echo "  http://localhost:8000"
echo ""
echo "To deactivate the virtual environment later, type:"
echo "  deactivate"
echo ""
