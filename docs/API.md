# API Documentation

## Overview

The Family Guy Reel Generator primarily uses the ElevenLabs API for voice synthesis and integrates with several other services for comprehensive video generation.

## ElevenLabs API Integration

### Authentication

```python
from elevenlabs import ElevenLabs
import os

client = ElevenLabs(api_key=os.getenv('ELEVENLABS_API_KEY'))
```

### Voice Generation

#### Basic Usage
```python
# Generate speech for Peter
audio = client.generate(
    text="Hey Lois, this is awesome!",
    voice=os.getenv('PETER_VOICE_ID'),
    model="eleven_monolingual_v1"
)

# Save audio file
with open("peter_dialogue.mp3", "wb") as f:
    f.write(audio)
```

#### Advanced Usage with Settings
```python
from elevenlabs import Voice, VoiceSettings

audio = client.generate(
    text="Blast! This technology is fascinating!",
    voice=Voice(
        voice_id=os.getenv('STEWIE_VOICE_ID'),
        settings=VoiceSettings(
            stability=0.71,
            similarity_boost=0.5,
            style=0.0,
            use_speaker_boost=True
        )
    ),
    model="eleven_monolingual_v1"
)
```

### Voice Settings Parameters

| Parameter | Range | Description | Peter Recommended | Stewie Recommended |
|-----------|-------|-------------|-------------------|-------------------|
| stability | 0.0-1.0 | Voice consistency | 0.75 | 0.85 |
| similarity_boost | 0.0-1.0 | Voice similarity to original | 0.8 | 0.7 |
| style | 0.0-1.0 | Style strength | 0.0 | 0.2 |
| use_speaker_boost | boolean | Enhance speaker characteristics | True | True |

### Error Handling

```python
from elevenlabs import APIError, RateLimitError, AuthenticationError

try:
    audio = client.generate(text=dialogue, voice=voice_id)
except AuthenticationError:
    print("Invalid API key or unauthorized access")
except RateLimitError:
    print("Rate limit exceeded, waiting...")
    time.sleep(60)  # Wait before retry
except APIError as e:
    print(f"API error occurred: {e}")
```

## Image Search Integration

### Bing Search Implementation

```python
import requests
import urllib.parse
from bs4 import BeautifulSoup

def search_images(query, max_results=10):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://www.bing.com/images/search?q={encoded_query}&form=HDRSC2"
    
    response = requests.get(url, headers=headers)
    
    # Extract image URLs using regex patterns
    image_patterns = [
        r'"murl":"([^"]*\.(?:jpg|jpeg|png|webp)[^"]*)"',
        r'"src":"([^"]*\.(?:jpg|jpeg|png|webp)[^"]*)"'
    ]
    
    urls = []
    for pattern in image_patterns:
        matches = re.findall(pattern, response.text, re.IGNORECASE)
        urls.extend(matches[:max_results])
    
    return urls[:max_results]
```

### Image Download and Processing

```python
from PIL import Image
import requests

def download_and_process_image(url, filename, size=(1080, 1920)):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Save original
        with open(f"temp_{filename}", "wb") as f:
            f.write(response.content)
        
        # Process image
        with Image.open(f"temp_{filename}") as img:
            # Convert to RGB if needed
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Resize while maintaining aspect ratio
            img.thumbnail(size, Image.Resampling.LANCZOS)
            
            # Create new image with target size and center original
            new_img = Image.new('RGB', size, (0, 0, 0))
            paste_x = (size[0] - img.width) // 2
            paste_y = (size[1] - img.height) // 2
            new_img.paste(img, (paste_x, paste_y))
            
            new_img.save(filename)
            return True
    except Exception as e:
        print(f"Failed to download/process {url}: {e}")
        return False
```

## Whisper AI Integration

### Model Initialization

```python
from faster_whisper import WhisperModel

# Initialize model (downloads on first use)
model = WhisperModel("base", device="cpu", compute_type="int8")
```

### Audio Transcription

```python
def transcribe_audio(audio_file):
    segments, info = model.transcribe(
        audio_file,
        beam_size=5,
        language="en",
        condition_on_previous_text=False
    )
    
    transcription_data = []
    for segment in segments:
        transcription_data.append({
            'start': segment.start,
            'end': segment.end, 
            'text': segment.text.strip(),
            'words': [
                {
                    'start': word.start,
                    'end': word.end,
                    'word': word.word
                }
                for word in segment.words
            ]
        })
    
    return transcription_data
```

## MoviePy Integration

### Video Creation

```python
from moviepy import *

# Create image clip
image_clip = ImageClip("peter.png", duration=3.0).resized(height=400)

# Create text clip (subtitle)
text_clip = TextClip(
    "Hey Lois!",
    font='Arial-Bold',
    fontsize=50,
    color='white',
    bg_color='black'
).with_position(('center', 'bottom')).with_duration(3.0)

# Composite video
video = CompositeVideoClip([
    background_clip,
    image_clip.with_position('center'),
    text_clip
])

# Add audio
final_video = video.with_audio(AudioFileClip("dialogue.mp3"))

# Export
final_video.write_videofile(
    "output.mp4",
    fps=30,
    codec='libx264',
    audio_codec='aac'
)
```

### Advanced Video Effects

```python
# Fade in/out effects
image_clip = image_clip.fadein(0.5).fadeout(0.5)

# Position animations
image_clip = image_clip.with_position(lambda t: ('center', 50 + t * 10))

# Resize animations
image_clip = image_clip.resized(lambda t: 1 + 0.1 * t)
```

## Configuration Management

### Environment Variables Setup

```python
from dotenv import load_dotenv
import os

load_dotenv()

# Required variables
ELEVENLABS_API_KEY = os.getenv('ELEVENLABS_API_KEY')
PETER_VOICE_ID = os.getenv('PETER_VOICE_ID')
STEWIE_VOICE_ID = os.getenv('STEWIE_VOICE_ID')

# Optional variables with defaults
WHISPER_MODEL = os.getenv('WHISPER_MODEL', 'base')
VIDEO_FPS = int(os.getenv('VIDEO_FPS', '30'))
VIDEO_QUALITY = os.getenv('VIDEO_QUALITY', 'medium')
```

### Quality Settings

```python
QUALITY_SETTINGS = {
    'low': {
        'fps': 24,
        'resolution': (720, 1280),
        'bitrate': '1000k'
    },
    'medium': {
        'fps': 30,
        'resolution': (1080, 1920),
        'bitrate': '2500k'
    },
    'high': {
        'fps': 60,
        'resolution': (1080, 1920), 
        'bitrate': '5000k'
    }
}
```

## Rate Limiting and Best Practices

### ElevenLabs Rate Limits

```python
import time
from functools import wraps

def rate_limit(calls_per_minute=60):
    def decorator(func):
        last_called = [0.0]
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            left_to_wait = 60.0 / calls_per_minute - elapsed
            if left_to_wait > 0:
                time.sleep(left_to_wait)
            ret = func(*args, **kwargs)
            last_called[0] = time.time()
            return ret
        return wrapper
    return decorator

@rate_limit(calls_per_minute=30)
def generate_voice(text, voice_id):
    return client.generate(text=text, voice=voice_id)
```

### Retry Logic

```python
import time
from functools import wraps

def retry_on_failure(max_retries=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise e
                    print(f"Attempt {attempt + 1} failed: {e}")
                    time.sleep(delay * (2 ** attempt))  # Exponential backoff
            return None
        return wrapper
    return decorator
```

## Error Codes and Troubleshooting

### Common ElevenLabs Errors

| Error Code | Description | Solution |
|------------|-------------|----------|
| 401 | Unauthorized | Check API key |
| 429 | Rate limit exceeded | Implement rate limiting |
| 400 | Invalid request | Validate input parameters |
| 500 | Server error | Retry with backoff |

### Image Download Errors

| Error | Description | Solution |
|-------|-------------|----------|
| Timeout | Request timeout | Increase timeout value |
| 404 | Image not found | Skip and try next image |
| 403 | Access forbidden | Use different user agent |
| Network error | Connection issue | Retry with different image |

### Video Processing Errors

| Error | Description | Solution |
|-------|-------------|----------|
| Codec not found | Missing video codec | Install FFmpeg |
| Memory error | Insufficient RAM | Reduce video quality |
| File permission | Cannot write file | Check file permissions |
| Invalid format | Unsupported format | Convert to supported format |

## Performance Optimization

### Parallel Processing

```python
import concurrent.futures
import threading

def process_parallel(items, func, max_workers=4):
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_item = {executor.submit(func, item): item for item in items}
        
        for future in concurrent.futures.as_completed(future_to_item):
            item = future_to_item[future]
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                print(f"Error processing {item}: {e}")
                results.append(None)
    
    return results
```

### Caching Implementation

```python
import hashlib
import pickle
import os

def cache_result(cache_dir="cache"):
    os.makedirs(cache_dir, exist_ok=True)
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key
            cache_key = hashlib.md5(
                f"{func.__name__}_{str(args)}_{str(kwargs)}".encode()
            ).hexdigest()
            
            cache_file = os.path.join(cache_dir, f"{cache_key}.cache")
            
            # Check if cached result exists
            if os.path.exists(cache_file):
                with open(cache_file, 'rb') as f:
                    return pickle.load(f)
            
            # Generate result and cache it
            result = func(*args, **kwargs)
            with open(cache_file, 'wb') as f:
                pickle.dump(result, f)
            
            return result
        return wrapper
    return decorator
```

This API documentation provides comprehensive information for developers who want to understand, extend, or integrate with the Family Guy Reel Generator system.
