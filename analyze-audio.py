#!/usr/bin/env python3
"""Audio analyzer: transcription (Whisper) + metadata (ffprobe) + spectrogram."""

import argparse
import json
import subprocess
import sys
import os

def get_metadata(filepath):
    """Extract audio metadata via ffprobe."""
    cmd = [
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", "-show_streams", filepath
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return {"error": f"ffprobe failed: {result.stderr.strip()}"}
    
    data = json.loads(result.stdout)
    fmt = data.get("format", {})
    
    # Find audio stream
    audio_stream = None
    for s in data.get("streams", []):
        if s.get("codec_type") == "audio":
            audio_stream = s
            break
    
    meta = {
        "duration_seconds": round(float(fmt.get("duration", 0)), 2),
        "bitrate": f"{int(fmt.get('bit_rate', 0)) // 1000} kb/s" if fmt.get("bit_rate") else "unknown",
        "format": fmt.get("format_name", "unknown"),
        "size_mb": round(int(fmt.get("size", 0)) / (1024 * 1024), 2),
        "tags": fmt.get("tags", {})
    }
    
    if audio_stream:
        meta["codec"] = audio_stream.get("codec_name", "unknown")
        meta["sample_rate"] = f"{audio_stream.get('sample_rate', 'unknown')} Hz"
        meta["channels"] = audio_stream.get("channels", 0)
        meta["channel_layout"] = audio_stream.get("channel_layout", "unknown")
        meta["bit_depth"] = audio_stream.get("bits_per_raw_sample", "unknown")
    
    return meta


def transcribe(filepath, model_name="base"):
    """Transcribe audio using Whisper."""
    import whisper
    
    print(f"Loading Whisper model '{model_name}'...", file=sys.stderr)
    model = whisper.load_model(model_name)
    
    print("Transcribing...", file=sys.stderr)
    result = model.transcribe(filepath, verbose=False)
    
    segments = []
    for seg in result.get("segments", []):
        segments.append({
            "start": round(seg["start"], 2),
            "end": round(seg["end"], 2),
            "text": seg["text"].strip()
        })
    
    return {
        "text": result["text"].strip(),
        "language": result.get("language", "unknown"),
        "segments": segments
    }


def generate_spectrogram(filepath, output_path="/tmp/spectrogram.png"):
    """Generate a spectrogram image using ffmpeg."""
    cmd = [
        "ffmpeg", "-y", "-i", filepath,
        "-lavfi", "showspectrumpic=s=1024x512:mode=combined:color=intensity",
        output_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return {"error": f"spectrogram generation failed: {result.stderr.strip()[-200:]}"}
    return {"spectrogram_path": output_path}


def main():
    parser = argparse.ArgumentParser(description="Analyze audio files")
    parser.add_argument("filepath", help="Path to audio file")
    parser.add_argument("--transcribe", action="store_true", help="Transcribe with Whisper")
    parser.add_argument("--metadata", action="store_true", help="Extract metadata with ffprobe")
    parser.add_argument("--spectrum", action="store_true", help="Generate spectrogram image")
    parser.add_argument("--full", action="store_true", help="Run all analyses")
    parser.add_argument("--model", default="base", help="Whisper model (tiny/base/small/medium/large)")
    parser.add_argument("--spectrogram-out", default="/tmp/spectrogram.png", help="Spectrogram output path")
    
    args = parser.parse_args()
    
    if not os.path.isfile(args.filepath):
        print(json.dumps({"error": f"File not found: {args.filepath}"}))
        sys.exit(1)
    
    if args.full:
        args.transcribe = True
        args.metadata = True
        args.spectrum = True
    
    # Default to full if nothing specified
    if not (args.transcribe or args.metadata or args.spectrum):
        args.transcribe = True
        args.metadata = True
    
    output = {"file": os.path.basename(args.filepath)}
    
    if args.metadata:
        output["metadata"] = get_metadata(args.filepath)
    
    if args.transcribe:
        output["transcription"] = transcribe(args.filepath, args.model)
    
    if args.spectrum:
        output["spectrogram"] = generate_spectrogram(args.filepath, args.spectrogram_out)
    
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
