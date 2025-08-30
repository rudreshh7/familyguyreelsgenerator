# Family Guy Reel Generator 🎬

An automated video generation tool that creates Family Guy-style dialogue videos with Peter and Stewie characters, complete with voice synthesis, dynamic backgrounds, and automatic subtitles.

![Family Guy Reel Generator](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

## 🌟 Features

- **AI Voice Synthesis**: Uses ElevenLabs API to generate realistic Peter and Stewie voices
- **Dynamic Video Creation**: Automatically creates videos with character images and backgrounds
- **Smart Image Search**: Automatically downloads relevant images based on dialogue context
- **Automatic Subtitles**: Generates subtitles using Whisper AI transcription
- **Customizable Scripts**: Easy-to-edit script format for creating custom dialogues
- **Background Video Support**: Uses custom background videos or generates colored backgrounds

## 🎯 How It Works

The Family Guy Reel Generator follows this workflow:

```
Script Input → Voice Generation → Image Search → Video Assembly → Subtitle Generation → Final Output
```

### Data Flow Diagram

```mermaid
graph TD
    A[videoscript.txt] --> B[Script Parser]
    B --> C{Character Detection}
    C -->|Peter| D[Peter Voice Generation]
    C -->|Stewie| E[Stewie Voice Generation]
    
    B --> F[Image Query Extraction]
    F --> G[Bing Image Search]
    G --> H[Image Download & Processing]
    
    D --> I[Audio Concatenation]
    E --> I
    I --> J[Whisper Transcription]
    J --> K[Subtitle Generation]
    
    H --> L[Video Assembly]
    M[Background Video] --> L
    I --> L
    K --> L
    L --> N[output_video.mp4]
    
    style A fill:#e1f5fe
    style N fill:#c8e6c9
    style I fill:#fff3e0
    style L fill:#f3e5f5
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- ElevenLabs API account and API key
- Internet connection for image search and voice synthesis

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/rudreshjha18/familyguyreelgenerator.git
   cd familyguyreelgenerator
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root:
   ```env
   ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
   PETER_VOICE_ID=your_peter_voice_id
   STEWIE_VOICE_ID=your_stewie_voice_id
   ```

### Usage

1. **Prepare your script**
   Edit `videoscript.txt` with your dialogue:
   ```
   Stewie: Your dialogue here [emotion]
   $Image Query : ^SearchTerm^ $
   
   Peter: Your dialogue here [emotion]
   $Image Query : ^SearchTerm^ $
   ```

2. **Add character images** (optional)
   - Place `peter.png` and `stewie.png` in the project directory
   - Or let the system use default character representations

3. **Add background video** (optional)
   - Place `background.mp4` in the project directory
   - Or let the system generate a colored background
   - **Note**: Due to GitHub file size limits, you'll need to provide your own background video file

4. **Run the generator**
   ```bash
   python generate_audio.py
   ```

5. **Find your video**
   The generated video will be saved as `output_video.mp4`

## 📝 Script Format

The script format is designed to be simple yet powerful:

```
Character: Dialogue text [emotion/tone]
$Image Description : ^SearchKeyword^ $
```

### Example:
```
Stewie: Peter, what exactly is machine learning? [curious, slightly condescending]
$Machine Learning : ^MachineLearning^ $

Peter: Oh, that's easy Stewie! It's like teaching a computer to be smart, but not too smart, ya know? [confident, simple]
$Computer Learning : ^AI^ $
```

### Script Elements:
- **Character**: Either "Peter" or "Stewie"
- **Dialogue**: The text to be spoken
- **Emotion**: Optional emotion/tone in square brackets
- **Image Query**: Description for image search
- **Search Keyword**: Specific keyword for image search in ^^ symbols

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `ELEVENLABS_API_KEY` | Your ElevenLabs API key | Yes |
| `PETER_VOICE_ID` | Voice ID for Peter Griffin | Yes |
| `STEWIE_VOICE_ID` | Voice ID for Stewie Griffin | Yes |

### File Structure

```
familyguyreelgenerator/
├── generate_audio.py      # Main script
├── videoscript.txt        # Dialogue script
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create this)
├── README.md              # This file
├── peter.png             # Peter character image (optional)
├── stewie.png            # Stewie character image (optional)
├── background.mp4        # Background video (optional)
└── output_video.mp4      # Generated video (output)
```

## 🎨 Customization

### Adding New Characters

1. Add character images to the project directory
2. Modify the script parser to recognize new character names
3. Add voice IDs to your `.env` file
4. Update the voice generation logic in `generate_audio.py`

### Custom Backgrounds

- Replace `background.mp4` with your own background video
- Recommended specs: 1080x1920 (vertical), MP4 format
- The script will automatically loop short backgrounds

### Image Search Customization

The system uses Bing Image Search with these priorities:
1. GeeksforGeeks content (for technical terms)
2. Educational diagrams
3. General web search

Modify the `download_image()` function to change search behavior.

## 🛠️ Technical Details

### Core Technologies

- **ElevenLabs**: AI voice synthesis
- **MoviePy**: Video editing and assembly
- **Faster Whisper**: Automatic speech recognition for subtitles
- **Pillow**: Image processing
- **BeautifulSoup**: Web scraping for image search
- **Requests**: HTTP requests for API calls

### Performance Considerations

- Voice generation: ~2-5 seconds per dialogue line
- Image downloading: ~1-3 seconds per image
- Video assembly: ~10-30 seconds depending on length
- Subtitle generation: ~5-10 seconds for transcription

### Output Specifications

- **Video**: 1080x1920 (vertical format), MP4, H.264 codec
- **Audio**: AAC codec, synchronized with video
- **Subtitles**: Overlaid text with automatic timing
- **FPS**: 30fps for smooth playback

## 🚨 Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Ensure all dependencies are installed via `pip install -r requirements.txt`

2. **ElevenLabs API Error**: 
   - Check your API key in `.env`
   - Verify you have credits in your ElevenLabs account
   - Ensure voice IDs are correct

3. **Image Download Failures**:
   - Check internet connection
   - Some searches may fail - the script will continue with available images

4. **Video Assembly Errors**:
   - Ensure sufficient disk space
   - Check that character images exist or can be generated

5. **Subtitle Issues**:
   - Whisper model downloads automatically on first run
   - Ensure sufficient memory for transcription

### Debug Mode

Add debug prints to track the process:
```python
print(f"Processing dialogue: {dialogue}")
print(f"Generated audio length: {audio_duration}")
print(f"Downloaded images: {image_count}")
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- ElevenLabs for amazing voice synthesis
- OpenAI for Whisper transcription technology
- The MoviePy team for excellent video processing tools
- Family Guy creators for the inspiration

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Search existing GitHub issues
3. Create a new issue with detailed information

---

**Note**: This tool is for educational and entertainment purposes. Ensure you have appropriate rights for any content you generate and comply with ElevenLabs' usage policies.
