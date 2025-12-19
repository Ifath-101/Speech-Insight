from email.mime import audio
import os
import uuid
import logging
from pydub import AudioSegment, silence
from app.core.config import UPLOAD_DIR
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def is_audio_silent(audio: AudioSegment) -> bool:
    return audio.dBFS < -45

def remove_silence(audio_path: str) -> str:
    """
    Efficiently removes silence from an audio file and returns path to cleaned audio.
    Converts to mono + 16kHz for faster processing.
    """
    start_total = time.time()
    logger.info("Loading audio file: %s", audio_path)

    # Load audio and convert to mono, 16kHz
    audio = AudioSegment.from_file(audio_path)
    audio = audio.set_channels(1).set_frame_rate(16000)

    if is_audio_silent(audio):
        raise ValueError("Uploaded media contains no audible speech")

    logger.info("Audio loaded and converted to mono 16kHz in %.2f seconds", time.time() - start_total)

    start_silence = time.time()
    # Detect non-silent chunks
    chunks = silence.split_on_silence(
        audio,
        min_silence_len=700,       # ms
        silence_thresh=audio.dBFS - 16,
        keep_silence=300           # keep short pause
    )
    logger.info("Detected %d non-silent chunks in %.2f seconds", len(chunks), time.time() - start_silence)

    if not chunks:
        logger.info("No chunks detected. Returning original audio.")
        return audio_path

    # Combine chunks efficiently
    cleaned_audio = AudioSegment.empty()
    for chunk in chunks:
        cleaned_audio += chunk

    cleaned_filename = f"{uuid.uuid4()}_cleaned.wav"
    cleaned_path = os.path.join(UPLOAD_DIR, cleaned_filename)

    start_export = time.time()
    cleaned_audio.export(cleaned_path, format="wav")
    logger.info("Cleaned audio exported in %.2f seconds", time.time() - start_export)
    logger.info("Total silence removal completed in %.2f seconds", time.time() - start_total)

    return cleaned_path
