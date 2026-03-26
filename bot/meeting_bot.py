import sounddevice as sd
import soundfile as sf
import numpy as np
import os
from datetime import datetime
from utils.transcriber import transcribe_audio
from utils.summarizer import generate_summary

# ==============================
# CONFIG
# ==============================

SYSTEM_DEVICE = 11
SAMPLE_RATE = 48000
CHUNK_DURATION = 10
MAX_SILENT_CHUNKS = 6

OUTPUT_DIR = "recordings"
TRANSCRIPT_DIR = "transcripts"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TRANSCRIPT_DIR, exist_ok=True)


# ==============================
# GRAVAÇÃO
# ==============================

def record_chunk():
    print("🎙️ Gravando áudio...")

    recording = sd.rec(
        int(CHUNK_DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=2,
        device=SYSTEM_DEVICE,
        dtype='float32'
    )

    sd.wait()
    return recording


# ==============================
# DETECÇÃO DE FALA
# ==============================

def is_speech(recording):
    rms = np.sqrt(np.mean(recording**2))
    peak = np.max(np.abs(recording))

    print(f"🔊 RMS: {rms:.5f} | Peak: {peak:.5f}")

    return rms > 0.02 or peak > 0.1


# ==============================
# BOT
# ==============================

def run_bot():
    print("🤖 Bot entrou na reunião...")

    silent_count = 0
    all_chunks = []
    total_chunks = 0

    try:
        while True:
            recording = record_chunk()
            total_chunks += 1

            if not is_speech(recording):
                silent_count += 1
                print(f"🤫 Silêncio ({silent_count})")
            else:
                silent_count = 0
                print("🗣️ Fala detectada")

            all_chunks.append(recording)

            # proteção contra loop infinito
            if total_chunks > 500:
                print("⚠️ Limite de gravação atingido")
                break

            if silent_count >= MAX_SILENT_CHUNKS:
                print("🚪 Encerrando reunião...")
                break

    except KeyboardInterrupt:
        print("🛑 Encerrado manualmente")

    # ==============================
    # VALIDAÇÃO
    # ==============================

    if len(all_chunks) == 0:
        print("❌ Nenhum áudio capturado")
        return None, None

    # ==============================
    # SALVAR ÁUDIO
    # ==============================

    print("💾 Salvando áudio final...")

    full_audio = np.concatenate(all_chunks)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    audio_path = os.path.join(OUTPUT_DIR, f"{timestamp}_meeting.wav")
    sf.write(audio_path, full_audio, SAMPLE_RATE)

    print(f"✅ Áudio salvo: {audio_path}")

    # ==============================
    # TRANSCRIÇÃO
    # ==============================

    print("🧠 Iniciando transcrição...")

    try:
        text = transcribe_audio(audio_path)
    except Exception as e:
        print(f"❌ Erro na transcrição: {e}")
        return audio_path, None

    transcript_path = os.path.join(TRANSCRIPT_DIR, f"{timestamp}.txt")

    with open(transcript_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"📝 Transcrição salva: {transcript_path}")

    # ==============================
    # RESUMO COM IA
    # ==============================

    print("🤖 Gerando resumo com IA...")

    try:
        summary = generate_summary(text)

        summary_path = os.path.join(TRANSCRIPT_DIR, f"{timestamp}_summary.txt")

        with open(summary_path, "w", encoding="utf-8") as f:
            f.write(summary)

        print(f"📌 Resumo salvo: {summary_path}")

    except Exception as e:
        print(f"❌ Erro ao gerar resumo: {e}")

    return audio_path, transcript_path


# ==============================
# EXECUÇÃO
# ==============================

if __name__ == "__main__":
    run_bot()