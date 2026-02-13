# Sound Effects (SFX) Guide

Add cinematic sound effects and background music to your audiobooks!

## Features

- **Background music** - Continuous ambient music throughout
- **AI-powered SFX detection** - Gemini automatically suggests sound effects
- **Manual SFX markers** - Precise control with [SFX:effect_name] tags
- **Audio ducking** - Automatically lower speech when SFX plays
- **Free SFX library** - Integration with BBC, Freesound.org, and more

## Quick Start

### 1. Set Up SFX Library

Initialize your sound effects library:

```bash
python -c "from src.sfx_manager import SFXManager; sfx = SFXManager(); sfx.setup_default_library()"
```

This creates `sfx_library/` with organized folders and a guide for downloading free sounds.

### 2. Download Free Sound Effects

**Recommended sources:**

- **BBC Sound Effects** - https://sound-effects.bbcrewind.co.uk/
  - Free, no attribution required
  - High quality professional sounds

- **Freesound.org** - https://freesound.org/
  - Huge library, Creative Commons
  - Requires free account

Download sounds and save them in the appropriate category:

```
sfx_library/
├── ambient/     # Rain, wind, forest
├── nature/      # Thunder, birds
├── indoor/      # Doors, footsteps
├── action/      # Crashes, impacts
├── horror/      # Scary sounds
└── music/       # Background music
```

### 3. Auto-Index Your Library

After downloading sounds:

```bash
python -c "from src.sfx_manager import SFXManager; sfx = SFXManager(); sfx.auto_index_library()"
```

This automatically catalogs all your sound effects.

### 4. AI-Powered File Matching

The system uses **Gemini AI** to intelligently match SFX tags to your downloaded files!

**How it works:**
- When you use tags like `[SFX:thunder]` or `[BGMUSIC:dark_ambient]`
- Gemini looks at ALL files in the relevant category folder
- It selects the best match based on:
  - Semantic meaning ( "thunder" matches "thunderclap", "thunder_loud", etc. )
  - Quality indicators ( "heavy", "light", "loud", "soft" )
  - Mood/atmosphere for music files

**Example:**
```
[SFX:thunder] -> Gemini selects "thunder_loud.mp3" from:
  - thunder_loud.mp3
  - thunder_distant.mp3
  - lightning_strike.mp3

[BGMUSIC:dark_ambient] -> Gemini selects "dark_orchestral_ambient.mp3" from:
  - dark_orchestral_ambient.mp3
  - peaceful_piano.mp3
  - epic_adventure.mp3
```

**Test file matching:**
```bash
python test_scripts/test_sfx_matching.py
```

This shows how Gemini maps each tag to your actual files.

## Usage

### Option 1: AI-Powered SFX (Easiest)

Let Gemini automatically detect and add SFX markers:

```bash
# Annotate with SFX detection
python annotate.py input/my_story.txt --sfx

# Generate audiobook with SFX
python generate_audiobook.py input/my_story_annotated.txt \
    --voice en-US-Neural2-D \
    --background-music sfx_library/music/ambient_orchestral.mp3
```

The AI will add markers like:
```
[SFX:thunder]
<prosody rate="slow" pitch="low">
The storm raged outside.
</prosody>
[SFX:rain]
```

### Option 2: Manual SFX Markers

Add SFX markers manually in your text:

```
Chapter One

[SFX:thunder]
It was a dark and stormy night.

[SFX:door_open]
Sarah pushed open the creaking door.
[SFX:door_close]
```

Then generate:

```bash
python main.py input/my_story.txt --voice en-US-Neural2-D
python -c "from src.audio_mixer import AudioMixer; # Add SFX manually"
```

### Option 3: Background Music Only

Just add ambient background music:

```python
from src.audio_mixer import AudioMixer

mixer = AudioMixer()
mixer.add_background_music(
    speech_path="output/audiobook.mp3",
    music_path="sfx_library/music/ambient.mp3",
    output_path="output/audiobook_with_music.mp3",
    music_volume=-20  # Quiet background
)
```

## Available SFX Types

### Ambient (Background)
- `ambient_rain` - Gentle rain
- `ambient_forest` - Forest ambience
- `ambient_wind` - Wind sounds
- `ambient_city` - Urban background

### Nature
- `thunder` - Thunder clap
- `rain` - Rain sounds
- `wind` - Wind gust
- `birds` - Bird chirping

### Indoor
- `door_open` - Door opening
- `door_close` - Door closing
- `footsteps` - Walking sounds
- `creaking` - Floor/wood creaking

### Action
- `crash` - Impact/crash
- `explosion` - Explosion
- `impact` - Heavy impact

### Horror
- `heartbeat` - Heartbeat
- `scream` - Scream
- `whisper` - Eerie whisper

## Advanced Features

### Audio Ducking

Automatically lower speech volume when SFX plays:

```python
from src.audio_mixer import AudioMixer

mixer = AudioMixer()
mixer.duck_audio(
    speech_path="output/audiobook.mp3",
    sfx_path="sfx_library/action/thunder.mp3",
    output_path="output/final.mp3",
    position_ms=5000,      # Play at 5 seconds
    duck_volume=-15,       # Lower speech by 15dB
    duck_duration_ms=2000  # Duck for 2 seconds
)
```

### Multiple Effects

Layer multiple SFX and background music:

```python
from src.audio_mixer import AudioMixer

mixer = AudioMixer()

# List of (sfx_path, position_ms, volume)
sfx_list = [
    ( "sfx_library/nature/thunder.mp3", 2000, -10 ),
    ( "sfx_library/indoor/door_open.mp3", 8000, -12 ),
    ( "sfx_library/indoor/footsteps.mp3", 10000, -15 )
]

mixer.add_multiple_effects(
    speech_path="output/audiobook.mp3",
    sfx_list=sfx_list,
    background_music="sfx_library/music/ambient.mp3",
    output_path="output/final_mix.mp3",
    music_volume=-22
)
```

## Tips

### Volume Levels

- **Background music**: -25 to -30 dB (very quiet, barely noticeable)
- **Ambient SFX**: -22 to -25 dB (extremely subtle)
- **General SFX**: -20 to -22 dB (subtle but present)
- **Impactful SFX**: -15 to -18 dB (noticeable)
- **Dramatic SFX**: -10 to -15 dB (prominent)

**Note:** The default settings use very conservative volumes (-24 dB for music, -28 dB base for SFX) to ensure speech clarity.

**SFX Volume Envelope:**
- Each SFX has a volume swell effect (attack-decay envelope)
- Quick rise with +3dB boost (300ms) for clear indication of change
- Gradual fall to base volume (500ms) for smooth blending
- This makes SFX transitions more noticeable and professional

**Background Music:**
- Automatically fades in/out smoothly (4s)
- Final mix has 1s fade-in and 3s fade-out for smooth start/finish

### Timing

- Add pauses before/after dramatic SFX with `<break time="1s"/>`
- Use audio ducking for loud SFX to keep speech intelligible
- Background music should loop seamlessly
- Final mix automatically fades in (1s) and fades out (3s) for smooth start/finish

### SFX Volume Envelope

Each sound effect uses an attack-decay envelope for clear, professional transitions:

```
Volume
  │
+3dB   ╱╲
  │   ╱  ╲___________
  │  ╱              ╲
-28dB─────────────────╲____
  │
  └─────────────────────> Time
     ↑     ↑           ↑
   Start  Peak      Decay
   (0ms) (300ms)   (800ms)
```

This creates a noticeable "swell" that:
- Makes SFX changes clearly audible
- Adds professional dynamics
- Prevents harsh starts/stops
- Helps SFX stand out without overpowering speech

### Finding Good SFX

**For audiobooks, prioritize:**
- Clear, high-quality recordings
- Appropriate length (not too long)
- Realistic sounds
- Files without echo/reverb (add your own if needed)

### File Organization

Use descriptive filenames:
- `thunder_loud.mp3` vs `thunder_distant.mp3`
- `door_wooden_creak.mp3` vs `door_metal_slam.mp3`
- `footsteps_slow_wood.mp3` vs `footsteps_running_gravel.mp3`

## Troubleshooting

**"SFX file not found"**
- Run `sfx.auto_index_library()` to index new files
- Check filename matches the SFX marker

**SFX too loud/quiet**
- Adjust the volume parameter (negative dB values)
- Typical range: -25 (very quiet) to -5 (loud)

**Background music loops awkwardly**
- Use seamless loop tracks
- Or fade out at the end of the audiobook

**Speech gets drowned out**
- Lower SFX volume
- Use audio ducking for loud effects
- Increase speech volume before mixing

## Example Workflow

Complete example from start to finish:

```bash
# 1. Setup SFX library (one time)
python -c "from src.sfx_manager import SFXManager; sfx = SFXManager(); sfx.setup_default_library()"

# 2. Download sounds to sfx_library/ folders
# (manually download from BBC, Freesound, etc.)

# 3. Index your library
python -c "from src.sfx_manager import SFXManager; sfx = SFXManager(); sfx.auto_index_library()"

# 4. Annotate your text with AI SFX detection
python annotate.py input/horror_story.txt --sfx

# 5. Generate audiobook with SFX
python main.py input/horror_story_annotated.txt --sfx --voice en-US-Neural2-D
# Output: output/horror_story_annotated_audiobook.mp3 (clean speech)
#         output/horror_story_annotated_audiobook_sfx.mp3 (with SFX and music!)

# 6. Listen to your cinematic audiobook!
```

## Free Music Sources

**Background music for audiobooks:**

- **Free Music Archive** - https://freemusicarchive.org/
- **Incompetech** - https://incompetech.com/music/
  - Royalty-free with attribution
- **YouTube Audio Library** - https://studio.youtube.com/
  - Free downloads for creators
- **Bensound** - https://www.bensound.com/
  - Free with attribution

**Genres good for audiobooks:**
- Ambient / Atmospheric
- Piano / Minimal
- Orchestral / Cinematic (quiet passages)
- Dark Ambient (horror/thriller)
