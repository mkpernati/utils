#!/bin/bash
# Installation script for MP3 transcription tool

echo "Installing MP3 Transcription Tool Dependencies..."
echo "=============================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python first."
    exit 1
fi

echo "✓ Python3 found"

# Install pip if not available
if ! command -v pip3 &> /dev/null; then
    echo "Installing pip..."
    python3 -m ensurepip --upgrade
fi

echo "✓ pip3 found"

# Install requirements
echo "Installing Python packages..."
pip3 install -r requirements.txt

echo ""
echo "Installation complete! 🎉"
echo ""
echo "To use the transcription tool:"
echo "1. Navigate to this directory in terminal"
echo "2. Run: python3 transcribe_mp3.py"
echo ""
echo "The tool will transcribe all MP3 files in the current directory."
