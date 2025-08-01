#!/usr/bin/env python3
"""
MP3 to CSV Transcription Tool with Speaker Identification
This script transcribes MP3 files to CSV format with timestamps and speaker labels
"""

import os
import glob
import whisper
import pandas as pd
from datetime import datetime, timedelta
import sys
import re
from typing import List, Dict, Tuple

def get_timestamp():
    """Generate a timestamp string for file naming"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def seconds_to_timestamp(seconds: float) -> str:
    """Convert seconds to HH:MM:SS format"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"

def detect_speaker_changes(segments: List[Dict], min_speaker_change_gap: float = 2.0) -> List[Dict]:
    """
    Simple speaker detection based on pause length and audio characteristics
    This is a basic implementation - for advanced speaker diarization, 
    consider using pyannote-audio or similar libraries
    """
    if not segments:
        return segments
    
    # Initialize first segment with Speaker1
    current_speaker = "Speaker1"
    speaker_count = 1
    last_end_time = 0
    
    enhanced_segments = []
    
    for i, segment in enumerate(segments):
        start_time = segment['start']
        gap = start_time - last_end_time
        
        # Simple heuristic: if there's a significant gap, assume speaker change
        # In a real implementation, you'd use audio features, voice characteristics, etc.
        if gap > min_speaker_change_gap and i > 0:
            # Check if the text style/content suggests a different speaker
            # This is a very basic heuristic
            text = segment['text'].strip()
            
            # Look for patterns that might indicate speaker changes
            speaker_indicators = [
                text.startswith(('Thank you', 'Yes,', 'No,', 'Well,', 'So,')),
                '?' in text and len(text) < 50,  # Short questions
                any(word in text.lower() for word in ['hello', 'hi', 'good morning', 'good afternoon'])
            ]
            
            if any(speaker_indicators) or gap > min_speaker_change_gap * 2:
                speaker_count += 1
                current_speaker = f"Speaker{speaker_count}"
        
        # Add speaker information to segment
        enhanced_segment = segment.copy()
        enhanced_segment['speaker'] = current_speaker
        enhanced_segments.append(enhanced_segment)
        
        last_end_time = segment['end']
    
    return enhanced_segments

def create_csv_from_segments(segments: List[Dict], output_file: str, mp3_filename: str):
    """Create CSV file from transcription segments"""
    
    # Prepare data for CSV
    csv_data = []
    
    for segment in segments:
        start_time = seconds_to_timestamp(segment['start'])
        end_time = seconds_to_timestamp(segment['end'])
        speaker = segment.get('speaker', 'Speaker1')
        text = segment['text'].strip()
        
        # Split long segments into sentences for better readability
        sentences = re.split(r'[.!?]+', text)
        
        # Calculate time duration for sentence splitting
        segment_duration = segment['end'] - segment['start']
        
        if len(sentences) > 1 and segment_duration > 10:  # Split if segment > 10 seconds
            sentence_duration = segment_duration / len([s for s in sentences if s.strip()])
            current_time = segment['start']
            
            for sentence in sentences:
                sentence = sentence.strip()
                if sentence:
                    sentence_start = seconds_to_timestamp(current_time)
                    current_time += sentence_duration
                    sentence_end = seconds_to_timestamp(min(current_time, segment['end']))
                    
                    csv_data.append({
                        'start_time': sentence_start,
                        'end_time': sentence_end,
                        'duration': f"{sentence_duration:.1f}s",
                        'speaker': speaker,
                        'text': sentence
                    })
        else:
            # Keep as single entry
            duration = segment['end'] - segment['start']
            csv_data.append({
                'start_time': start_time,
                'end_time': end_time,
                'duration': f"{duration:.1f}s",
                'speaker': speaker,
                'text': text
            })
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(csv_data)
    
    # Add metadata at the top
    metadata_df = pd.DataFrame([
        {'start_time': 'Source File:', 'end_time': mp3_filename, 'duration': '', 'speaker': '', 'text': ''},
        {'start_time': 'Generated:', 'end_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'duration': '', 'speaker': '', 'text': ''},
        {'start_time': 'Total Segments:', 'end_time': str(len(csv_data)), 'duration': '', 'speaker': '', 'text': ''},
        {'start_time': '', 'end_time': '', 'duration': '', 'speaker': '', 'text': ''},  # Empty row
        {'start_time': 'START_TIME', 'end_time': 'END_TIME', 'duration': 'DURATION', 'speaker': 'SPEAKER', 'text': 'TRANSCRIPT'}
    ])
    
    final_df = pd.concat([metadata_df, df], ignore_index=True)
    final_df.to_csv(output_file, index=False, header=False)
    
    return len(csv_data)

def transcribe_mp3_files():
    """
    Transcribe all MP3 files in the current directory to CSV format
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
        # Using 'base' model with word_timestamps enabled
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
            # Transcribe with word-level timestamps
            print("Transcribing with detailed timestamps...")
            result = model.transcribe(
                mp3_file, 
                word_timestamps=True,
                verbose=False  # Reduce console output
            )
            
            # Extract segments with timestamps
            segments = result.get("segments", [])
            
            if not segments:
                print(f"No segments found in {mp3_file}")
                continue
            
            print(f"Found {len(segments)} segments")
            
            # Apply speaker detection
            print("Applying speaker identification...")
            enhanced_segments = detect_speaker_changes(segments)
            
            # Count unique speakers
            speakers = set(seg.get('speaker', 'Speaker1') for seg in enhanced_segments)
            print(f"Identified {len(speakers)} potential speakers: {', '.join(sorted(speakers))}")
            
            # Create output filename
            base_name = os.path.splitext(mp3_file)[0]
            timestamp = get_timestamp()
            csv_file = f"{base_name}_{timestamp}.csv"
            
            # Save to CSV
            segment_count = create_csv_from_segments(enhanced_segments, csv_file, mp3_file)
            
            print(f"✓ CSV transcription saved to: {csv_file}")
            print(f"✓ Total transcript entries: {segment_count}")
            print(f"✓ Speakers identified: {len(speakers)}")
            
            # Show preview of first few entries
            try:
                df_preview = pd.read_csv(csv_file, header=None)
                print(f"\nPreview of {csv_file}:")
                print("=" * 80)
                for i in range(min(10, len(df_preview))):
                    row = df_preview.iloc[i]
                    if i >= 5 and len(str(row[4])) > 10:  # Skip metadata rows
                        print(f"{row[0]} | {row[3]} | {str(row[4])[:60]}...")
                print("=" * 80)
            except Exception as e:
                print(f"Could not show preview: {e}")
            
        except Exception as e:
            print(f"✗ Error processing {mp3_file}: {e}")
    
    print("\nTranscription process completed!")
    print("\n📝 CSV Format Information:")
    print("Columns: START_TIME | END_TIME | DURATION | SPEAKER | TRANSCRIPT")
    print("Time Format: HH:MM:SS")
    print("Speakers: Speaker1, Speaker2, Speaker3, etc.")

if __name__ == "__main__":
    print("MP3 to CSV Transcription Tool with Speaker Identification")
    print("=" * 60)
    transcribe_mp3_files()
