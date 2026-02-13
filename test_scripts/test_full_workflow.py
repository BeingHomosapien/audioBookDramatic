#!/usr/bin/env python3
"""
Test Full Workflow - Text to Audiobook with SFX
Demonstrates the complete pipeline from text annotation to final audio with SFX
"""
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert( 0, str( Path( __file__ ).parent.parent ) )

def main():
    print( "=== Full Workflow Test ===" )
    print()
    print( "This demonstrates the complete pipeline:" )
    print( "1. Annotate text with AI (adds SSML + SFX + BGMUSIC tags)" )
    print( "2. Generate TTS audio (strips markers)" )
    print( "3. Match SFX tags to files using AI" )
    print( "4. Mix audio with SFX and background music" )
    print()
    print( "Example workflow:" )
    print( "-" * 60 )
    print()
    print( "Step 1: Annotate your text" )
    print( "  $ python annotate.py input/story.txt --sfx" )
    print( "  Output: input/story_annotated.txt" )
    print()
    print( "Step 2: Generate audiobook WITHOUT SFX (default)" )
    print( "  $ python main.py input/story_annotated.txt" )
    print( "  Output: output/story_annotated_audiobook.mp3 (clean speech only)" )
    print()
    print( "Step 3: Generate audiobook WITH SFX" )
    print( "  $ python main.py input/story_annotated.txt --sfx" )
    print( "  Output: output/story_annotated_audiobook.mp3 (clean speech)" )
    print( "          output/story_annotated_audiobook_sfx.mp3 (with SFX and music)" )
    print()
    print( "-" * 60 )
    print()
    print( "What the --sfx flag does:" )
    print( "  1. Calculates timing for SFX markers" )
    print( "     [SFX:thunder] at char 120 -> plays at 5.2 seconds" )
    print()
    print( "  2. Uses Gemini AI to match tags to files" )
    print( "     [SFX:thunder] -> sfx_library/nature/thunder_loud.mp3" )
    print( "     [BGMUSIC:dark_ambient] -> sfx_library/music/dark_orch.mp3" )
    print()
    print( "  3. Mixes everything together" )
    print( "     - Background music (looped, quiet -22dB)" )
    print( "     - Speech (main audio)" )
    print( "     - SFX overlays at specific times (-10dB)" )
    print()
    print( "Prerequisites:" )
    print( "  ✓ GEMINI_API_KEY environment variable set" )
    print( "  ✓ Google Cloud TTS credentials configured" )
    print( "  ✓ SFX files downloaded to sfx_library/ folders" )
    print()

if __name__ == '__main__':
    main()
