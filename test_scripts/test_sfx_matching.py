#!/usr/bin/env python3
"""
Test SFX Matching with AI
Demonstrates how Gemini selects the best sound file for tags
"""
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert( 0, str( Path( __file__ ).parent.parent ) )

from src.sfx_manager import SFXManager

def main():
    print( "=== Testing AI-Powered SFX Matching ===" )
    print()

    # Initialize SFX Manager (will use GEMINI_API_KEY from environment)
    sfx = SFXManager()

    # Test SFX tag matching
    print( "Testing SFX tags:" )
    print( "-" * 50 )

    sfx_tags = [
        'thunder',
        'rain',
        'door_creak',
        'footsteps',
        'wind',
        'heartbeat',
        'crash'
    ]

    for tag in sfx_tags:
        file_path = sfx.match_sfx_tag( tag )
        if not file_path:
            print( f"  Warning: No match found for { tag }" )
        print()

    # Test background music tag matching
    print( "\nTesting Background Music tags:" )
    print( "-" * 50 )

    bgmusic_tags = [
        'dark_ambient',
        'orchestral_tense',
        'piano_peaceful',
        'action_intense',
        'mystery',
        'none'
    ]

    for tag in bgmusic_tags:
        file_path = sfx.match_bgmusic_tag( tag )
        if not file_path and tag != 'none':
            print( f"  Warning: No match found for { tag }" )
        print()

    print( "\n✓ Test complete!" )
    print( "\nNote: Download sound files to sfx_library/ folders to get actual matches" )

if __name__ == '__main__':
    main()
