import os
import re
from dotenv import load_dotenv
from elevenlabs import ElevenLabs, save
from moviepy import AudioFileClip, concatenate_audioclips, ImageClip, concatenate_videoclips
from PIL import Image
import numpy as np

# Load environment variables
load_dotenv()

# Initialize client
api_key = os.getenv('ELEVENLABS_API_KEY')
client = ElevenLabs(api_key=api_key)

# Voice IDs
peter_voice_id = os.getenv('PETER_VOICE_ID')
stewie_voice_id = os.getenv('STEWIE_VOICE_ID')

# Read the script
with open('videoscript.txt', 'r') as f:
    lines = f.readlines()

# List to hold audio clips and video clips
audio_clips = []
video_clips = []

# Regex to parse lines
pattern = r'\[(\w+): \[.*?\] (.*)\]'

for line in lines:
    line = line.strip()
    if not line:
        continue
    match = re.match(pattern, line)
    if match:
        speaker = match.group(1).lower()
        text = match.group(2)
        voice_id = peter_voice_id if speaker == 'peter' else stewie_voice_id
        image_path = 'peter.png' if speaker == 'peter' else 'stewie.png'
        if not os.path.exists(image_path):
            print(f"Image {image_path} not found!")
            continue
        print(f"Generating audio for {speaker}: {text}")
        audio = client.text_to_speech.convert(voice_id=voice_id, text=text)
        # Save to temp file
        temp_file = f"temp_{speaker}_{len(audio_clips)}.mp3"
        save(audio, temp_file)
        # Load as AudioFileClip to get duration
        audio_clip = AudioFileClip(temp_file)
        duration = audio_clip.duration
        audio_clips.append(audio_clip)
        # Create video clip
        img = Image.open(image_path).convert('RGB').resize((1080, 1920))
        img_array = np.array(img)
        image_clip = ImageClip(img_array, duration=duration)
        video_clips.append(image_clip)

# Concatenate audio clips
if audio_clips:
    combined_audio = concatenate_audioclips(audio_clips)
    combined_audio.write_audiofile("combined_audio.mp3", codec="mp3")
    print("Combined audio saved as combined_audio.mp3")

# Concatenate video clips
if video_clips:
    final_video = concatenate_videoclips(video_clips)
    # Set the combined audio
    final_video = final_video.with_audio(AudioFileClip("combined_audio.mp3"))
    # Write video
    final_video.write_videofile("output_video.mp4", fps=30, codec='libx264', audio_codec='aac')
    print("Video saved as output_video.mp4")

# Clean up temp files
for i in range(len(audio_clips)):
    temp_file = f"temp_peter_{i}.mp3"
    if os.path.exists(temp_file):
        os.remove(temp_file)
    temp_file = f"temp_stewie_{i}.mp3"
    if os.path.exists(temp_file):
        os.remove(temp_file)