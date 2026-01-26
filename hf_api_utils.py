import whisper
import os

def audio_to_text(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(os.path.abspath(audio_path))
    return result["text"]
