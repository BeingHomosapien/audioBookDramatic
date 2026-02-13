#!/usr/bin/env python3
"""
Simple Text-to-Audiobook Converter
Converts text files into audiobook MP3 files with optional SFX and background music
"""
import argparse
import os
from pathlib import Path
from src.tts_converter import TTSConverter
from src.sfx_parser import SFXParser

def main():
    parser = argparse.ArgumentParser( description='Convert text to audiobook with emotional voices' )
    parser.add_argument( 'input_file', help='Path to input text file' )
    parser.add_argument( '-o', '--output', help='Output audio file path (default: output/{input}_audiobook.mp3)', default=None )
    parser.add_argument( '--engine', choices=[ 'pyttsx3', 'gtts', 'google' ], default='google',
                        help='TTS engine to use ( google recommended for emotions )' )
    parser.add_argument( '--speed', type=float, default=1.0, help='Speech speed ( 0.5-2.0 )' )
    parser.add_argument( '--voice', help='Voice name ( for Google Cloud TTS, e.g., en-US-Neural2-A )', default='en-US-Neural2-D' )
    parser.add_argument( '--sfx', action='store_true', help='Process SFX and background music markers' )

    args = parser.parse_args()

    # Read input text
    input_path = Path(args.input_file)
    if not input_path.exists():
        print( f"Error: File '{ args.input_file }' not found" )
        return

    with open( input_path, 'r', encoding='utf-8' ) as f:
        text = f.read()

    # Parse and strip SFX and background music markers
    sfx_parser = SFXParser()
    clean_text, sfx_markers, bgmusic_markers = sfx_parser.parse( text )

    # Show summaries if markers were found
    if bgmusic_markers:
        print( "\n" + sfx_parser.get_bgmusic_summary( bgmusic_markers ) )

    if sfx_markers:
        print( "\n" + sfx_parser.get_sfx_summary( sfx_markers ) )

    if sfx_markers or bgmusic_markers:
        print( f"\nNote: All markers will be stripped for TTS generation\n" )

    # Determine output path
    if args.output:
        output_path = Path( args.output )
    else:
        # Use input filename for output: {input}_audiobook.mp3
        input_stem = input_path.stem
        output_path = Path( 'output' ) / f"{ input_stem }_audiobook.mp3"

    # Ensure output directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Convert to audio (using clean text without SFX markers)
    print(f"Converting '{ input_path.name }' to audiobook using { args.engine }...")
    if args.voice:
        print(f"Using voice: { args.voice }")
    converter = TTSConverter(engine=args.engine, voice_name=args.voice)
    converter.convert( clean_text, str(output_path), speed=args.speed )
    print( f"✓ Audiobook created: { output_path }" )

    # Process SFX and background music if --sfx flag is set
    if args.sfx and ( sfx_markers or bgmusic_markers ):
        print( "\n=== Processing SFX and Background Music ===" )

        from pydub import AudioSegment
        from src.sfx_manager import SFXManager
        from src.audio_mixer import AudioMixer

        # Calculate timing for markers based on audio duration
        audio = AudioSegment.from_file( str( output_path ) )
        audio_duration_ms = len( audio )
        text_length = len( text )

        print( f"\nCalculating timing..." )
        print( f"  Audio duration: {audio_duration_ms / 1000:.2f}s" )
        print( f"  Text length: { text_length } characters" )

        sfx_parser.estimate_timing( sfx_markers, text_length, audio_duration_ms )
        sfx_parser.estimate_timing( bgmusic_markers, text_length, audio_duration_ms )

        # Match tags to files using AI
        sfx_manager = SFXManager()

        print( "\nMatching SFX tags to files..." )
        for marker in sfx_markers:
            file_path = sfx_manager.match_sfx_tag( marker[ 'name' ] )
            marker[ 'file_path' ] = file_path

        print( "\nMatching background music tags to files..." )
        for marker in bgmusic_markers:
            file_path = sfx_manager.match_bgmusic_tag( marker[ 'name' ] )
            marker[ 'file_path' ] = file_path

        # Prepare SFX list for mixer
        sfx_list = [ ]
        for marker in sfx_markers:
            if marker.get( 'file_path' ):
                sfx_list.append( (
                    marker[ 'file_path' ],
                    marker[ 'time_ms' ],
                    -28  # Base SFX volume (will get +3dB boost during attack phase)
                ) )

        # Get background music (use first BGMUSIC marker that has a file)
        background_music = None
        for marker in bgmusic_markers:
            if marker.get( 'file_path' ):
                background_music = marker[ 'file_path' ]
                break

        # Debug output for background music
        if background_music:
            print( f"\n✓ Background music selected: { Path( background_music ).name }" )
        else:
            print( f"\n⚠ No background music file found (check sfx_library/music/ folder)" )

        # Create output path with _sfx suffix: {input}_audiobook_sfx.mp3
        sfx_output = str( output_path ).replace( '_audiobook.mp3', '_audiobook_sfx.mp3' )
        # Fallback for custom output paths that don't end with _audiobook.mp3
        if sfx_output == str( output_path ):
            sfx_output = str( output_path ).replace( '.mp3', '_sfx.mp3' )

        # Mix everything together
        print( "\nMixing audio..." )
        mixer = AudioMixer()
        mixer.add_multiple_effects(
            speech_path=str( output_path ),
            sfx_list=sfx_list,
            background_music=background_music,
            output_path=sfx_output,
            music_volume=-24,  # Quiet background music (increased from -28 to be more audible)
            fade_duration=4000  # 4 second fade in/out
        )

        print( f"\n✓ Final audiobook with SFX: { sfx_output }" )
    elif args.sfx:
        print( "\nNote: --sfx flag set but no SFX/BGMUSIC markers found in text" )

if __name__ == '__main__':
    main()
