import json
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.utils.file_utils import save_upload_file, save_output
from app.services.gemini_service import analyze_audio
from app.utils.video_utils import extract_audio_from_video
from app.utils.audio_utils import remove_silence

router = APIRouter()
VIDEO_EXTENSIONS = {"mp4", "mov", "avi", "mkv", "webm"}

@router.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    context: str = Form(...),
    roles: str = Form(...),
    evaluate_role: str = Form(...),
    rubric: str = Form(...)
):
    try:
        rubric_data = json.loads(rubric)
        if sum(r["weight"] for r in rubric_data) != 100:
            raise HTTPException(400, "Rubric weights must sum to 100")

        uploaded = save_upload_file(file)
        ext = file.filename.split(".")[-1].lower()
        audio = extract_audio_from_video(uploaded) if ext in VIDEO_EXTENSIONS else uploaded
        processed = remove_silence(audio)

        config = {
            "context": context,
            "roles": [r.strip() for r in roles.split(",")],
            "evaluate_role": evaluate_role,
            "rubric": rubric_data
        }

        result = analyze_audio(processed, config)
        output_path = save_output(result)

        return {"status": "success", "output": result, "output_file": output_path}

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

