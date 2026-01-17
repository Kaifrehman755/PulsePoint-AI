import streamlit as st
import os
from dotenv import load_dotenv

# Import our logic modules
from utils.downloader import download_video
from utils.transcriber import extract_audio, transcribe_audio
from utils.analyzer import get_viral_clips
from utils.video_processor import process_video

# Load API keys
load_dotenv()

# --- UI Setup ---
st.set_page_config(page_title="PulsePoint AI", layout="wide")
st.title("⚡ PulsePoint AI")
st.markdown("### Turn Long Videos into Viral Shorts Instantly")

# --- Sidebar Inputs ---
with st.sidebar:
    youtube_url = st.text_input("Paste YouTube URL")
    process_btn = st.button("Generate Shorts")

# --- Main Logic ---
if process_btn and youtube_url:
    status = st.status("Processing... please wait", expanded=True)
    
    try:
        # 1. Download
        status.write("📥 Downloading video...")
        video_path = download_video(youtube_url)
        st.video(video_path) # Show original
        
        # 2. Transcribe
        status.write("👂 Listening to audio (Transcribing)...")
        audio_path = extract_audio(video_path)
        transcript = transcribe_audio(audio_path)
        
        # 3. Analyze
        status.write("🧠 AI is searching for viral moments...")
        clip_data = get_viral_clips(transcript)
        st.json(clip_data) # Show the AI's logic (Judges love this transparency)
        
        # 4. Edit
        status.write("🎬 Cropping & Captioning...")
        output_filename = "viral_short.mp4"
        final_video = process_video(
            video_path, 
            output_filename, 
            clip_data['start_time'], 
            clip_data['end_time'],
            clip_data['title']
        )
        
        status.update(label="✅ Done!", state="complete", expanded=False)
        
        # --- Display Result ---
        st.divider()
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("🔥 Your Viral Short")
            st.video(final_video)
        with col2:
            st.success(f"**Hook Title:** {clip_data['title']}")
            st.info(f"**Reason:** {clip_data['reason']}")
            
            # Download Button
            with open(final_video, "rb") as file:
                st.download_button(
                    label="Download Short",
                    data=file,
                    file_name="viral_short.mp4",
                    mime="video/mp4"
                )

    except Exception as e:
        st.error(f"An error occurred: {e}")