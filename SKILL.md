# Audio Analyzer Skill

Analyze audio files (MP3, WAV, FLAC, M4A, OGG) to provide music feedback.

## When to Use
- User shares an audio file and asks for feedback, review, or analysis
- User asks you to "listen to" a track
- User wants lyrics transcribed from a song
- User asks about tempo, key, duration, or production quality of a track

## How It Works

### 1. Transcription (Whisper)
Run `analyze-audio.py` with `--transcribe` to extract lyrics/vocals:

```bash
python3 skills/audio-analyzer/analyze-audio.py --transcribe /path/to/audio.mp3
```

Uses OpenAI Whisper (runs locally, no API key). Downloads the `base` model on first run (~150MB).

### 2. Audio Metadata (ffprobe)
Run with `--metadata` to get technical details (duration, bitrate, sample rate, codec, channels):

```bash
python3 skills/audio-analyzer/analyze-audio.py --metadata /path/to/audio.mp3
```

### 3. Full Analysis (both)
Run with `--full` for transcription + metadata combined:

```bash
python3 skills/audio-analyzer/analyze-audio.py --full /path/to/audio.mp3
```

### 4. Spectral Analysis
Run with `--spectrum` to generate a frequency spectrum visualization (PNG):

```bash
python3 skills/audio-analyzer/analyze-audio.py --spectrum /path/to/audio.mp3
```

Outputs a spectrogram image to `/tmp/spectrogram.png`.

## Output Format
JSON to stdout. Example:

```json
{
  "file": "track.mp3",
  "metadata": {
    "duration_seconds": 214.5,
    "bitrate": "320 kb/s",
    "sample_rate": "44100 Hz",
    "codec": "mp3",
    "channels": 2
  },
  "transcription": {
    "text": "full transcribed text here...",
    "segments": [
      {"start": 0.0, "end": 4.2, "text": "first line..."}
    ],
    "language": "en"
  }
}
```

## Giving Feedback

After running analysis, provide feedback on:
- **Lyrics/vocals:** Flow, wordplay, delivery, theme, hooks
- **Production:** Based on metadata (bitrate, sample rate) and spectrogram if generated
- **Structure:** Segment timing can reveal verse/chorus/bridge patterns
- **Mix quality:** Channel count, codec quality, dynamic range clues from spectrogram

Be honest and specific. Reference timestamps when discussing particular sections.

## Models
Whisper models (tradeoff: speed vs accuracy):
- `tiny` — fastest, least accurate
- `base` — good default (recommended)
- `small` — better accuracy, slower
- `medium` — high accuracy, much slower
- `large` — best accuracy, very slow (needs lots of RAM)

Override with `--model small` etc.

## Requirements
- Python 3.11+
- openai-whisper (pip)
- ffmpeg/ffprobe
- PyTorch (pre-installed)
