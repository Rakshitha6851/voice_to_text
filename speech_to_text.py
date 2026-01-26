from faster_whisper import WhisperModel

# Load model once
model = WhisperModel("base", compute_type="int8")

def audio_to_text(audio_path):
    segments, info = model.transcribe(audio_path)

    text = " ".join(segment.text for segment in segments)

    return text
