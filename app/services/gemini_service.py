import json
import google.generativeai as genai
from app.core.config import GEMINI_API_KEY, MODEL_NAME

genai.configure(api_key=GEMINI_API_KEY)

PROMPT = """
You are an AI speech analysis system.

Analyze the given meeting audio and perform the following tasks:

1. Identify distinct speakers and label them consistently as:
   Speaker 1, Speaker 2, Speaker 3, etc.

2. Produce a diarized transcript in chronological order.

3. For each speaker segment:
   - Include start time and end time
   - Include the spoken text
   - Assign exactly ONE emotion from:
     HAPPY, SAD, ANGRY, NEUTRAL

4. Output the result STRICTLY in valid JSON format using this structure:

{
  "segments": [
    {
      "speaker": "Speaker 1",
      "start_time": "HH:MM:SS",
      "end_time": "HH:MM:SS",
      "text": "spoken text here",
      "emotion": "NEUTRAL"
    }
  ]
}

Rules:
- Do NOT include explanations
- Do NOT include markdown
- Output JSON only
"""

def analyze_audio(audio_path: str) -> dict:
    audio_file = genai.upload_file(
        path=audio_path,
        mime_type="audio/wav"
    )

    model = genai.GenerativeModel(model_name=MODEL_NAME)

    response = model.generate_content([PROMPT, audio_file])

    try:
        return json.loads(response.text)
    except json.JSONDecodeError:
        raise ValueError("Gemini returned invalid JSON")
