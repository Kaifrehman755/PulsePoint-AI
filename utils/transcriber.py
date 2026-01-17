import os
from openai import OpenAI
from moviepy.editor import VideoFileClip
from dotenv import load_dotenv

# Env file load karein taaki key mil jaye
load_dotenv()

def extract_audio(video_path, audio_path="temp_audio.mp3"):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path, logger=None)
    return audio_path

def transcribe_audio(audio_path):
    # CLIENT KO YAHAN ANDAR INITIALIZE KAREIN
    client = OpenAI()
    
    with open(audio_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_file,
            response_format="verbose_json"
        )
    return transcript.text