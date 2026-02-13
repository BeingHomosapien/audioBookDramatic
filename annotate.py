#!/usr/bin/env python3
"""
Text Annotation Script
Automatically adds SSML emotion tags to plain text using Google Gemini
"""
import argparse
from pathlib import Path
from src.text_annotator import TextAnnotator


def main():
    parser = argparse.ArgumentParser(
        description='Annotate text with SSML emotion tags using AI'
    )
    parser.add_argument(
        'input_file',
        help='Path to plain text file to annotate'
    )
    parser.add_argument(
        '-o', '--output',
        help='Output file path for annotated text (default: input_file with _annotated suffix)',
        default=None
    )
    parser.add_argument(
        '--api-key',
        help='Gemini API key (or set GEMINI_API_KEY environment variable)',
        default=None
    )
    parser.add_argument(
        '--sfx',
        action='store_true',
        help='Include sound effect markers in annotation'
    )

    args = parser.parse_args()

    # Determine output path
    input_path = Path( args.input_file )
    if not input_path.exists():
        print( f"Error: File '{ args.input_file }' not found" )
        return

    if args.output:
        output_path = Path( args.output )
    else:
        # Create output filename with _annotated suffix
        output_path = input_path.parent / f"{ input_path.stem }_annotated{ input_path.suffix }"

    # Initialize annotator
    try:
        annotator = TextAnnotator( api_key=args.api_key )
    except ValueError as e:
        print( f"Error: { e }" )
        print( "\nTo get a Gemini API key:" )
        print( "1. Go to https://makersuite.google.com/app/apikey" )
        print( "2. Create an API key" )
        print( "3. Set it: export GEMINI_API_KEY='your-key-here'" )
        return

    # Annotate the file
    try:
        print( f"Reading: { input_path }" )
        annotator.annotate_file( str( input_path ), str( output_path ), include_sfx=args.sfx )
        print( f"\n✓ Success!" )
        print( f"  Input:  { input_path }" )
        print( f"  Output: { output_path }" )

        if args.sfx:
            print( f"\n✓ SFX markers added!" )
            print( f"  Next step: Generate audiobook with sound effects" )
            print( f"  python main.py { output_path } --voice en-US-Neural2-D" )
        else:
            print( f"\nNow you can convert it to audio:" )
            print( f"  python main.py { output_path } --voice en-US-Neural2-D" )

    except Exception as e:
        print( f"✗ Error: { e }" )


if __name__ == '__main__':
    main()
