import streamlit as st
import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4

TRANSCRIPT_DIR = "transcripts"

st.set_page_config(page_title="Meeting AI", layout="wide")

st.title("🤖 Inteligência de Reuniões")

# ==============================
# FUNÇÃO GERAR PDF (PROFISSIONAL)
# ==============================

def generate_pdf(text, filename="resumo.pdf"):
    file_path = os.path.join(TRANSCRIPT_DIR, filename)

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()

    # 🎨 estilos customizados
    title_style = ParagraphStyle(
        name="TitleStyle",
        fontSize=16,
        leading=20,
        spaceAfter=10,
        spaceBefore=10
    )

    normal_style = ParagraphStyle(
        name="NormalStyle",
        fontSize=11,
        leading=15,
        spaceAfter=6
    )

    content = []

    for line in text.split("\n"):
        line = line.strip()

        if not line:
            content.append(Spacer(1, 10))
            continue

        # 🔥 detectar títulos
        if line.isupper() or line.startswith("**"):
            clean_line = line.replace("*", "")
            content.append(Paragraph(f"<b>{clean_line}</b>", title_style))
        else:
            content.append(Paragraph(line, normal_style))

    doc.build(content)

    return file_path


# ==============================
# LISTAR ARQUIVOS
# ==============================

files = os.listdir(TRANSCRIPT_DIR)
files = [f.replace(".txt", "") for f in files if not f.endswith("_summary.txt")]

files.sort(reverse=True)

selected = st.selectbox("Selecione uma reunião", files)

if selected:
    transcript_path = os.path.join(TRANSCRIPT_DIR, selected + ".txt")
    summary_path = os.path.join(TRANSCRIPT_DIR, selected + "_summary.txt")

    col1, col2 = st.columns(2)

    # ==============================
    # TRANSCRIÇÃO
    # ==============================
    with col1:
        st.subheader("📝 Transcrição")

        if os.path.exists(transcript_path):
            with open(transcript_path, "r", encoding="utf-8") as f:
                st.write(f.read())
        else:
            st.warning("Transcrição não encontrada")

    # ==============================
    # RESUMO + DOWNLOAD PDF
    # ==============================
    with col2:
        st.subheader("🤖 Resumo")

        if os.path.exists(summary_path):
            with open(summary_path, "r", encoding="utf-8") as f:
                summary_text = f.read()

                st.write(summary_text)

                # 🔥 gerar PDF formatado
                pdf_path = generate_pdf(summary_text, f"{selected}_summary.pdf")

                # 🔥 botão download
                with open(pdf_path, "rb") as pdf_file:
                    st.download_button(
                        label="📄 Baixar resumo em PDF",
                        data=pdf_file,
                        file_name=f"{selected}_summary.pdf",
                        mime="application/pdf"
                    )
        else:
            st.warning("Resumo ainda não gerado")