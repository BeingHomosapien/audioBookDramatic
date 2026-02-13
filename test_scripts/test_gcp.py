#!/usr/bin/env python3
"""
Simple test script to verify Google Cloud TTS is working
"""
from google.cloud import texttospeech

def test_gcp_tts():
    print( "Testing Google Cloud Text-to-Speech..." )

    # Initialize client
    client = texttospeech.TextToSpeechClient()
    print( "✓ Successfully connected to Google Cloud TTS" )

    # Set the text input
    synthesis_input = texttospeech.SynthesisInput(
        text="Hello! This is a test of Google Cloud Text to Speech." )

    # Configure voice
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name="en-US-Neural2-D",
        ssml_gender=texttospeech.SsmlVoiceGender.MALE
    )
    print( "✓ Using voice: en-US-Neural2-D (Male, Neural)" )

    # Configure audio output
    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    # Perform text-to-speech request
    print( "✓ Generating audio..." )
    response = client.synthesize_speech(
        input=synthesis_input,
        voice=voice,
        audio_config=audio_config
    )

    # Save the output
    import os
    from pathlib import Path

    # Get project root directory (parent of test_scripts)
    project_root = Path( __file__ ).parent.parent
    output_dir = project_root / "output"
    output_dir.mkdir( exist_ok=True )

    output_file = output_dir / "test_output.mp3"
    with open( output_file, "wb" ) as out:
        out.write( response.audio_content )

    print( f"✓ Success! Audio saved to: { output_file }" )
    print( "\nYour Google Cloud TTS is working correctly!" )
    print( "You can now use the audiobook converter." )

if __name__ == "__main__":
    try:
        test_gcp_tts()
    except Exception as e:
        print( f"✗ Error: { e }" )
        print( "\nTroubleshooting:" )
        print( "1. Make sure Text-to-Speech API is enabled in your GCP project" )
        print( "2. Check that you're authenticated: gcloud auth application-default login" )
        print( "3. Verify your project has billing enabled" )
