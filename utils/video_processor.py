from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip
import math

def process_video(input_path, output_path, start_time, end_time, title):
    # 1. Load the specific subclip
    clip = VideoFileClip(input_path).subclip(start_time, end_time)
    
    # 2. Smart Crop (Simulated) - Center Crop for Vertical (9:16)
    w, h = clip.size
    target_ratio = 9/16
    new_w = h * target_ratio
    
    # Crop the center (Works for 90% of interview videos)
    x1 = (w / 2) - (new_w / 2)
    x2 = (w / 2) + (new_w / 2)
    
    cropped_clip = clip.crop(x1=x1, y1=0, x2=x2, y2=h)
    
    # 3. Resize to high quality mobile standard
    final_clip = cropped_clip.resize(height=1920)
    
    # 4. Add "Hook" Title (The Overlay)
    # WARNING: Requires ImageMagick installed
    txt_clip = (TextClip(title, fontsize=70, color='white', font='Arial-Bold', stroke_color='black', stroke_width=2)
                .set_position(('center', 'top'))
                .set_duration(final_clip.duration)
                .margin(top=100, opacity=0))
                
    # 5. Composite and Write
    video = CompositeVideoClip([final_clip, txt_clip])
    video.write_videofile(output_path, codec='libx264', audio_codec='aac')
    
    return output_path