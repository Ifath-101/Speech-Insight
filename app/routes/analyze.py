from fastapi import APIRouter, UploadFile, File, HTTPException
from app.utils.file_utils import save_upload_file, save_output
from app.services.gemini_service import analyze_audio

router = APIRouter()

@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    try:
        audio_path = save_upload_file(file)
        result = analyze_audio(audio_path)
        output_path = save_output(result)

        return {
            "status": "success",
            "output": result,
            "output_file": output_path
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
