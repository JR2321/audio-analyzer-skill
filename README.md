# Audio Analyzer Skill

An OpenClaw skill that gives AI agents the ability to analyze audio files. Transcribe vocals/lyrics with OpenAI Whisper, extract technical metadata with ffprobe, and generate spectrograms for visual frequency analysis.

## What It Does

- **Transcription:** Extracts lyrics, vocals, and spoken words with timestamps using OpenAI Whisper (runs locally, no API key needed)
- **Metadata:** Pulls duration, bitrate, sample rate, codec, channels, and ID3 tags via ffprobe
- **Spectrogram:** Generates a frequency spectrum visualization (PNG) for visual production analysis

## Requirements

- Python 3.11+
- PyTorch
- [openai-whisper](https://github.com/openai/whisper) (`pip install openai-whisper`)
- ffmpeg/ffprobe

## Usage

```bash
# Transcribe vocals/lyrics
python3 analyze-audio.py --transcribe track.mp3

# Get technical metadata
python3 analyze-audio.py --metadata track.mp3

# Full analysis (transcription + metadata + spectrogram)
python3 analyze-audio.py --full track.mp3

# Use a different Whisper model (tiny/base/small/medium/large)
python3 analyze-audio.py --transcribe --model small track.mp3
```

## Output

JSON to stdout:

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
    "text": "transcribed lyrics here...",
    "language": "en",
    "segments": [
      {"start": 0.0, "end": 4.2, "text": "first line..."}
    ]
  },
  "spectrogram": {
    "spectrogram_path": "/tmp/spectrogram.png"
  }
}
```

## Installing as an OpenClaw Skill

Copy the `SKILL.md` and `analyze-audio.py` files into your OpenClaw skills directory:

```bash
mkdir -p ~/.openclaw/skills/audio-analyzer
cp SKILL.md analyze-audio.py ~/.openclaw/skills/audio-analyzer/
```

Then install dependencies:

```bash
pip install openai-whisper
```

The skill will be automatically detected by OpenClaw when audio analysis is needed.

## Whisper Models

| Model | Size | Speed | Accuracy |
|-------|------|-------|----------|
| tiny | 39 MB | Fastest | Basic |
| base | 139 MB | Fast | Good (default) |
| small | 461 MB | Moderate | Better |
| medium | 1.5 GB | Slow | High |
| large | 2.9 GB | Slowest | Best |

## License

MIT
