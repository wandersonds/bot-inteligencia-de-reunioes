import sounddevice as sd
import soundfile as sf

def record_audio(duration=10):
    device = 11
    fs = 48000  # 👈 já sabemos o correto

    print(f"🎙️ Gravando com {fs} Hz (WASAPI)...")

    sd.default.device = device

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=2,
        dtype='float32'
    )

    sd.wait()

    file_name = "audio_sistema.wav"
    sf.write(file_name, recording, fs)

    print(f"✅ Áudio salvo: {file_name}")

record_audio()