# Data Flow Documentation

## Overview

The Family Guy Reel Generator follows a structured data flow from script input to final video output. This document provides a detailed explanation of each step in the process.

## High-Level Architecture

```
Input Layer → Processing Layer → Output Layer
     ↓              ↓              ↓
Script Files → Voice/Image Gen → Video File
```

## Detailed Data Flow

### 1. Script Input Processing

**Input**: `videoscript.txt`

```
Format:
Character: Dialogue [emotion]
$Image Description : ^SearchTerm^ $
```

**Processing Steps**:
1. **File Reading**: Script is read line by line
2. **Parsing**: Each line is categorized as:
   - Dialogue line (contains character name and text)
   - Image query line (starts with `$` and contains search terms)
3. **Character Detection**: System identifies Peter vs Stewie lines
4. **Emotion Extraction**: Extracts emotion tags from dialogue

**Output**: Structured data containing:
- Character assignments
- Dialogue text
- Emotion tags
- Image search queries

### 2. Voice Generation Pipeline

**Input**: Parsed dialogue + character assignments

**Processing Steps**:
1. **API Authentication**: Connect to ElevenLabs using API key
2. **Voice Selection**: 
   - Peter lines → Peter Voice ID
   - Stewie lines → Stewie Voice ID
3. **Text-to-Speech**: Each dialogue line is converted to audio
4. **Audio Processing**: 
   - Temporary files created (`temp_peter_X.mp3`, `temp_stewie_X.mp3`)
   - Audio clips are timed and synchronized
5. **Concatenation**: All audio clips combined into `combined_audio.mp3`

**Output**: 
- Individual audio files for each dialogue
- Combined audio track
- Timing information for synchronization

### 3. Image Processing Pipeline

**Input**: Image search queries from script

**Processing Steps**:
1. **Query Processing**: Extract search terms from `$` lines
2. **Web Scraping**: 
   - Primary: Search GeeksforGeeks for technical content
   - Secondary: General Bing image search
   - Tertiary: Fallback searches with modified terms
3. **Image Download**: 
   - Multiple URLs attempted per query
   - Images validated for format and size
   - Downloaded to temporary files (`temp_image_X.png`)
4. **Image Processing**:
   - Resize to fit video dimensions (1080x1920)
   - Format conversion if needed
   - Quality optimization

**Output**:
- Processed image files
- Image timing aligned with dialogue

### 4. Video Assembly

**Input**: 
- Audio track (`combined_audio.mp3`)
- Processed images
- Background video or generated background
- Character images (peter.png, stewie.png)

**Processing Steps**:
1. **Background Preparation**:
   - Load `background.mp4` or create colored background
   - Loop background to match audio duration
2. **Character Integration**:
   - Load character images
   - Position characters in frame
   - Sync character visibility with dialogue
3. **Image Overlay**:
   - Layer context images based on timing
   - Apply transitions between images
4. **Composition**:
   - Combine all visual elements
   - Ensure proper aspect ratio (9:16 for vertical video)

**Output**: Video track with all visual elements

### 5. Subtitle Generation

**Input**: Combined audio track

**Processing Steps**:
1. **Whisper Initialization**: Load AI transcription model
2. **Audio Transcription**: 
   - Transcribe audio to text with timestamps
   - Generate word-level timing
3. **Subtitle Formatting**:
   - Create text overlays with proper positioning
   - Apply styling (font, color, background)
   - Sync with audio timestamps
4. **Integration**: Add subtitles as video overlay

**Output**: Subtitle track with precise timing

### 6. Final Assembly

**Input**: All processed components

**Processing Steps**:
1. **Track Combination**:
   - Video track (background + characters + images)
   - Audio track (combined dialogue)
   - Subtitle track (text overlays)
2. **Synchronization**: Ensure all tracks are properly aligned
3. **Encoding**: 
   - Video codec: H.264
   - Audio codec: AAC
   - Frame rate: 30fps
   - Resolution: 1080x1920
4. **File Output**: Write to `output_video.mp4`

**Output**: Final video file ready for sharing

## Data Structures

### Script Parsing Output
```python
{
    'dialogues': [
        {
            'character': 'Peter',
            'text': 'Hey Stewie...',
            'emotion': 'casual',
            'index': 0
        }
    ],
    'image_queries': [
        {
            'description': 'Load Balancer',
            'search_term': 'LoadBalancer',
            'dialogue_index': 0
        }
    ]
}
```

### Audio Processing Output
```python
{
    'audio_clips': [AudioFileClip1, AudioFileClip2, ...],
    'durations': [2.5, 3.2, 1.8, ...],
    'combined_duration': 15.7,
    'combined_file': 'combined_audio.mp3'
}
```

### Video Assembly Output
```python
{
    'video_clips': [VideoClip1, VideoClip2, ...],
    'subtitle_clips': [TextClip1, TextClip2, ...],
    'background_clip': VideoClip,
    'final_video': CompositeVideoClip
}
```

## Error Handling

### File System Errors
- Missing input files → Use defaults or skip optional components
- Permission errors → Display clear error messages
- Disk space issues → Check available space before processing

### API Errors
- Network connectivity → Retry with exponential backoff
- Authentication failures → Verify API keys and display help
- Rate limiting → Queue requests and wait appropriately

### Processing Errors
- Image download failures → Continue with available images
- Audio generation errors → Skip problematic lines with warnings
- Video encoding issues → Try different codecs or settings

## Performance Considerations

### Bottlenecks
1. **Voice Generation**: 2-5 seconds per dialogue line
2. **Image Download**: 1-3 seconds per image (network dependent)
3. **Video Encoding**: 10-30 seconds (length dependent)

### Optimization Strategies
1. **Parallel Processing**: Download images while generating audio
2. **Caching**: Store downloaded images for reuse
3. **Quality Settings**: Adjustable video quality for faster processing
4. **Resource Management**: Clean up temporary files during processing

## File Management

### Temporary Files
- `temp_peter_X.mp3` - Individual Peter dialogue clips
- `temp_stewie_X.mp3` - Individual Stewie dialogue clips  
- `temp_image_X.png` - Downloaded and processed images
- `combined_audio.mp3` - Combined audio track (kept for debugging)

### Cleanup Process
1. Individual audio files deleted after combination
2. Temporary images deleted after video assembly
3. Combined audio kept for potential reuse
4. Only final output video remains

## Configuration Options

### Environment Variables
- `ELEVENLABS_API_KEY`: API authentication
- `PETER_VOICE_ID`: Peter Griffin voice model
- `STEWIE_VOICE_ID`: Stewie Griffin voice model

### Processing Parameters
- Video resolution: 1080x1920 (configurable)
- Frame rate: 30fps (configurable)
- Audio quality: AAC standard (configurable)
- Whisper model: 'base' (configurable: tiny, base, small, medium, large)

This data flow ensures a robust, scalable system that can handle various input scenarios while producing high-quality video output.
