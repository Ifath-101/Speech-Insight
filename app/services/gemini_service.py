import json
import google.generativeai as genai
from app.core.config import GEMINI_API_KEY, MODEL_NAME
import logging
import time

genai.configure(api_key=GEMINI_API_KEY)

PROMPT = """
You are an AI speech analysis system.

Analyze the given meeting audio and perform the following tasks:

1. Identify distinct speakers and label them consistently according to their role in the context of an IT company.
   - Specifically identify the Lead and the Junior Developer.
   - Other roles may include HR, QA, Manager, etc.

2. Produce a diarized transcript in chronological order.

3. For each speaker segment:
   - Include start time and end time
   - Include the spoken text
   - Assign exactly ONE emotion from:
     HAPPY, SAD, ANGRY, NEUTRAL

4. Identify the overall meeting context.
   Specifically evaluate the Lead's speech and assign a score between 0.0 and 1.0 based on:
   - Making the junior developer comfortable (0.0-0.2)
   - Praising good work (0.2-0.4)
   - Constructive suggestions (0.4-0.7)
   - Listening to junior developer ideas (0.7-0.9)
   - Maintain professionalism and avoid unnecessary small talk

5. Generate a concise report on the Lead's speech based on the above criteria.

6. Output the result STRICTLY in valid JSON format using this structure:

{
  "meeting_context": "string",
  "lead_evaluation": {
    "lead_name": "string",
    "score": 0.0,
    "report": "string"
  },
  "segments": [
    {
      "speaker": "Lead / Junior Developer / QA / HR",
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

logger = logging.getLogger(__name__)

def analyze_audio(audio_path: str) -> dict:
    """
    Upload audio to Gemini and get analysis result.
    Logs upload and generation durations for debugging delays.
    """
    try:
        logger.info("Uploading audio to Gemini: %s", audio_path)
        start_upload = time.time()
        audio_file = genai.upload_file(
            path=audio_path,
            mime_type="audio/wav"
        )
        logger.info("Audio uploaded in %.2f seconds", time.time() - start_upload)

        logger.info("Starting Gemini content generation...")
        start_gen = time.time()
        model = genai.GenerativeModel(model_name=MODEL_NAME)
        response = model.generate_content([PROMPT, audio_file])
        logger.info("Gemini generation completed in %.2f seconds", time.time() - start_gen)

        # Parse response
        start_parse = time.time()
        result = json.loads(response.text)
        logger.info("JSON parsing completed in %.2f seconds", time.time() - start_parse)

        return result

    except json.JSONDecodeError:
        logger.exception("Gemini returned invalid JSON")
        raise ValueError("Gemini returned invalid JSON")
    except Exception as e:
        logger.exception("Error during analyze_audio")
        raise e