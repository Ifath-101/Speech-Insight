🎙️ Meeting Performance Analyzer

A FastAPI-based AI application that analyzes meeting audio files to produce a speaker-diarized transcript with emotion detection, powered by Google Gemini.

This project is built with an industry-standard modular backend architecture and a clean, professional frontend that allows users to upload audio files and view structured analysis results directly in the browser.

✨ Features

    🎧 Upload meeting audio files via web interface
    🧠 Speaker diarization (Speaker 1, Speaker 2, etc.)
    😊 Emotion detection per speaker segment
    (HAPPY, SAD, ANGRY, NEUTRAL)
    📄 Structured JSON output
    🧩 Modular FastAPI backend (production-ready)
    🎨 Clean, professional frontend UI
    🔐 Secure configuration using environment variables
    🚀 Easily extendable for future features


🏗️ Project Architecture
meeting-analyzer/
│
├── app/
│   ├── main.py                  # FastAPI entry point
│   │
│   ├── core/
│   │   └── config.py             # App configuration & constants
│   │
│   ├── services/
│   │   └── gemini_service.py     # Gemini AI integration
│   │
│   ├── routes/
│   │   └── analyze.py            # API routes
│   │
│   ├── schemas/
│   │   └── response.py           # Pydantic response models
│   │
│   ├── utils/
│   │   └── file_utils.py         # File handling utilities
│   │
│   ├── templates/
│   │   └── index.html            # Frontend HTML
│   │
│   └── static/
│       └── styles.css            # Frontend CSS
│
├── uploads/                      # Uploaded audio files (ignored by git)
├── outputs/                      # Generated JSON outputs (ignored by git)
├── .env                          # Environment variables (ignored)
├── .gitignore
├── requirements.txt
└── README.md

🧠 How It Works

User uploads an audio file from the frontend

FastAPI saves the file securely

Audio is uploaded to Google Gemini

Gemini:

Identifies speakers

Transcribes speech

Assigns emotions

Output is:

Parsed as JSON

Saved to outputs/

Displayed in the frontend in a clean format

🔐 Environment Configuration
Create .env file (root directory)
GEMINI_API_KEY=YOUR_GOOGLE_GEMINI_API_KEY


⚠️ Never commit .env to GitHub
It is already included in .gitignore

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/meeting-analyzer.git
cd meeting-analyzer

2️⃣ Create a virtual environment
python -m venv venv


Activate it

Windows
venv\Scripts\activate


macOS / Linux
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Running the Application
uvicorn app.main:app --reload


Open your browser at:

http://127.0.0.1:8000

🖥️ Frontend Usage

Select an audio file (.wav, .mp3, etc.)

Click Analyze Audio

Wait for processing to complete

View speaker-wise transcript and emotions

📄 Output Display Format
Speaker 1:
Now what am I supposed to do? I was counting on you to finish this up.
Emotion: ANGRY

📦 API Reference
POST /analyze

Uploads an audio file and returns analysis results.

Request

multipart/form-data

Field: file

Response
{
  "status": "success",
  "output": {
    "segments": [
      {
        "speaker": "Speaker 1",
        "start_time": "00:00:00",
        "end_time": "00:00:03",
        "text": "Sample text",
        "emotion": "ANGRY"
      }
    ]
  },
  "output_file": "outputs/output_xxx.json"
}

🔒 Security & Best Practices

API keys stored in .env

User uploads not committed to repository

Modular architecture for maintainability

Clean separation of concerns:

Routes

Services

Utilities

Schemas

🚀 Future Enhancements (Planned)

⏳ Background processing (Celery / Redis)

📊 Analytics dashboard

🗂️ File history & downloads

👤 User authentication

📈 Emotion trend visualization

⚛️ React / Next.js frontend

🐳 Docker deployment

🧪 Development Notes

Backend logic is unchanged from original script

Refactoring only improves:

Scalability

Readability

Maintainability

Safe to extend without breaking existing features

📜 License

This project is intended for educational and research purposes.
Ensure compliance with Google Gemini API usage policies.