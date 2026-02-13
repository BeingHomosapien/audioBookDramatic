# Text-to-Audiobook Converter with Emotional Voices

A command-line tool to convert text files into audiobooks with emotional, natural-sounding voices using Google Cloud Text-to-Speech.

## Setup

1. **Install dependencies:**

First time only - activate the virtual environment manually:
```bash
source audioBook/bin/activate
```

Then install:
```bash
pip install -r requirements.txt
```

3. **Set up Google Cloud TTS** (for emotional voices):
   - See [docs/GOOGLE_CLOUD_SETUP.md](docs/GOOGLE_CLOUD_SETUP.md) for detailed instructions
   - Get $300 free credit + 1M characters/month free tier
   - Takes ~10 minutes to set up
   - For directory-specific credentials setup, see [docs/DIRENV_SETUP.md](docs/DIRENV_SETUP.md)

4. **Verify setup** (optional):
   ```bash
   python test_scripts/test_gcp.py
   ```

> **Note:** If you have direnv installed and configured (see [docs/DIRENV_SETUP.md](docs/DIRENV_SETUP.md)), the virtual environment and credentials will activate automatically when you `cd` into this directory. You won't need to manually run `source audioBook/bin/activate`.

## Usage

**Basic usage with Google Cloud TTS** (default, best quality):
```bash
python main.py input/sample.txt
# Output: output/sample_audiobook.mp3
```

**Test with emotional voice** (sample with SSML tags):
```bash
python main.py input/sample_emotional.txt --voice en-US-Neural2-D
# Output: output/sample_emotional_audiobook.mp3
```

**Generate with SFX and background music** (from annotated text):
```bash
# First annotate with AI
python annotate.py input/story.txt --sfx

# Then generate with SFX processing
python main.py input/story_annotated.txt --sfx --voice en-US-Neural2-D
# Output: output/story_annotated_audiobook.mp3 (clean speech)
#         output/story_annotated_audiobook_sfx.mp3 (with SFX and music)
```

**Choose a specific voice**:
```bash
python main.py input/sample.txt --voice en-US-Neural2-D  # Male, deep voice
python main.py input/sample.txt --voice en-US-Neural2-A  # Female, warm voice (default)
python main.py input/sample.txt --voice en-US-Neural2-I  # Male, friendly
python main.py input/sample.txt --voice en-US-Neural2-F  # Female, energetic
```

> Gender is automatically detected from the voice name - no need to specify it separately!

**Specify custom output file** (optional):
```bash
python main.py input/sample.txt -o output/my_custom_audiobook.mp3
# By default, output is: output/{input_filename}_audiobook.mp3
```

**Adjust speed**:
```bash
python main.py input/sample.txt --speed 1.5  # 1.5x speed
python main.py input/sample.txt --speed 0.8  # Slower, more dramatic
```

**Other TTS engines** (fallback options):
```bash
python main.py input/sample.txt --engine gtts     # Simple Google TTS (no emotions)
python main.py input/sample.txt --engine pyttsx3  # Offline engine (robotic)
```

## Adding Emotions and Sound Effects

### Option 1: Full AI Annotation (Recommended)

Let Google Gemini AI automatically add SSML emotion tags AND suggest sound effects:

```bash
# Annotate with emotions + SFX + background music
python annotate.py input/my_story.txt --sfx

# Convert to audiobook (markers will be stripped)
python main.py input/my_story_annotated.txt --voice en-US-Neural2-D
```

The AI will add:
- `<prosody>` tags for emotional voice changes
- `[SFX:effect_name]` markers for sound effects
- `[BGMUSIC:mood]` tags for scene-appropriate background music

See [docs/AI_ANNOTATION.md](docs/AI_ANNOTATION.md) for setup and usage.

### Option 2: Manual SSML Tags

You can also add emotions, pauses, and expression manually using SSML tags.

See [docs/EMOTION_GUIDE.md](docs/EMOTION_GUIDE.md) for detailed examples.

Quick example:
```xml
[BGMUSIC:dark_ambient]
<prosody rate="slow" pitch="low">
He spoke in a deep, menacing voice.
</prosody>
[SFX:thunder]
<break time="2s"/>
<emphasis level="strong">Then everything changed!</emphasis>
```

### Sound Effects Library

Add cinematic sound effects and background music to your audiobooks:

```bash
# Download sounds from free sources (BBC, Freesound.org)
# Then let Gemini AI select the best match for each tag

python test_scripts/test_sfx_matching.py  # Test file matching
```

**AI automatically matches tags to files:**
- `[SFX:thunder]` → Gemini picks "thunder_loud.mp3" from your library
- `[BGMUSIC:dark_ambient]` → Gemini selects best ambient music file

See [docs/SFX_GUIDE.md](docs/SFX_GUIDE.md) for complete setup and usage.

## Features

- **AI-Powered Annotation** - Automatically add SSML emotion tags using Google Gemini
- **Sound Effects (SFX)** - Add cinematic sound effects and background music
- **AI File Matching** - Gemini intelligently selects the best sound file for each SFX tag
- **Background Music** - Scene-appropriate ambient music with AI recommendations
- **Emotional voices** using Google Cloud Neural2 TTS
- **SSML support** for adding emotions, pauses, emphasis, pitch, and speed changes
- Multiple high-quality voice options (male, female, different accents)
- Adjustable speech speed and pitch
- MP3 output optimized for audiobook listening
- Fallback engines (gTTS, pyttsx3) for testing without API setup

## Documentation

Detailed guides available in the `docs/` folder:

- **[Quick Start Guide](docs/QUICKSTART.md)** - Get up and running in 4 easy steps
- **[AI Annotation Guide](docs/AI_ANNOTATION.md)** - Use Google Gemini to automatically add emotion tags
- **[Sound Effects Guide](docs/SFX_GUIDE.md)** - Add cinematic sound effects and music with AI file matching
- **[Google Cloud Setup](docs/GOOGLE_CLOUD_SETUP.md)** - Complete guide to setting up Google Cloud TTS
- **[Emotion Guide](docs/EMOTION_GUIDE.md)** - How to add emotions, pauses, and expression with SSML
- **[Directory-Specific Credentials](docs/DIRENV_SETUP.md)** - Set up automatic credential switching with direnv

## Testing

Test scripts available in the `test_scripts/` folder:

- **test_gcp.py** - Verify Google Cloud TTS API connection
- **test_which_creds.py** - Check which credentials are being used

See [test_scripts/README.md](test_scripts/README.md) for usage details.

## Next Steps

Potential enhancements:
- Chapter detection and separate audio files per chapter
- Support for PDF, EPUB, DOCX input formats
- Multiple voice/accent options
- Pause detection for better pacing
- Batch processing multiple files
- Web interface
- Progress bar for long texts
