from faster_whisper import WhisperModel
import os
import subprocess

# 🔥 ABSOLUTE PATH TO FFMPEG (DO NOT CHANGE UNLESS YOUR PATH IS DIFFERENT)
FFMPEG_EXE = r"C:\ffmpeg\bin\ffmpeg.exe"

# 🔥 Force Whisper to see ffmpeg
os.environ["FFMPEG_BINARY"] = FFMPEG_EXE
os.environ["PATH"] = r"C:\ffmpeg\bin;" + os.environ.get("PATH", "")

def audio_to_text(audio_path):
    audio_path = os.path.abspath(audio_path)

    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    model = WhisperModel("base", compute_type="int8")
    segments, info = model.transcribe(audio_path)
    text = " ".join(segment.text for segment in segments)
    return text["text"]
