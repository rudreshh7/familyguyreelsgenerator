#!/usr/bin/env python3
"""
Test script for Family Guy Reel Generator
This script helps users verify their setup is working correctly.
"""

import os
import sys
from pathlib import Path

def check_environment_variables():
    """Check if required environment variables are set."""
    print("🔍 Checking environment variables...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = [
        'ELEVENLABS_API_KEY',
        'PETER_VOICE_ID', 
        'STEWIE_VOICE_ID'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        print("📝 Please check your .env file")
        return False
    else:
        print("✅ All required environment variables are set")
        return True

def check_dependencies():
    """Check if required packages can be imported."""
    print("\n🔍 Checking Python dependencies...")
    
    required_packages = [
        'elevenlabs',
        'moviepy', 
        'PIL',
        'requests',
        'bs4',
        'faster_whisper',
        'dotenv',
        'numpy'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package}")
    
    if missing_packages:
        print(f"\n💡 Install missing packages with: pip install {' '.join(missing_packages)}")
        return False
    else:
        print("\n✅ All required packages are available")
        return True

def check_files():
    """Check if required files exist."""
    print("\n🔍 Checking project files...")
    
    required_files = [
        'generate_audio.py',
        'videoscript.txt',
        'requirements.txt',
        '.env'
    ]
    
    optional_files = [
        'peter.png',
        'stewie.png', 
        'background.mp4'
    ]
    
    missing_required = []
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            missing_required.append(file)
            print(f"❌ {file}")
    
    print("\n📁 Optional files:")
    for file in optional_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"⚪ {file} (optional)")
    
    if missing_required:
        print(f"\n❌ Missing required files: {', '.join(missing_required)}")
        return False
    else:
        print("\n✅ All required files are present")
        return True

def test_api_connection():
    """Test connection to ElevenLabs API."""
    print("\n🔍 Testing ElevenLabs API connection...")
    
    try:
        from elevenlabs import ElevenLabs
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv('ELEVENLABS_API_KEY')
        
        if not api_key:
            print("❌ No API key found")
            return False
        
        client = ElevenLabs(api_key=api_key)
        
        # Test API by getting user info (lightweight call)
        user = client.user.get()
        print(f"✅ Connected successfully! User: {user.subscription.tier}")
        return True
        
    except Exception as e:
        print(f"❌ API connection failed: {str(e)}")
        return False

def test_script_parsing():
    """Test if the script file can be parsed correctly."""
    print("\n🔍 Testing script parsing...")
    
    try:
        with open('videoscript.txt', 'r', encoding='utf-8') as file:
            content = file.read()
        
        lines = content.split('\n')
        dialogue_count = len([line for line in lines if line.strip() and not line.strip().startswith('$')])
        image_count = len([line for line in lines if line.strip().startswith('$')])
        
        print(f"✅ Found {dialogue_count} dialogue lines and {image_count} image queries")
        
        if dialogue_count == 0:
            print("⚠️  No dialogue found in script")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Script parsing failed: {str(e)}")
        return False

def display_results(all_passed):
    """Display final test results."""
    print("\n" + "="*50)
    if all_passed:
        print("🎉 ALL TESTS PASSED!")
        print("✅ Your setup is ready to generate videos")
        print("\n📋 To generate a video:")
        print("1. Run: python generate_audio.py")
        print("2. Wait for processing to complete")
        print("3. Find your video in output_video.mp4")
    else:
        print("❌ SOME TESTS FAILED")
        print("Please fix the issues above before generating videos")
        print("\n📖 Check README.md for detailed setup instructions")
    print("="*50)

def main():
    """Main test function."""
    print("🧪 Family Guy Reel Generator - System Test")
    print("="*50)
    
    tests = [
        check_files(),
        check_dependencies(),
        check_environment_variables(),
        test_script_parsing(),
        test_api_connection()
    ]
    
    all_passed = all(tests)
    display_results(all_passed)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
