import json
import google.generativeai as genai
from app.core.config import GEMINI_API_KEY, MODEL_NAME

genai.configure(api_key=GEMINI_API_KEY)

def build_prompt(cfg: dict) -> str:
    return f"""
You are an expert communication evaluator.

Context:
{cfg['context']}

People involved:
{", ".join(cfg['roles'])}

Evaluate ONLY:
{cfg['evaluate_role']}

Evaluation Criteria:
{json.dumps(cfg['rubric'], indent=2)}

Instructions:
- Judge fairly based on the criteria
- Ignore other speakers
- Be detailed and constructive
- In the comments also include reason for the score given for each category 
- Give a score for each category out of the assigned weight (ex if weight is 20, score should be out of 20)
- Compute the overall score as total of category scores out of 100
- If People invloved are given by name (without roles), add a another category at first called "Special Note" under category_scores and mention people names cannot be gauranteed under comments, keep weight and score as 0

Return STRICT JSON:

{{
  "context": "string",
  "evaluated_role": "string",
  "overall_score": number,
  "category_scores": [
    {{
      "category": "string",
      "weight": number,
      "score": number,
      "comments": "string"
    }}
  ],
  "strengths": "string",
  "weaknesses": "string",
  "improvements": "string",
  "final_remarks": "string"
}}

Rules:
- JSON only
- No markdown
"""

def analyze_audio(audio_path: str, config: dict) -> dict:
    audio = genai.upload_file(audio_path, mime_type="audio/wav")
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content([build_prompt(config), audio])
    return json.loads(response.text)
