import os
import base64
from io import BytesIO
import streamlit as st

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Lecture Voice-to-Notes Generator",
    layout="wide"
)

# ================= GLOBAL STYLING =================
st.markdown(
    """
    <style>
    /* ================= FORCE ALL TEXT BLACK ================= */
    .stApp * {
        color: #0f172a !important;
        font-weight: 600;
    }

    /* ================= EXCLUDE QUIZ FROM BLACK ================= */
    .quiz-box .question {
        color: #0f172a !important;
        font-weight: 700;
    }

    .quiz-box .answer {
        color: #1e3a8a !important;
    }

    /* ================= FILE UPLOADER (TRANSPARENT) ================= */
    div[data-testid="stFileUploader"] {
    background: rgba(0, 0, 0, 0.35);  /* transparent dark overlay */
    border: 2px dashed #ffffff;
    border-radius: 14px;
    padding: 22px;
    backdrop-filter: blur(6px);
    }

    div[data-testid="stFileUploader"] label,
    div[data-testid="stFileUploader"] span {
    color: #ffffff !important;
    font-size: 18px;
    font-weight: 600;
    }

    /* ================= BUTTONS ================= */
    button {
        background: linear-gradient(135deg, #1e3a8a, #2563eb);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 10px 20px;
        font-size: 15px;
        font-weight: 600;
        transition: all 0.3s ease-in-out;
    }

    button: hover {
        background: linear-gradient(135deg, #2563eb, #1e40af);
        transform: scale(1.03);
    }

    div[data-testid="stDownloadButton"] button {
        background: linear-gradient(135deg, #065f46, #16a34a);
        color: white !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ================= BACKGROUND IMAGE =================
def add_bg_from_local(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg_from_local(r"C:\Users\lucky\Downloads\Copilot_20260122_195707.png")

# ================= QUIZ STYLING =================
st.markdown(
    """
    <style>
    .quiz-box {
        background: transparent;
        padding: 10px 0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ================= HELPERS =================
def style_quiz_output(raw_text):
    html = '<div class="quiz-box">'
    for line in raw_text.split("\n"):
        line = line.strip()
        if line.startswith("Q"):
            html += f'<div class="question">{line}</div>'
        elif line.startswith("A"):
            html += f'<div class="answer">{line}</div>'
    html += "</div>"
    return html


def download_text(filename, text):
    st.download_button(
        label=f"⬇️ Download {filename}",
        data=text,
        file_name=filename,
        mime="text/plain"
    )

# ================= PDF =================
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(summary, quiz, flashcards):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("<b>Lecture Summary</b>", styles["Title"]))
    story.append(Paragraph(summary.replace("\n", "<br/>"), styles["Normal"]))
    story.append(Paragraph("<br/><b>Quiz Questions</b>", styles["Title"]))
    story.append(Paragraph(quiz.replace("\n", "<br/>"), styles["Normal"]))
    story.append(Paragraph("<br/><b>Flashcards</b>", styles["Title"]))
    story.append(Paragraph(flashcards.replace("\n", "<br/>"), styles["Normal"]))

    doc.build(story)
    buffer.seek(0)
    return buffer

# ================= DOCX =================
from docx import Document

def generate_docx(summary, quiz, flashcards):
    doc = Document()
    doc.add_heading("Lecture Summary", level=1)
    doc.add_paragraph(summary)
    doc.add_heading("Quiz Questions", level=1)
    doc.add_paragraph(quiz)
    doc.add_heading("Flashcards", level=1)
    doc.add_paragraph(flashcards)

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer


def generate_combined_text(summary, quiz, flashcards):
    return f"""
LECTURE SUMMARY
----------------
{summary}

QUIZ QUESTIONS
--------------
{quiz}

FLASHCARDS
----------
{flashcards}
"""

# ================= PROJECT IMPORTS =================
from speech_to_text import audio_to_text
from text_analyzer import analyze_and_clean_text
from summarizer import structured_summarize
from quiz_generator import generate_quiz, generate_flashcards

# ================= UI =================
st.title("🎙️ AI Lecture Voice-to-Notes Generator")

uploaded_file = st.file_uploader(
    "Upload Lecture Audio (.wav / .mp3 / .m4a)",
    type=["wav", "mp3", "m4a"]
)

if uploaded_file:
    audio_path = os.path.abspath(
        "uploaded_audio." + uploaded_file.name.split(".")[-1]
    )

    with open(audio_path, "wb") as f:
        f.write(uploaded_file.read())

    if st.button("🚀 Generate Notes"):
        raw_text = audio_to_text(audio_path)
        clean_sentences = analyze_and_clean_text(raw_text)

        st.subheader("📄 Cleaned Lecture Text")
        st.write(" ".join(clean_sentences))

        summary = structured_summarize(clean_sentences)
        st.subheader("📝 Structured Summary")
        st.write(summary)
        download_text("summary.txt", summary)

        quiz_output = generate_quiz(summary)
        st.subheader("❓ Quiz Questions (AI Generated)")
        st.markdown(style_quiz_output(quiz_output), unsafe_allow_html=True)
        download_text("quiz_questions.txt", quiz_output)

        flashcard_output = generate_flashcards(summary)
        st.subheader("🧠 Flashcards (AI Generated)")
        st.write(flashcard_output)
        download_text("flashcards.txt", flashcard_output)

        st.subheader("⬇️ Download Study Materials")

        combined_text = generate_combined_text(
            summary, quiz_output, flashcard_output
        )

        st.download_button("📊 Download Combined Notes (TXT)", combined_text)
        st.download_button("📄 Download Report (PDF)", generate_pdf(summary, quiz_output, flashcard_output))
        st.download_button("📑 Download Report (DOCX)", generate_docx(summary, quiz_output, flashcard_output))

