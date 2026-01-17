import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_viral_clips(transcript_text):
    # CLIENT KO YAHAN ANDAR INITIALIZE KAREIN
    client = OpenAI()
    
    prompt = f"""
    You are a viral content editor. Analyze the following transcript.
    Identify the single most engaging, viral-worthy segment (between 30 and 60 seconds).
    Return ONLY valid JSON in this format:
    {{
        "start_time": 100, 
        "end_time": 145, 
        "title": "Why AI is the Future",
        "reason": "High emotional impact and clear insight."
    }}
    
    Transcript:
    {transcript_text[:15000]} 
    """
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You are a helpful assistant."},
                  {"role": "user", "content": prompt}],
        response_format={ "type": "json_object" }
    )
    
    return json.loads(response.choices[0].message.content)