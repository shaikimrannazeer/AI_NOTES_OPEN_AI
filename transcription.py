import os
import shutil
from pathlib import Path
from functools import lru_cache

import imageio_ffmpeg
import whisper # pip install openai-whisper 
# whisper is a general-purpose speech recognition

from moviepy import VideoFileClip # pip install moviepy
# moviepy is a Python module for video editing, which can be used to extract audio from video files.

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
if not shutil.which("ffmpeg"):
    ffmpeg_dir = Path(__file__).resolve().parent / ".ffmpeg"
    ffmpeg_dir.mkdir(exist_ok=True)
    ffmpeg_exe = ffmpeg_dir / "ffmpeg.exe"
    if not ffmpeg_exe.exists():
        shutil.copy2(ffmpeg_path, ffmpeg_exe)
    os.environ["PATH"] = str(ffmpeg_dir) + os.pathsep + os.environ.get("PATH", "")

@lru_cache(maxsize=1)
def get_model():
    return whisper.load_model("base") # You can choose different sizes like "tiny", "small", "medium", "large".

def extract_audio(video_path):
    audio_path = str(Path(video_path).with_suffix(".wav"))
    video = VideoFileClip(video_path)
    if video.audio is None:
        video.close()
        raise ValueError("The uploaded video does not contain an audio track.")
    video.audio.write_audiofile(audio_path, logger=None)
    video.close()
    return audio_path

def transcribe(file_path):
    if file_path.lower().endswith((".mp4", ".avi", ".mkv", ".mov")):
        file_path = extract_audio(file_path)

    model = get_model()
    result = model.transcribe(file_path)
    return result["text"]
    
