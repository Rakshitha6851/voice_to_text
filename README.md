🎙️ Lecture Voice-to-Notes Generator using AI
📌 Overview

Lecture Voice-to-Notes Generator is an AI-powered web application that converts lecture audio recordings into structured and easy-to-understand study materials. The system transcribes lecture audio into text, cleans and analyzes the transcript, and generates summarized notes, quiz questions, and flashcards using advanced Natural Language Processing (NLP) and Large Language Models (LLMs).

This application helps students overcome the difficulty of listening and taking notes simultaneously and enables efficient revision using AI-generated study resources.

🚀 Features

🎧 Speech-to-text conversion from lecture audio
🧹 Automatic text cleaning and preprocessing
📝 Structured summary generation
❓ AI-generated quiz questions
🧠 Flashcards for quick revision
📄 Download study materials in TXT, PDF, and DOCX formats
🌐 Interactive web interface using Streamlit

🧠 Domain
Artificial Intelligence | Machine Learning | Natural Language Processing | EdTech

🛠️ Technology Stack

Programming Language: Python
Speech-to-Text: Faster-Whisper
AI / NLP: OpenRouter API (LLM-based text generation)
Frontend: Streamlit
Document Generation: ReportLab (PDF), python-docx (DOCX)

⚙️ System Workflow

Upload lecture audio file (WAV / MP3 / M4A)
Convert audio to text using speech recognition
Clean and preprocess the transcript
Generate structured summary using AI
Generate quiz questions and flashcards
Download study materials

🧪 Algorithms Used

Speech-to-Text Conversion
Text Preprocessing and Normalization
AI-based Structured Summarization
AI-based Question Generation
AI-based Flashcard Generation

🎯 Applications

Online education platforms
College and university lectures
Coaching institutes
Self-learning students
Corporate training sessions

🖥️ How to Run the Project Locally
1️⃣ Clone the Repository
git clone https://github.com/yourusername/lecture-voice-to-notes-generator.git
cd lecture-voice-to-notes-generator

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Set API Key (IMPORTANT)
Set your OpenRouter API key as an environment variable.
Windows (Command Prompt):
setx OPENROUTER_API_KEY "your_openrouter_api_key"
Linux / macOS:
export OPENROUTER_API_KEY="your_openrouter_api_key"

4️⃣ Run the Application
streamlit run app.py

☁️ Deployment (Streamlit Cloud)
Push the project to GitHub
Create a new app in Streamlit Cloud
Add the following secret in App Settings → Secrets:
OPENROUTER_API_KEY = "your_openrouter_api_key"
Deploy and reboot the app

🔐 API Information (IMPORTANT NOTE)

Note:
This project uses the OpenRouter API for AI-based summarization, quiz generation, and flashcard creation.
For security reasons, API keys are not stored in the source code or repository.
The API key must be provided through environment variables or Streamlit Cloud secrets.

📂 Project Structure
Lecture-Voice-to-Notes-Generator/
│
├── app.py
├── speech_to_text.py
├── text_analyzer.py
├── summarizer.py
├── quiz_generator.py
├── openrouter_utils.py
├── requirements.txt
├── README.md
├── background.png

🏁 Conclusion

The Lecture Voice-to-Notes Generator demonstrates the practical application of AI and NLP in education by automating note generation from lecture audio. The system enhances learning efficiency, reduces manual effort, and provides structured study materials in multiple formats.

📚 References

OpenRouter Documentation
Streamlit Documentation
Faster-Whisper Documentation
Python Official Documentation

🙌 Acknowledgement

This project was developed as part of an academic capstone project to explore AI-driven solutions in education.
