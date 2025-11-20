#!/bin/bash

echo "=========================================="
echo "CyberSecurity Demo Tools - Quick Setup"
echo "=========================================="

# Check Python version
echo -e "\n[1/4] Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

# Create virtual environment
echo -e "\n[2/4] Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo -e "\n[3/4] Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo -e "\n[4/4] Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo -e "\n=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo -e "\nTo activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo -e "\nTo test the tools, try:"
echo "  python caesar_cipher/cipher.py 'Hello World' -s 5 -m encrypt"
echo "  python phishing_detector/detector.py 'https://google.com'"
echo -e "\nFor more info, see README.md"
echo "=========================================="
