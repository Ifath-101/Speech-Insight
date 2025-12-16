import logging
import time
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.utils.file_utils import save_upload_file, save_output
from app.services.gemini_service import analyze_audio
from app.utils.video_utils import extract_audio_from_video
from app.utils.audio_utils import remove_silence

# --------------------------------------------------
# Logger configuration (local to this module)
# --------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)

router = APIRouter()

VIDEO_EXTENSIONS = {"mp4", "mov", "avi", "mkv", "webm"}

@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    try:
        start_total = time.time()
        logger.info("Received file: %s", file.filename)

        # --------------------------------------------------
        # Save uploaded file
        # --------------------------------------------------
        start = time.time()
        uploaded_path = save_upload_file(file)
        logger.info("File saved in %.2f seconds", time.time() - start)

        extension = file.filename.split(".")[-1].lower()

        # --------------------------------------------------
        # Video → Audio extraction
        # --------------------------------------------------
        if extension in VIDEO_EXTENSIONS:
            logger.info("Video detected. Extracting audio...")
            start = time.time()
            audio_path = extract_audio_from_video(uploaded_path)
            logger.info("Audio extracted in %.2f seconds", time.time() - start)
        else:
            audio_path = uploaded_path
            logger.info("Audio file detected. Skipping extraction.")

        # --------------------------------------------------
        # Silence removal
        # --------------------------------------------------
        logger.info("Removing silence from audio...")
        start = time.time()
        processed_audio_path = remove_silence(audio_path)
        logger.info("Silence removal completed in %.2f seconds", time.time() - start)

        # --------------------------------------------------
        # Gemini analysis
        # --------------------------------------------------
        logger.info("Starting Gemini analysis...")
        start = time.time()
        result = analyze_audio(processed_audio_path)
        logger.info("Gemini analysis completed in %.2f seconds", time.time() - start)

        # --------------------------------------------------
        # Save output
        # --------------------------------------------------
        start = time.time()
        output_path = save_output(result)
        logger.info("Output saved in %.2f seconds", time.time() - start)

        logger.info("Total request completed in %.2f seconds", time.time() - start_total)

        return {
            "status": "success",
            "output": result,
            "output_file": output_path
        }

    except Exception as e:
        logger.exception("Error during analysis pipeline")
        raise HTTPException(status_code=500, detail=str(e))

