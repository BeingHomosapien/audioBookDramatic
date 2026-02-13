# Quick Start Guide

## Step 1: Install Dependencies

```bash
source audioBook/bin/activate
pip install -r requirements.txt
```

## Step 2: Set Up Google Cloud TTS

Follow the detailed guide in [GOOGLE_CLOUD_SETUP.md](GOOGLE_CLOUD_SETUP.md)

**Quick version:**
1. Create Google Cloud account (get $300 free credit)
2. Enable Text-to-Speech API
3. Create service account and download JSON key
4. Set environment variable:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your-credentials.json"
   ```

## Step 3: Test with Sample Files

**Test without emotions** (simple text):
```bash
python main.py input/sample.txt
# Output: output/sample_audiobook.mp3
```

**Test with emotions** (SSML enhanced):
```bash
python main.py input/sample_emotional.txt --voice en-US-Neural2-D
# Output: output/sample_emotional_audiobook.mp3
```

## Step 4: Create Your Own Audiobook

1. Create a text file or copy your book content
2. Add SSML emotion tags (see [EMOTION_GUIDE.md](EMOTION_GUIDE.md))
3. Run the converter:
   ```bash
   python main.py your_book.txt --voice en-US-Neural2-A
   # Output: output/your_book_audiobook.mp3
   ```

## Recommended Voices

- **Male, deep/authoritative**: `en-US-Neural2-D`
- **Male, friendly**: `en-US-Neural2-I`
- **Female, warm**: `en-US-Neural2-A`
- **Female, expressive**: `en-US-Neural2-C`
- **Female, energetic**: `en-US-Neural2-F`

## Common Issues

**"Could not determine credentials"**
- Make sure `GOOGLE_APPLICATION_CREDENTIALS` is set
- Restart your terminal after setting the environment variable

**Want to test without Google Cloud setup?**
Use the simple engines:
```bash
python main.py input/sample.txt --engine gtts     # Basic Google TTS
python main.py input/sample.txt --engine pyttsx3  # Offline (robotic)
```

## Bonus: Add Sound Effects and Music (Optional)

Want cinematic audiobooks with SFX and background music?

**Step 1: Set up Gemini API**
```bash
export GEMINI_API_KEY='your-gemini-api-key'
```

**Step 2: Annotate with AI** (adds SFX and music tags):
```bash
python annotate.py input/your_story.txt --sfx
```

**Step 3: Download sound effects** to `sfx_library/` folders
- See [SFX_GUIDE.md](SFX_GUIDE.md) for free sources

**Step 4: Generate with SFX**:
```bash
python main.py input/your_story_annotated.txt --sfx --voice en-US-Neural2-D
# Output: output/your_story_annotated_audiobook.mp3 (clean speech)
#         output/your_story_annotated_audiobook_sfx.mp3 (with SFX and music!)
```

The `--sfx` flag:
- Calculates when to play each sound effect
- Uses AI to match tags to your downloaded files
- Mixes speech, SFX, and background music together

## Next Steps

- Read [EMOTION_GUIDE.md](EMOTION_GUIDE.md) to learn SSML emotion tags
- Read [SFX_GUIDE.md](SFX_GUIDE.md) to add cinematic sound effects
- Experiment with different voices and speeds
- Create your own dramatic audiobook!
