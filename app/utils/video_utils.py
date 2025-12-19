import os
import uuid
from moviepy import VideoFileClip
from app.core.config import UPLOAD_DIR

def extract_audio_from_video(video_path: str) -> str:
    """
    Extracts audio from a video file and saves it as WAV.
    Returns path to extracted audio file.
    """
    audio_filename = f"{uuid.uuid4()}.wav"
    audio_path = os.path.join(UPLOAD_DIR, audio_filename)

    video = VideoFileClip(video_path)
    if video.audio is None:
        raise ValueError("Uploaded video contains no audio track")
    video.audio.write_audiofile(audio_path, codec="pcm_s16le")
    video.close()

    return audio_path
