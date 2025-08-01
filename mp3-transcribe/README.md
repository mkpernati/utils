# MP3 to CSV Transcription Tool with Speaker Identification

This enhanced tool transcribes MP3 files to CSV format with timestamps in HH:MM:SS format and automatic speaker identification.

## 🚀 Features

- **CSV Output Format** with structured columns
- **Timestamp Format**: HH:MM:SS for easy reading
- **Speaker Identification**: Automatic detection of Speaker1, Speaker2, etc.
- **Sentence-level Segmentation** for better readability
- **Metadata Headers** with source file and generation info
- **Multiple File Processing** in batch
- **High-Quality Transcription** using OpenAI Whisper

## 📊 CSV Output Format

The output CSV contains these columns:
- **START_TIME**: Segment start time (HH:MM:SS)
- **END_TIME**: Segment end time (HH:MM:SS) 
- **DURATION**: Segment duration (seconds)
- **SPEAKER**: Speaker identification (Speaker1, Speaker2, etc.)
- **TRANSCRIPT**: The actual transcribed text

## 📁 Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or manually:
   ```bash
   pip install openai-whisper pandas numpy torch torchaudio
   ```

## 🎯 Usage

1. **Place your MP3 files** in the current directory
2. **Run the enhanced transcription tool:**
   ```bash
   python3 transcribe_mp3_csv.py
   ```

## 📄 Output Example

For a file called `meeting.mp3`, you'll get `meeting_20240801_143522.csv`:

```csv
Source File:,meeting.mp3,,,
Generated:,2024-08-01 14:35:22,,,
Total Segments:,45,,,
,,,
START_TIME,END_TIME,DURATION,SPEAKER,TRANSCRIPT
00:00:05,00:00:12,7.2s,Speaker1,Good morning everyone and welcome to today's meeting
00:00:15,00:00:23,8.1s,Speaker2,Thank you for having me. I'd like to discuss the quarterly results
00:00:25,00:00:31,6.5s,Speaker1,That sounds great. Let's start with the revenue numbers
```

## 🔧 Speaker Identification

The tool uses intelligent heuristics to identify different speakers:

- **Pause Detection**: Longer pauses may indicate speaker changes
- **Speech Patterns**: Different conversation styles and phrases
- **Question/Response Flow**: Automatic detection of Q&A patterns
- **Basic Audio Analysis**: Simple voice characteristic changes

### 🔬 Advanced Speaker Identification

For more accurate speaker identification, consider these improvements:

1. **Install pyannote-audio** for professional speaker diarization:
   ```bash
   pip install pyannote-audio
   ```

2. **Use voice activity detection** for better segmentation
3. **Train custom models** on your specific audio types

## ⚙️ Customization Options

You can modify the script parameters:

```python
# In transcribe_mp3_csv.py, adjust these settings:

# Minimum gap to detect speaker change (seconds)
min_speaker_change_gap = 2.0

# Whisper model size (tiny, base, small, medium, large)
model = whisper.load_model("base")

# Sentence splitting for long segments
split_long_segments = True
max_segment_length = 10  # seconds
```

## 📋 Comparison: Text vs CSV Output

| Feature | Original Tool | CSV Tool |
|---------|---------------|----------|
| Output Format | Plain text | Structured CSV |
| Timestamps | File creation only | Per-segment HH:MM:SS |
| Speaker ID | No | Yes (Speaker1, Speaker2...) |
| Searchable | Basic | Excel/DB compatible |
| Time Navigation | No | Yes, precise timing |
| Analysis Ready | No | Yes, data analysis ready |

## 🚀 Batch Processing

The tool automatically processes all MP3 files in the current directory:

```bash
# Your directory structure:
audio-files/
├── meeting1.mp3
├── interview.mp3
└── conference.mp3

# After running the tool:
audio-files/
├── meeting1.mp3
├── meeting1_20240801_143522.csv      ← New!
├── interview.mp3  
├── interview_20240801_143530.csv     ← New!
├── conference.mp3
└── conference_20240801_143545.csv    ← New!
```

## 🔍 CSV Analysis Tips

Once you have CSV files, you can:

1. **Open in Excel/Google Sheets** for easy viewing
2. **Filter by speaker** to see individual contributions
3. **Search transcript text** across all segments
4. **Calculate speaking time** per speaker
5. **Export specific time ranges** for clips
6. **Import into databases** for larger analysis

## 🛠️ Troubleshooting

**Long processing time?**
- First run downloads Whisper model (~1GB)
- Use smaller model: `whisper.load_model("tiny")`

**Inaccurate speaker detection?**
- Adjust `min_speaker_change_gap` parameter
- Consider manual post-processing for critical transcripts

**Memory issues?**
- Process files one at a time
- Use smaller Whisper model

## 📚 Requirements

- Python 3.7+
- Internet connection (first-time model download)
- ~2GB disk space for Whisper models
- Sufficient RAM for audio processing

## 🎭 Current Files

- `transcribe_mp3_csv.py`: Enhanced CSV transcription script
- `transcribe_mp3.py`: Original text-only script  
- `requirements.txt`: Updated dependencies
- `install.sh`: Installation script
- `README.md`: This documentation

## 🚦 Next Steps

1. Run the new CSV transcription tool
2. Open results in Excel/Sheets for analysis
3. Fine-tune speaker detection parameters
4. Consider upgrading to pyannote-audio for production use

The CSV format makes your transcriptions much more useful for analysis, searching, and integration with other tools!
