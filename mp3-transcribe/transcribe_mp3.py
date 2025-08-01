#!/usr/bin/env python3
"""
MP3 to Text Transcription Tool
This script transcribes all MP3 files in the current directory to text files
using OpenAI's Whisper model.
"""

import os
import glob
import whisper
from datetime import datetime
import sys

def get_timestamp():
    """Generate a timestamp string for file naming"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def transcribe_mp3_files():
    """
    Transcribe all MP3 files in the current directory
    """
    # Get current directory
    current_dir = os.getcwd()
    print(f"Working directory: {current_dir}")
    
    # Find all MP3 files
    mp3_files = glob.glob("*.mp3")
    
    if not mp3_files:
        print("No MP3 files found in the current directory.")
        return
    
    print(f"Found {len(mp3_files)} MP3 file(s): {mp3_files}")
    
    # Load Whisper model
    print("Loading Whisper model (this may take a moment on first run)...")
    try:
        # Using 'base' model for good balance of speed and accuracy
        # Options: tiny, base, small, medium, large
        model = whisper.load_model("base")
        print("Whisper model loaded successfully!")
    except Exception as e:
        print(f"Error loading Whisper model: {e}")
        print("Make sure you have whisper installed: pip install openai-whisper")
        return
    
    # Process each MP3 file
    for mp3_file in mp3_files:
        print(f"\nProcessing: {mp3_file}")
        
        try:
            # Transcribe the audio
            print("Transcribing... (this may take a while depending on file size)")
            result = model.transcribe(mp3_file)
            
            # Create output filename
            base_name = os.path.splitext(mp3_file)[0]
            timestamp = get_timestamp()
            output_file = f"{base_name}_{timestamp}.txt"
            
            # Save transcription to file
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(f"Transcription of: {mp3_file}\n")
                f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 50 + "\n\n")
                f.write(result["text"])
            
            print(f"✓ Transcription saved to: {output_file}")
            print(f"Preview: {result['text'][:100]}...")
            
        except Exception as e:
            print(f"✗ Error processing {mp3_file}: {e}")
    
    print("\nTranscription process completed!")

if __name__ == "__main__":
    print("MP3 to Text Transcription Tool")
    print("=" * 40)
    transcribe_mp3_files()
