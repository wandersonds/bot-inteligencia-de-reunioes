import whisper
import os

# 🔥 força o caminho correto do ffmpeg
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\bin"

print("🔄 Carregando modelo Whisper...")
model = whisper.load_model("base")

def transcribe_audio(file_path):
    print(f"🧠 Transcrevendo: {file_path}")

    result = model.transcribe(file_path, language="pt")

    return result["text"]