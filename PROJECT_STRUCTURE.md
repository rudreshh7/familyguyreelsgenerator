# Project Structure

This document provides an overview of the complete Family Guy Reel Generator project structure.

## 📁 Root Directory Structure

```
familyguyreelgenerator/
├── 📄 generate_audio.py          # Main video generation script
├── 📄 setup.py                   # Automated setup script
├── 📄 test_setup.py               # System verification script
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # Main documentation
├── 📄 LICENSE                    # MIT License
├── 📄 CONTRIBUTING.md            # Contribution guidelines
├── 📄 CHANGELOG.md               # Version history
├── 📄 .env.example               # Environment variables template
├── 📄 .gitignore                 # Git ignore rules
├── 📄 videoscript.txt           # Default script file
├── 📄 peter.png                 # Peter Griffin character image
├── 📄 stewie.png                # Stewie Griffin character image
├── 📄 background.mp4            # Background video (optional)
├── 📁 .github/                  # GitHub configuration
│   └── 📁 workflows/
│       └── 📄 ci.yml            # CI/CD pipeline
├── 📁 docs/                     # Documentation
│   ├── 📄 API.md                # API documentation
│   └── 📄 DATA_FLOW.md          # Data flow documentation
└── 📁 examples/                 # Example scripts
    ├── 📄 machine_learning.txt   # ML dialogue example
    ├── 📄 blockchain_explained.txt # Blockchain dialogue example
    └── 📄 cloud_computing.txt    # Cloud computing dialogue example
```

## 📋 File Descriptions

### Core Files

| File | Description | Required |
|------|-------------|----------|
| `generate_audio.py` | Main script that orchestrates the entire video generation process | ✅ Yes |
| `videoscript.txt` | Script file containing character dialogues and image queries | ✅ Yes |
| `requirements.txt` | Python package dependencies | ✅ Yes |
| `.env` | Environment variables (API keys) - created from `.env.example` | ✅ Yes |

### Character Assets

| File | Description | Required |
|------|-------------|----------|
| `peter.png` | Peter Griffin character image | ⚪ Optional |
| `stewie.png` | Stewie Griffin character image | ⚪ Optional |
| `background.mp4` | Custom background video | ⚪ Optional |

### Documentation

| File | Description |
|------|-------------|
| `README.md` | Comprehensive project documentation with setup instructions |
| `docs/API.md` | Detailed API documentation for developers |
| `docs/DATA_FLOW.md` | Technical documentation explaining the data flow |
| `CONTRIBUTING.md` | Guidelines for contributing to the project |
| `CHANGELOG.md` | Version history and release notes |

### Setup & Testing

| File | Description |
|------|-------------|
| `setup.py` | Automated setup script for easy installation |
| `test_setup.py` | System verification and testing script |
| `.env.example` | Template for environment variables |

### Examples

| File | Description |
|------|-------------|
| `examples/machine_learning.txt` | Example dialogue about machine learning concepts |
| `examples/blockchain_explained.txt` | Example dialogue explaining blockchain technology |
| `examples/cloud_computing.txt` | Example dialogue about cloud computing |

### Configuration

| File | Description |
|------|-------------|
| `.gitignore` | Files and directories to ignore in Git |
| `LICENSE` | MIT License file |
| `.github/workflows/ci.yml` | GitHub Actions CI/CD pipeline |

## 🔄 Generated Files (Output)

These files are created during the video generation process:

| File | Description | Auto-Deleted |
|------|-------------|--------------|
| `output_video.mp4` | Final generated video | No |
| `combined_audio.mp3` | Combined audio track | No |
| `temp_peter_*.mp3` | Temporary Peter audio clips | Yes |
| `temp_stewie_*.mp3` | Temporary Stewie audio clips | Yes |
| `temp_image_*.png` | Downloaded and processed images | Yes |

## 🗂️ Directory Purpose

### `.github/workflows/`
Contains GitHub Actions configuration for automated testing and CI/CD pipeline.

### `docs/`
Comprehensive technical documentation including:
- API reference for developers
- Data flow diagrams and explanations
- Architecture documentation

### `examples/`
Sample script files demonstrating different use cases:
- Technical concept explanations
- Educational content
- Various dialogue styles

## 🎯 Key Configuration Files

### Environment Variables (`.env`)
```env
ELEVENLABS_API_KEY=your_api_key_here
PETER_VOICE_ID=your_peter_voice_id
STEWIE_VOICE_ID=your_stewie_voice_id
```

### Script Format (`videoscript.txt`)
```
Character: Dialogue text [emotion]
$Image Description : ^SearchTerm^ $
```

### Dependencies (`requirements.txt`)
- Core AI/ML packages for voice and video processing
- Web scraping tools for image search
- Video processing libraries

## 🚀 Quick Start Structure

For new users, the minimal required structure is:
```
familyguyreelgenerator/
├── generate_audio.py
├── videoscript.txt
├── requirements.txt
└── .env
```

Optional enhancements:
```
├── peter.png
├── stewie.png
├── background.mp4
└── examples/
```

## 📦 Development Structure

For contributors and developers:
```
familyguyreelgenerator/
├── [All core files]
├── docs/
├── examples/
├── .github/workflows/
├── setup.py
├── test_setup.py
├── CONTRIBUTING.md
└── CHANGELOG.md
```

## 🎨 Customization Points

### Script Customization
- Edit `videoscript.txt` for custom dialogues
- Create new scripts in `examples/` directory

### Visual Customization
- Replace `peter.png` and `stewie.png` with custom character images
- Add `background.mp4` for custom backgrounds
- Modify image search queries in script files

### Audio Customization
- Use different ElevenLabs voice IDs in `.env`
- Adjust voice settings in `generate_audio.py`

This structure provides a clean, organized, and scalable foundation for the Family Guy Reel Generator project while maintaining ease of use for end users and flexibility for developers.
