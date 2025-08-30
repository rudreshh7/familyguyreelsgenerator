#!/usr/bin/env python3
"""
Family Guy Reel Generator

This script generates Family Guy-style dialogue videos with Peter and Stewie characters,
complete with AI voice synthesis, dynamic backgrounds, and automatic subtitles.

Features:
- AI voice synthesis using ElevenLabs
- Automatic image search and download
- Dynamic video creation with character images
- Automatic subtitle generation using Whisper AI
- Customizable script format

Author: Family Guy Reel Generator Team
License: MIT
Repository: https://github.com/rudreshjha18/familyguyreelgenerator

Usage:
    python generate_audio.py

Requirements:
    - ElevenLabs API key and voice IDs in .env file
    - videoscript.txt with dialogue
    - Optional: peter.png, stewie.png, background.mp4
"""

import os
import re
from dotenv import load_dotenv
from elevenlabs import ElevenLabs, save
from moviepy import AudioFileClip, concatenate_audioclips, ImageClip, concatenate_videoclips, VideoFileClip, CompositeVideoClip, TextClip
from PIL import Image
import numpy as np
import requests
from bs4 import BeautifulSoup
import urllib.parse
import shutil
import glob
import json
from faster_whisper import WhisperModel

# Load environment variables
load_dotenv()

# Initialize client
api_key = os.getenv('ELEVENLABS_API_KEY')
peter_voice = os.getenv('PETER_VOICE_ID')
stewie_voice = os.getenv('STEWIE_VOICE_ID')
client = ElevenLabs(api_key=api_key)

# Initialize Whisper model for automatic transcription
print("Loading Whisper model for automatic subtitles...")
whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
print("Whisper model loaded successfully!")

# Load or create background video
if os.path.exists("background.mp4"):
    background = VideoFileClip("background.mp4")
    print("Using existing background.mp4")
else:
    print("background.mp4 not found, creating a simple colored background")
    # Create a simple colored background
    from moviepy import ColorClip
    background = ColorClip(size=(1080, 1920), color=(0, 50, 100), duration=60)  # Dark blue background
    print("Created 60-second dark blue background")

# Function to search and download image with improved Bing search
def download_image(query, filename):
    """Download image using improved Bing search with GeeksforGeeks priority"""
    try:
        # Clean the query for better search results
        clean_query = query.replace('Image', '').strip()
        if not clean_query:
            clean_query = query
        
        print(f"Searching for: '{clean_query}'")
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
        
        # Try GeeksforGeeks first for tech terms
        search_queries = [
            f"{clean_query} site:geeksforgeeks.org",
            f"{clean_query} geeksforgeeks tutorial",
            f"{clean_query} technology diagram",
            f"{clean_query} network illustration",
            f"{clean_query} system architecture",
            clean_query
        ]
        
        for search_query in search_queries:
            try:
                print(f"Trying search: {search_query}")
                
                # Use Bing Images API endpoint
                encoded_query = urllib.parse.quote_plus(search_query)
                url = f"https://www.bing.com/images/search?q={encoded_query}&form=HDRSC2&first=1&tsc=ImageBasicHover"
                
                response = requests.get(url, headers=headers, timeout=15)
                
                if response.status_code == 200:
                    # Look for image URLs in the page
                    patterns = [
                        r'"murl":"([^"]*\.(?:jpg|jpeg|png|webp)[^"]*)"',
                        r'"src":"([^"]*\.(?:jpg|jpeg|png|webp)[^"]*)"',
                        r'imgurl=([^&]*\.(?:jpg|jpeg|png|webp)[^&]*)',
                        r'https?://[^\s"<>]*\.(?:jpg|jpeg|png|webp)(?:\?[^\s"<>]*)?'
                    ]
                    
                    image_urls = set()
                    for pattern in patterns:
                        matches = re.findall(pattern, response.text, re.IGNORECASE)
                        for match in matches:
                            url_clean = match.replace('\\u0026', '&').replace('\\/', '/').replace('\\u003d', '=')
                            if url_clean.startswith('http') and 'bing.com' not in url_clean and len(url_clean) > 20:
                                image_urls.add(url_clean)
                    
                    # Convert to list and limit
                    image_urls = list(image_urls)[:8]
                    print(f"Found {len(image_urls)} potential images for '{search_query}'")
                    
                    # Try downloading images
                    for idx, img_url in enumerate(image_urls):
                        try:
                            print(f"Downloading attempt {idx + 1}: {img_url[:80]}...")
                            
                            # Download with timeout
                            img_response = requests.get(img_url, headers=headers, timeout=10, stream=True)
                            
                            if img_response.status_code == 200:
                                # Check content length
                                content_length = img_response.headers.get('content-length')
                                if content_length and int(content_length) < 5000:
                                    continue
                                
                                # Save image
                                with open(filename, 'wb') as f:
                                    for chunk in img_response.iter_content(chunk_size=8192):
                                        f.write(chunk)
                                
                                # Validate image
                                try:
                                    with Image.open(filename) as test_img:
                                        w, h = test_img.size
                                        if w > 200 and h > 200 and w * h > 50000:  # Reasonable size check
                                            print(f"✓ Successfully downloaded: {search_query} ({w}x{h})")
                                            return True
                                        else:
                                            print(f"Image too small: {w}x{h}")
                                except Exception as e:
                                    print(f"Invalid image file: {e}")
                                    continue
                                    
                        except Exception as e:
                            print(f"Download failed: {e}")
                            continue
                
            except Exception as e:
                print(f"Search failed for '{search_query}': {e}")
                continue
        
        print(f"No suitable images found for: {query}")
        return False
        
    except Exception as e:
        print(f"Download error: {e}")
        return False

# Function to create subtitle chunks for fast display
# Function to generate subtitles using faster-whisper
def generate_subtitles_from_audio(audio_file_path):
    """Generate subtitle timing and text using faster-whisper"""
    try:
        print(f"Transcribing audio: {audio_file_path}")
        segments, info = whisper_model.transcribe(audio_file_path, word_timestamps=True)
        
        subtitle_data = []
        for segment in segments:
            subtitle_data.append({
                'start': segment.start,
                'end': segment.end,
                'text': segment.text.strip()
            })
        
        print(f"Generated {len(subtitle_data)} subtitle segments")
        return subtitle_data
    except Exception as e:
        print(f"Error generating subtitles: {e}")
        return []

# Function to get background clip with looping
def get_bg_clip(start_time, dur):
    bg_dur = background.duration
    start = start_time % bg_dur
    end = (start_time + dur) % bg_dur
    if end > start:
        return background.subclipped(start, end)
    else:
        clip1 = background.subclipped(start, bg_dur)
        clip2 = background.subclipped(0, end)
        return concatenate_videoclips([clip1, clip2])

# Initialize current time for background
current_time = 0

# Read the script
with open('videoscript.txt', 'r') as f:
    lines = f.readlines()

# List to hold audio clips and video clips
audio_clips = []
video_clips = []

# Parse lines and collect all data first (no API calls yet)
i = 0
dialogue_data = []  # Store all dialogue and image info
while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1
        continue
    
    # New format - check if this is an image line
    if line.startswith('$') and '^' in line and '$' in line:
        # This is the image line
        match = re.search(r'\^\s*(.*?)\s*\^', line)
        if match and len(dialogue_data) > 0:
            image_desc = match.group(1)
            # Add image description to the last dialogue entry
            dialogue_data[-1]['image_desc'] = image_desc
        i += 1
        continue
    
    # Speaker line
    if ':' in line:
        speaker, dialogue = line.split(':', 1)
        current_speaker = speaker.strip().lower()
        # Remove [emotion]
        current_dialogue = re.sub(r'\[.*?\]', '', dialogue).strip()
        
        # Store dialogue data
        dialogue_data.append({
            'speaker': current_speaker,
            'dialogue': current_dialogue,
            'image_desc': None  # Will be filled by next image line
        })
    i += 1

print(f"Found {len(dialogue_data)} dialogue segments to process")

# Step 1: Download all images first (most efficient, no API usage)
print("\n=== STEP 1: Downloading all images ===")
for idx, data in enumerate(dialogue_data):
    if data['image_desc']:
        image_path = f"temp_image_{idx}.png"
        print(f"[{idx+1}/{len(dialogue_data)}] Downloading image for: {data['image_desc']}")
        
        if download_image(data['image_desc'], image_path):
            data['image_path'] = image_path
            print(f"✓ Image ready for {data['speaker']}'s dialogue")
        else:
            print(f"✗ Using fallback image for {data['speaker']}'s dialogue")
            data['image_path'] = 'peter.png' if data['speaker'] == 'peter' else 'stewie.png'
    else:
        # Fallback to character image
        data['image_path'] = 'peter.png' if data['speaker'] == 'peter' else 'stewie.png'

# Step 2: Generate audio only after all images are ready
print(f"\n=== STEP 2: Generating audio for {len(dialogue_data)} segments ===")
for idx, data in enumerate(dialogue_data):
    current_speaker = data['speaker']
    current_dialogue = data['dialogue']
    image_path = data['image_path']
    
    # Now process the audio and video
    voice_id = '4BoDaQ6aygOP6fpsUmJe' if current_speaker == 'peter' else 'yco9hkSzXpAeaJXfPNpa'
    print(f"[{idx+1}/{len(dialogue_data)}] Generating audio for {current_speaker}: {current_dialogue[:50]}...")
    
    try:
        audio = client.text_to_speech.convert(voice_id=voice_id, text=current_dialogue)
        # Save to temp file
        temp_file = f"temp_{current_speaker}_{len(audio_clips)}.mp3"
        save(audio, temp_file)
        # Load as AudioFileClip to get duration
        audio_clip = AudioFileClip(temp_file)
        duration = audio_clip.duration
        audio_clips.append(audio_clip)
        
        # Get background subclip
        bg_clip = get_bg_clip(current_time, duration)
        current_time += duration
        
        # Create layers for the video composition
        layers = [bg_clip]
        
        # Add the Bing keyword image at the top (if downloaded successfully) - smaller size, original aspect ratio
        if os.path.exists(image_path) and image_path.startswith('temp_image_'):
            try:
                with Image.open(image_path) as bing_img:
                    # Get original dimensions
                    orig_width, orig_height = bing_img.size
                    
                    # Calculate new size maintaining aspect ratio, max width 600px
                    max_width = 600
                    if orig_width > max_width:
                        ratio = max_width / orig_width
                        new_width = max_width
                        new_height = int(orig_height * ratio)
                    else:
                        new_width = orig_width
                        new_height = orig_height
                    
                    # Resize maintaining aspect ratio
                    resized_bing_img = bing_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                    bing_img_array = np.array(resized_bing_img)
                    bing_image_clip = ImageClip(bing_img_array, duration=duration)
                    # Position at top center
                    bing_image_clip = bing_image_clip.with_position(('center', 50))
                    layers.append(bing_image_clip)
                    print(f"Added Bing image at top ({new_width}x{new_height})")
            except Exception as e:
                print(f"Failed to process Bing image: {e}")
        
        # Add fast subtitles in the middle center (will be processed after audio generation)
        # Placeholder for now - subtitles will be added using faster-whisper after audio is complete
        print("Subtitle placeholder - will be generated automatically using faster-whisper")
        
        # Add character image at bottom (original aspect ratio)
        character_img_path = 'peter.png' if current_speaker == 'peter' else 'stewie.png'
        try:
            with Image.open(character_img_path) as char_img:
                # Get original dimensions
                orig_width, orig_height = char_img.size
                
                # Scale to reasonable size while maintaining aspect ratio
                max_height = 600  # Maximum height for character images
                if orig_height > max_height:
                    ratio = max_height / orig_height
                    new_width = int(orig_width * ratio)
                    new_height = max_height
                else:
                    new_width = orig_width
                    new_height = orig_height
                
                # Resize maintaining aspect ratio
                resized_char_img = char_img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                char_img_array = np.array(resized_char_img)
                char_image_clip = ImageClip(char_img_array, duration=duration)
                
                # Position at bottom center
                bottom_y = 1920 - new_height - 50  # 50px from bottom
                char_image_clip = char_image_clip.with_position(('center', bottom_y))
                layers.append(char_image_clip)
                print(f"Added {current_speaker} character image at bottom ({new_width}x{new_height})")
        except Exception as e:
            print(f"Failed to load character image: {e}")
        
        # Overlay all layers
        video_clip = CompositeVideoClip(layers)
        video_clips.append(video_clip)
        
        print(f"✓ Completed segment {idx+1}/{len(dialogue_data)}")
        
    except Exception as e:
        print(f"✗ Failed to process segment {idx+1}: {e}")
        continue

# Concatenate audio clips
if audio_clips:
    combined_audio = concatenate_audioclips(audio_clips)
    combined_audio.write_audiofile("combined_audio.mp3", codec="mp3")
    print("Combined audio saved as combined_audio.mp3")

# Concatenate video clips
if video_clips:
    # Generate automatic subtitles using faster-whisper
    print("\n=== STEP 3: Generating automatic subtitles ===")
    subtitle_segments = generate_subtitles_from_audio("combined_audio.mp3")
    
    # Create subtitle clips
    subtitle_clips = []
    for segment in subtitle_segments:
        try:
            # Break long text into two lines for better readability
            text = segment['text'].strip()
            words = text.split()
            
            # Split text into two lines if it's too long
            if len(words) > 6:  # If more than 6 words, split into two lines
                mid_point = len(words) // 2
                line1 = ' '.join(words[:mid_point])
                line2 = ' '.join(words[mid_point:])
                formatted_text = f"{line1}\n{line2}"
            else:
                formatted_text = text
            
            # Use correct TextClip parameters with yellow text and black background
            subtitle_clip = TextClip(
                text=formatted_text,
                font_size=45,
                color='yellow',
                bg_color='black',
                size=(1000, None),  # Width=1000, auto height
                text_align='center',
                horizontal_align='center',
                vertical_align='center',
                margin=(10, 5)  # Add some padding around text
            ).with_duration(segment['end'] - segment['start']).with_start(segment['start'])
            
            # Position in the middle area of screen (between top image and bottom character)
            # Top image ends around y=400, bottom image starts around y=1200
            # So subtitle should be around y=800 (middle of available space)
            subtitle_clip = subtitle_clip.with_position(('center', 800))
            subtitle_clips.append(subtitle_clip)
            print(f"✓ Created subtitle: {formatted_text.replace(chr(10), ' | ')}...")
        except Exception as e:
            print(f"Failed to create subtitle clip: {e}")
    
    print(f"Created {len(subtitle_clips)} subtitle clips")
    
    # Combine video with subtitles
    final_video = concatenate_videoclips(video_clips)
    
    # Add subtitles as overlay
    if subtitle_clips:
        final_video = CompositeVideoClip([final_video] + subtitle_clips)
        print("Added automatic subtitles to video")
    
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
for i in range(len(video_clips)):
    temp_img = f"temp_image_{i}.png"
    if os.path.exists(temp_img):
        os.remove(temp_img)

# Close background
background.close()