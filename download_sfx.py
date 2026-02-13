#!/usr/bin/env python3
"""
SFX Download Helper
Downloads free sound effects from various sources
"""
import os
import argparse
from pathlib import Path
import subprocess


def download_bbc_sounds():
    """
    Guide for downloading BBC Sound Effects
    BBC doesn't have a direct API, so we provide manual instructions
    """
    print( "=== BBC Sound Effects Download Guide ===" )
    print( "\nBBC offers 16,000+ free sound effects!" )
    print( "Website: https://sound-effects.bbcrewind.co.uk/" )
    print( "\nRecommended sounds for audiobooks:" )
    print( "\n1. Thunder & Lightning:" )
    print( "   Search: 'thunder'" )
    print( "   Download: Thunder claps, distant thunder, lightning" )
    print( "\n2. Rain:" )
    print( "   Search: 'rain'" )
    print( "   Download: Light rain, heavy rain, rain on roof" )
    print( "\n3. Doors:" )
    print( "   Search: 'door'" )
    print( "   Download: Door opening, closing, creaking" )
    print( "\n4. Footsteps:" )
    print( "   Search: 'footsteps'" )
    print( "   Download: Walking on wood, gravel, stairs" )
    print( "\n5. Wind:" )
    print( "   Search: 'wind'" )
    print( "   Download: Wind howling, gentle breeze" )
    print( "\n6. Ambient:" )
    print( "   Search: 'forest', 'night', 'city'" )
    print( "   Download: Forest ambience, night sounds, city atmosphere" )
    print( "\nHow to download:" )
    print( "1. Go to https://sound-effects.bbcrewind.co.uk/" )
    print( "2. Search for the sound you want" )
    print( "3. Click the download button (WAV format recommended)" )
    print( "4. Save to the appropriate sfx_library/ folder" )


def show_freesound_setup():
    """
    Show how to set up Freesound.org access
    """
    print( "=== Freesound.org Setup Guide ===" )
    print( "\nFreesound.org has 500,000+ free sounds!" )
    print( "\nSetup steps:" )
    print( "1. Create account: https://freesound.org/help/registration/" )
    print( "2. Get API key: https://freesound.org/apiv2/apply/" )
    print( "3. Set environment variable:" )
    print( "   export FREESOUND_API_KEY='your-key-here'" )
    print( "\nOnce setup, you can search and download directly via API" )


def download_essential_pack():
    """
    Create a starter pack download list
    """
    print( "=== Essential SFX Starter Pack ===" )
    print( "\nCreate these folders first:" )

    sfx_library = Path( "sfx_library" )

    categories = {
        'nature': [ 'thunder', 'rain_light', 'rain_heavy', 'wind', 'birds' ],
        'indoor': [ 'door_open', 'door_close', 'door_creak', 'footsteps_wood', 'footsteps_stairs' ],
        'ambient': [ 'forest', 'night', 'rain_ambience', 'wind_ambience' ],
        'horror': [ 'heartbeat', 'creaking', 'whisper' ],
        'action': [ 'crash', 'impact', 'thunder_loud' ]
    }

    print( "\nDownload these essential sounds:" )
    for category, sounds in categories.items():
        print( f"\n{ category.upper() }/" )
        for sound in sounds:
            print( f"  - { sound }.mp3" )

    print( "\n\nWhere to download each:" )
    print( "\nBBC Sound Effects (https://sound-effects.bbcrewind.co.uk/):" )
    print( "  ✓ All categories available" )
    print( "  ✓ High quality, professional recordings" )
    print( "  ✓ No attribution required" )

    print( "\nFreesound.org (https://freesound.org/):" )
    print( "  ✓ Huge variety" )
    print( "  ✓ User-uploaded (quality varies)" )
    print( "  ✓ Requires attribution for most" )

    print( "\n\nAfter downloading, organize like this:" )
    print( "sfx_library/" )
    print( "├── nature/" )
    print( "│   ├── thunder.mp3" )
    print( "│   ├── rain_light.mp3" )
    print( "│   └── wind.mp3" )
    print( "├── indoor/" )
    print( "│   ├── door_open.mp3" )
    print( "│   └── footsteps_wood.mp3" )
    print( "└── ..." )


def setup_library_folders():
    """Create the SFX library folder structure"""
    sfx_library = Path( "sfx_library" )

    categories = [
        'ambient',
        'nature',
        'indoor',
        'action',
        'magic',
        'horror',
        'urban',
        'music'
    ]

    print( "Creating SFX library folders..." )
    sfx_library.mkdir( exist_ok=True )

    for category in categories:
        ( sfx_library / category ).mkdir( exist_ok=True )
        print( f"  ✓ Created sfx_library/{ category }/" )

    # Create README
    readme_path = sfx_library / "README.md"
    readme_content = """# Sound Effects Library

## Free Sound Effect Sources

### BBC Sound Effects (Recommended)
- **URL**: https://sound-effects.bbcrewind.co.uk/
- **License**: Free to download and use, no attribution required
- **Quality**: Professional BBC recordings
- **Count**: 16,000+ sounds

### Freesound.org
- **URL**: https://freesound.org/
- **License**: Creative Commons (most require attribution)
- **Quality**: Varies (user-uploaded)
- **Count**: 500,000+ sounds

### Other Sources
- **Zapsplat**: https://www.zapsplat.com/ (Free with attribution)
- **Sonniss GDC**: https://sonniss.com/gameaudiogdc (Annual free bundles)

## Folder Structure

- `ambient/` - Background ambience (rain, wind, forest, city)
- `nature/` - Natural sounds (thunder, birds, water)
- `indoor/` - Indoor sounds (doors, footsteps, creaking)
- `action/` - Action sounds (crashes, impacts, explosions)
- `magic/` - Magical/fantasy effects
- `horror/` - Horror/scary sounds
- `urban/` - City/urban sounds
- `music/` - Background music tracks

## File Naming

Use descriptive names:
- `thunder_loud.mp3`
- `door_wooden_creak.mp3`
- `footsteps_slow_wood.mp3`
- `rain_heavy_ambience.mp3`

## After Downloading

Run this to index your library:
```bash
python -c "from src.sfx_manager import SFXManager; sfx = SFXManager(); sfx.auto_index_library()"
```
"""

    with open( readme_path, 'w' ) as f:
        f.write( readme_content )

    print( f"\n✓ Created { readme_path }" )
    print( f"\nSFX library ready at: { sfx_library.absolute() }" )


def main():
    parser = argparse.ArgumentParser( description='Download and setup SFX library' )
    parser.add_argument(
        'action',
        choices=[ 'setup', 'bbc-guide', 'freesound-guide', 'essential-list' ],
        help='Action to perform'
    )

    args = parser.parse_args()

    if args.action == 'setup':
        setup_library_folders()
    elif args.action == 'bbc-guide':
        download_bbc_sounds()
    elif args.action == 'freesound-guide':
        show_freesound_setup()
    elif args.action == 'essential-list':
        download_essential_pack()


if __name__ == '__main__':
    main()
