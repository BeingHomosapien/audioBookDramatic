"""
Sound Effects Manager
Manages downloading and organizing sound effects from free libraries
"""
import os
import json
from pathlib import Path
from google import genai
from google.genai import types


class SFXManager:
    def __init__( self, sfx_library_path="sfx_library", api_key=None ):
        """
        Initialize SFX manager

        Args:
            sfx_library_path: Directory to store downloaded SFX
            api_key: Gemini API key for smart file matching
        """
        self.library_path = Path( sfx_library_path )
        self.library_path.mkdir( exist_ok=True )

        # Create category subdirectories
        self.categories = [
            'ambient',      # Background sounds (rain, wind, forest)
            'nature',       # Thunder, rain, birds
            'indoor',       # Doors, footsteps, creaking
            'action',       # Crashes, impacts, explosions
            'magic',        # Magical effects
            'horror',       # Scary sounds
            'urban',        # Cars, city sounds
            'music'         # Background music tracks
        ]

        for category in self.categories:
            ( self.library_path / category ).mkdir( exist_ok=True )

        # Load SFX index
        self.index_file = self.library_path / "sfx_index.json"
        self.index = self._load_index()

        # Initialize Gemini client for smart matching
        self.api_key = api_key or os.environ.get( 'GEMINI_API_KEY' )
        if self.api_key:
            self.client = genai.Client( api_key=self.api_key )
            self.model_name = 'gemini-2.5-flash'
        else:
            self.client = None

    def _load_index( self ):
        """Load the SFX index file"""
        if self.index_file.exists():
            with open( self.index_file, 'r' ) as f:
                return json.load( f )
        return { }

    def _save_index( self ):
        """Save the SFX index file"""
        with open( self.index_file, 'w' ) as f:
            json.dump( self.index, f, indent=2 )

    def register_sfx( self, name, file_path, category='ambient', tags=None ):
        """
        Register a sound effect in the library

        Args:
            name: Name/description of the SFX
            file_path: Path to the SFX file
            category: Category (ambient, nature, etc.)
            tags: List of search tags
        """
        sfx_id = name.lower().replace( ' ', '_' )

        self.index[ sfx_id ] = {
            'name': name,
            'file': str( file_path ),
            'category': category,
            'tags': tags or [ ]
        }

        self._save_index()
        print( f"✓ Registered SFX: { name }" )

    def find_sfx( self, query ):
        """
        Find sound effects by name or tag

        Args:
            query: Search query (name or tag)

        Returns:
            List of matching SFX
        """
        query_lower = query.lower()
        matches = [ ]

        for sfx_id, sfx_data in self.index.items():
            if ( query_lower in sfx_data[ 'name' ].lower() or
                 query_lower in sfx_data.get( 'tags', [ ] ) or
                 query_lower == sfx_data[ 'category' ] ):
                matches.append( {
                    'id': sfx_id,
                    **sfx_data
                } )

        return matches

    def get_sfx_path( self, sfx_id ):
        """
        Get the file path for a specific SFX

        Args:
            sfx_id: SFX identifier

        Returns:
            Path to SFX file or None if not found
        """
        sfx_data = self.index.get( sfx_id )
        if sfx_data:
            return sfx_data[ 'file' ]
        return None

    def list_all_sfx( self ):
        """List all registered sound effects"""
        return self.index

    def setup_default_library( self ):
        """
        Set up default SFX library with instructions for downloading free sounds

        This creates a guide for users to populate their SFX library
        """
        readme_path = self.library_path / "README.md"

        readme_content = """# Sound Effects Library

This directory stores your audiobook sound effects.

## Free SFX Sources

### Recommended Free Libraries

1. **BBC Sound Effects** (Free, no attribution required)
   - https://sound-effects.bbcrewind.co.uk/
   - Download: Search and download directly

2. **Freesound.org** (Free, Creative Commons)
   - https://freesound.org/
   - Requires account (free)
   - Most sounds require attribution

3. **Zapsplat** (Free tier available)
   - https://www.zapsplat.com/
   - Free with attribution

4. **Sonniss Game Audio** (Free packs)
   - https://sonniss.com/gameaudiogdc
   - Yearly free game audio bundles

## Directory Structure

```
sfx_library/
├── ambient/     # Background ambience (rain, wind, forest)
├── nature/      # Natural sounds (thunder, birds, water)
├── indoor/      # Indoor sounds (doors, footsteps, creaking)
├── action/      # Action sounds (crashes, impacts)
├── magic/       # Magical/fantasy effects
├── horror/      # Horror/scary sounds
├── urban/       # City/urban sounds
└── music/       # Background music tracks
```

## Adding Your Own SFX

1. Download sound effects from free libraries above
2. Save them in the appropriate category folder
3. Use descriptive filenames like `thunder_loud.mp3` or `door_creak.wav`
4. The system will automatically index them

## File Formats

Supported: MP3, WAV, OGG, FLAC
Recommended: MP3 (smaller file size, good quality)

## Example SFX to Download

**For dramatic audiobooks:**
- Thunder/lightning (nature/)
- Rain ambience (ambient/)
- Footsteps (indoor/)
- Door opening/closing (indoor/)
- Wind (ambient/)
- Creaking (indoor/)
- Heartbeat (horror/)
- Forest ambience (ambient/)

**For background music:**
- Orchestral ambience
- Piano pieces
- Atmospheric soundscapes
"""

        with open( readme_path, 'w' ) as f:
            f.write( readme_content )

        print( f"✓ SFX library setup complete: { self.library_path }" )
        print( f"  See { readme_path } for downloading free sound effects" )

    def auto_index_library( self ):
        """
        Automatically index all audio files in the library folders
        """
        audio_extensions = [ '.mp3', '.wav', '.ogg', '.flac', '.m4a' ]
        indexed_count = 0

        for category in self.categories:
            category_path = self.library_path / category

            if category_path.exists():
                for file_path in category_path.iterdir():
                    if file_path.suffix.lower() in audio_extensions:
                        # Create SFX ID from filename
                        sfx_id = file_path.stem.lower().replace( ' ', '_' )

                        # Skip if already indexed
                        if sfx_id in self.index:
                            continue

                        # Register the SFX
                        tags = sfx_id.split( '_' )
                        self.register_sfx(
                            name=file_path.stem,
                            file_path=str( file_path ),
                            category=category,
                            tags=tags
                        )
                        indexed_count += 1

        if indexed_count > 0:
            print( f"✓ Indexed { indexed_count } new sound effects" )
        else:
            print( "  No new sound effects found" )

        return indexed_count

    def _get_files_in_category( self, category ):
        """
        Get all audio files in a category

        Args:
            category: Category name (e.g., 'nature', 'music')

        Returns:
            List of file paths
        """
        audio_extensions = [ '.mp3', '.wav', '.ogg', '.flac', '.m4a' ]
        category_path = self.library_path / category
        files = [ ]

        if category_path.exists():
            for file_path in category_path.iterdir():
                if file_path.suffix.lower() in audio_extensions:
                    files.append( file_path )

        return files

    def select_best_file_with_ai( self, tag_name, category, files ):
        """
        Use Gemini AI to select the best matching file for a tag

        Args:
            tag_name: Tag name from [SFX:tag_name] or [BGMUSIC:tag_name]
            category: Category to search in
            files: List of file paths to choose from

        Returns:
            Best matching file path or None
        """
        if not self.client:
            print( "  Warning: Gemini API not available, using first file" )
            return files[ 0 ] if files else None

        if not files:
            return None

        # Create list of filenames for Gemini
        filenames = [ f.stem for f in files ]

        prompt = f"""You are an expert sound designer selecting the best sound effect file for an audiobook.

**Tag requested:** "{ tag_name }"
**Category:** { category }

**Available files:**
{ chr( 10 ).join( f"{ i + 1 }. { name }" for i, name in enumerate( filenames ) ) }

**Task:** Analyze ALL { len( filenames ) } files above carefully. Select the SINGLE best matching file for the tag "{ tag_name }".

**Selection criteria (in order of importance):**

1. **Exact or close semantic match**
   - Direct matches: "thunder" → "thunder", "thunderclap", "thunder_loud"
   - Synonyms: "footsteps" → "walking", "steps", "footfalls"
   - Variants: "rain" → "rain_light", "rain_heavy", "rainfall", "raindrops"

2. **Contextual appropriateness**
   - For SFX tags: Choose medium intensity unless tag specifies (e.g., "thunder" → prefer "thunder" over "thunder_distant")
   - For music tags: Match mood/atmosphere (e.g., "dark_ambient" → "dark", "ominous", "ambient" keywords)
   - Avoid overly specific variants unless tag explicitly asks for them

3. **Quality indicators in filename**
   - Prefer files without quality modifiers if tag doesn't specify
   - If choosing between variants, prefer: medium > loud > soft, normal > heavy > light

4. **Filename clarity**
   - Prefer clear, descriptive names over vague ones
   - Avoid files with numbers/version suffixes unless they're the only match

**Important:**
- Look at EVERY filename in the list
- Match based on semantic meaning, not just string similarity
- If no perfect match exists, choose the closest semantic equivalent
- For ambiguous cases, prefer simpler/more generic files

Return ONLY the number (1-{ len( filenames ) }) of the best match. No explanation, just the number."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            # Parse response to get file number
            result = response.text.strip()
            file_num = int( result ) - 1

            if 0 <= file_num < len( files ):
                return files[ file_num ]
            else:
                print( f"  Warning: AI returned invalid file number, using first file" )
                return files[ 0 ]

        except Exception as e:
            print( f"  Warning: AI selection failed ({ e }), using first file" )
            return files[ 0 ] if files else None

    def match_sfx_tag( self, tag_name ):
        """
        Match an SFX tag to the best sound file using AI

        Args:
            tag_name: Tag name from [SFX:tag_name] marker

        Returns:
            File path to best matching SFX or None if not found
        """
        # Search in relevant categories (exclude music)
        search_categories = [ 'nature', 'indoor', 'ambient', 'action', 'horror', 'magic', 'urban' ]

        # Gather ALL files from ALL categories
        all_files = [ ]
        for category in search_categories:
            files = self._get_files_in_category( category )
            for f in files:
                all_files.append( ( f, category ) )

        if not all_files:
            print( f"  [SFX:{ tag_name }] -> NOT FOUND in library" )
            return None

        # Let AI select from ALL available files across all categories
        best_file = self._select_best_from_all_categories( tag_name, all_files )

        if best_file:
            # Find which category this file is in
            for f, cat in all_files:
                if f == best_file:
                    print( f"  [SFX:{ tag_name }] -> { best_file.name } ({ cat })" )
                    break
            return str( best_file )

        print( f"  [SFX:{ tag_name }] -> NOT FOUND in library" )
        return None

    def _select_best_from_all_categories( self, tag_name, files_with_categories ):
        """
        Select best file from multiple categories

        Args:
            tag_name: Tag name
            files_with_categories: List of tuples ( file_path, category )

        Returns:
            Best matching file path or None
        """
        if not self.client:
            print( "  Warning: Gemini API not available, using first file" )
            return files_with_categories[ 0 ][ 0 ] if files_with_categories else None

        # Create formatted list with categories
        file_list = [ ]
        for i, ( f, cat ) in enumerate( files_with_categories ):
            file_list.append( f"{ i + 1 }. [{ cat }] { f.stem }" )

        prompt = f"""You are selecting the best sound file for an audiobook sound effect.

**Tag requested:** "{ tag_name }"

**Available files:**
{ chr( 10 ).join( file_list ) }

**Task:** Look at ALL { len( files_with_categories ) } filenames above. Select the SINGLE best match for "{ tag_name }".

**CRITICAL RULES:**

1. **IGNORE the category labels [nature], [indoor], etc. - they may be wrong!**
   Files can be in any category regardless of their name.

2. **Match ONLY based on the filename itself:**
   - Exact match: "heartbeat" tag → "heartbeat.mp3" (BEST)
   - Close match: "thunder" tag → "thunder_loud.mp3" or "thunderclap.mp3"
   - Synonym match: "footsteps" tag → "walking.mp3" or "steps.mp3"
   - Variant match: "rain" tag → "rain_heavy.mp3" or "rainfall.mp3"

3. **Prioritize exact/close matches over everything else:**
   - If filename contains the exact tag word, that's likely the best match
   - Example: "heartbeat" tag → file "heartbeat.mp3" beats ANY other file

4. **For files with modifiers (loud/soft/heavy/light):**
   - If tag doesn't specify, prefer simpler names or medium variants
   - "thunder" → prefer "thunder.mp3" over "thunder_distant.mp3"

5. **Semantic understanding:**
   - "door_creak" → matches "creak", "creaking", "door_wooden_creak"
   - "footsteps" → matches "walking", "steps", "footfalls"
   - But always prefer direct matches first!

**Process:**
1. Scan ALL filenames for exact word matches with the tag
2. If found, select that one (ignore category!)
3. If not found, look for close semantic matches
4. If multiple good matches, prefer simpler/clearer names

Return ONLY the number (1-{ len( files_with_categories ) }) of the best match. Just the number, nothing else."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            # Parse response to get file number
            result = response.text.strip()
            file_num = int( result ) - 1

            if 0 <= file_num < len( files_with_categories ):
                return files_with_categories[ file_num ][ 0 ]
            else:
                print( f"  Warning: AI returned invalid file number, using first file" )
                return files_with_categories[ 0 ][ 0 ]

        except Exception as e:
            print( f"  Warning: AI selection failed ({ e }), using first file" )
            return files_with_categories[ 0 ][ 0 ] if files_with_categories else None

    def match_bgmusic_tag( self, tag_name ):
        """
        Match a background music tag to the best music file using AI

        Args:
            tag_name: Tag name from [BGMUSIC:tag_name] marker

        Returns:
            File path to best matching music file or None if not found
        """
        # Handle special 'none' tag
        if tag_name.lower() == 'none':
            print( f"  [BGMUSIC:none] -> No background music" )
            return None

        # Search in music category only
        files = self._get_files_in_category( 'music' )

        if not files:
            print( f"  [BGMUSIC:{ tag_name }] -> NOT FOUND (no files in sfx_library/music/)" )
            return None

        # Use AI to select best match
        best_file = self._select_best_music_file( tag_name, files )
        if best_file:
            print( f"  [BGMUSIC:{ tag_name }] -> { best_file.name }" )
            return str( best_file )

        print( f"  [BGMUSIC:{ tag_name }] -> NOT FOUND in library" )
        return None

    def _select_best_music_file( self, tag_name, files ):
        """
        Select best music file using AI with filename-focused matching

        Args:
            tag_name: Tag name
            files: List of file paths in music category

        Returns:
            Best matching file path or None
        """
        if not self.client:
            print( "  Warning: Gemini API not available, using first file" )
            return files[ 0 ] if files else None

        # Create list of filenames for Gemini
        filenames = [ f.stem for f in files ]

        prompt = f"""You are selecting the best background music file for an audiobook.

**Tag requested:** "{ tag_name }"

**Available music files:**
{ chr( 10 ).join( f"{ i + 1 }. { name }" for i, name in enumerate( filenames ) ) }

**Task:** Look at ALL { len( filenames ) } filenames above. Select the SINGLE best match for "{ tag_name }".

**Selection criteria:**

1. **Exact or semantic filename match:**
   - "dark_ambient" → "dark_ambient", "dark_orchestral_ambient", "ambient_dark"
   - "orchestral_tense" → "tense_orchestral", "orchestral_tension", "dramatic_orchestral"
   - "piano_peaceful" → "peaceful_piano", "calm_piano", "piano_calm"

2. **Mood/atmosphere keywords:**
   - Dark/ominous: "dark", "ominous", "haunting", "sinister"
   - Tense/dramatic: "tense", "dramatic", "suspense", "intense"
   - Peaceful/calm: "peaceful", "calm", "serene", "gentle"
   - Action: "action", "intense", "epic", "fast"

3. **Instrument/style matching:**
   - "piano_melancholic" → prefer files with "piano"
   - "orchestral_tense" → prefer files with "orchestral" or "orchestra"
   - "ambient_nature" → prefer "ambient" + nature-related words

4. **Prioritize exact matches:**
   - If filename contains the exact tag words, that's the best match
   - Otherwise, find closest semantic/mood match

**Process:**
1. Look for exact word matches in filenames
2. If not found, match based on mood/atmosphere
3. Prefer simpler, clearer names

Return ONLY the number (1-{ len( filenames ) }) of the best match. Just the number, nothing else."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )

            # Parse response to get file number
            result = response.text.strip()
            file_num = int( result ) - 1

            if 0 <= file_num < len( files ):
                return files[ file_num ]
            else:
                print( f"  Warning: AI returned invalid file number, using first file" )
                return files[ 0 ]

        except Exception as e:
            print( f"  Warning: AI selection failed ({ e }), using first file" )
            return files[ 0 ] if files else None
