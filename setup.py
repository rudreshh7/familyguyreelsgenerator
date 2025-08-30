#!/usr/bin/env python3
"""
Setup script for Family Guy Reel Generator
This script helps users set up the project environment and dependencies.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ is required. Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def create_virtual_environment():
    """Create a virtual environment if it doesn't exist."""
    venv_path = Path("venv")
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    return run_command(f"{sys.executable} -m venv venv", "Creating virtual environment")

def install_dependencies():
    """Install project dependencies."""
    # Determine the correct pip path based on OS
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
    else:  # macOS/Linux
        pip_path = "venv/bin/pip"
    
    return run_command(f"{pip_path} install -r requirements.txt", "Installing dependencies")

def setup_environment_file():
    """Create .env file from template if it doesn't exist."""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if env_example.exists():
        shutil.copy(env_example, env_file)
        print("✅ Created .env file from template")
        print("⚠️  Please edit .env file and add your ElevenLabs API credentials")
        return True
    else:
        print("❌ .env.example file not found")
        return False

def check_required_files():
    """Check if required files exist."""
    required_files = [
        "generate_audio.py",
        "requirements.txt",
        "videoscript.txt",
        ".env.example"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing required files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files are present")
    return True

def display_next_steps():
    """Display next steps for the user."""
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETE!")
    print("="*60)
    print("\nNext steps:")
    print("1. Edit the .env file and add your ElevenLabs API credentials:")
    print("   - ELEVENLABS_API_KEY=your_api_key_here")
    print("   - PETER_VOICE_ID=your_peter_voice_id")
    print("   - STEWIE_VOICE_ID=your_stewie_voice_id")
    print("\n2. (Optional) Add character images:")
    print("   - peter.png")
    print("   - stewie.png")
    print("\n3. (Optional) Add background video:")
    print("   - background.mp4")
    print("\n4. Edit videoscript.txt with your dialogue")
    print("\n5. Run the generator:")
    
    if os.name == 'nt':  # Windows
        print("   - venv\\Scripts\\activate")
    else:  # macOS/Linux
        print("   - source venv/bin/activate")
    
    print("   - python generate_audio.py")
    print("\n6. Find your video in output_video.mp4")
    print("\n" + "="*60)
    print("📖 Read README.md for detailed instructions")
    print("🐛 Report issues at: https://github.com/rudreshjha18/familyguyreelgenerator/issues")
    print("="*60)

def main():
    """Main setup function."""
    print("🚀 Family Guy Reel Generator Setup")
    print("="*40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check required files
    if not check_required_files():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Setup environment file
    if not setup_environment_file():
        print("⚠️  You'll need to create a .env file manually")
    
    # Display next steps
    display_next_steps()

if __name__ == "__main__":
    main()
