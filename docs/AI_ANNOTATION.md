# AI-Powered Text Annotation

Automatically add SSML emotion tags to your text using Google Gemini AI.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get a Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 3. Set Your API Key

**Option 1: Environment Variable (Recommended)**
```bash
export GEMINI_API_KEY='your-api-key-here'
```

Add to your `~/.zshrc` for persistence:
```bash
echo 'export GEMINI_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

**Option 2: Pass as Argument**
```bash
python annotate.py input.txt --api-key your-api-key-here
```

## Usage

### Basic Usage

Annotate a plain text file:
```bash
python annotate.py input/sample.txt
```

This creates `input/sample_annotated.txt` with SSML tags added.

### Specify Output File

```bash
python annotate.py input/my_story.txt -o input/my_story_emotional.txt
```

### Complete Workflow

1. **Annotate** your plain text:
   ```bash
   python annotate.py input/my_book.txt
   ```

2. **Convert** to audiobook:
   ```bash
   python main.py input/my_book_annotated.txt --voice en-US-Neural2-D
   ```

3. **Listen** to your audiobook:
   ```
   output/audiobook.mp3
   ```

## What the AI Does

The Gemini AI analyzes your text and automatically adds:

- **Pauses** (`<break time="2s"/>`) - Between paragraphs, for dramatic effect
- **Emphasis** (`<emphasis level="strong">`) - On important words
- **Speed changes** (`<prosody rate="slow">`) - For mood and pacing
- **Pitch changes** (`<prosody pitch="low">`) - For different emotions
- **Volume changes** (`<prosody volume="soft">`) - For whispers, shouts

### Example

**Input:**
```
Chapter One

It was a dark and stormy night. Thunder rolled across the valley.

"Is anyone there?" she whispered.
```

**Output:**
```xml
<emphasis level="strong">Chapter One</emphasis>

<break time="1s"/>

<prosody rate="slow" pitch="low">
It was a dark and stormy night.
</prosody>
Thunder rolled across the valley.

<break time="2s"/>

<prosody volume="soft" pitch="high" rate="slow">
"Is anyone there?"
</prosody>
she whispered.
```

## Tips

1. **Review the output** - The AI does a good job, but you might want to adjust some tags
2. **Use with Neural voices** - Emotional tags work best with Google Neural2 voices
3. **Test with samples** - Try annotating a small section first to see the style
4. **Iterate** - You can re-annotate or manually tweak the SSML tags

## Pricing

Google Gemini API pricing (as of 2026):
- **Free tier**: 60 requests per minute
- **Pay-as-you-go**: Very affordable for text generation

For typical audiobook chapters, annotation costs are minimal.

## Troubleshooting

**"Gemini API key required"**
- Make sure you've set `GEMINI_API_KEY` environment variable
- Or pass `--api-key` flag

**"API key not valid"**
- Check your API key is correct
- Make sure you've enabled the Generative Language API in Google Cloud Console

**"Model not found" error**
- List available models for your API key:
  ```bash
  curl "https://generativelanguage.googleapis.com/v1beta/models?key=YOUR_GEMINI_API_KEY"
  ```
- Update the model name in `src/text_annotator.py` if needed
- Common models: `gemini-1.5-flash`, `gemini-1.5-pro`, `gemini-pro`

**Output seems over-annotated**
- You can manually edit the annotated file
- Or provide feedback and re-run on a section

**Want different annotation style**
- Edit the prompt in `src/text_annotator.py` to customize the AI's behavior
