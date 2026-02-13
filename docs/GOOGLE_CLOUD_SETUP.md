# Google Cloud Text-to-Speech Setup Guide

## Step 1: Create a Google Cloud Account

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Sign up for a free account (get $300 free credit)
3. Create a new project or select an existing one

## Step 2: Enable the Text-to-Speech API

1. In the Google Cloud Console, go to **APIs & Services > Library**
2. Search for "Cloud Text-to-Speech API"
3. Click **Enable**

## Step 3: Create Service Account Credentials

1. Go to **APIs & Services > Credentials**
2. Click **Create Credentials > Service Account**
3. Fill in the service account details:
   - Name: `audiobook-tts` (or any name you prefer)
   - Click **Create and Continue**
4. Grant role: **Project > Editor** or **Cloud Text-to-Speech > Cloud Text-to-Speech User**
5. Click **Done**

## Step 4: Download the Credentials JSON File

1. In the **Credentials** page, find your service account
2. Click on the service account email
3. Go to **Keys** tab
4. Click **Add Key > Create new key**
5. Choose **JSON** format
6. Click **Create** - this will download a JSON file

## Step 5: Set Up the Credentials on Your Mac

1. Move the downloaded JSON file to a secure location:
   ```bash
   mkdir -p ~/.config/gcloud
   mv ~/Downloads/your-project-*.json ~/.config/gcloud/audiobook-credentials.json
   ```

2. Set the environment variable (add this to your `~/.zshrc` or `~/.bash_profile`):
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="$HOME/.config/gcloud/audiobook-credentials.json"
   ```

3. Reload your shell configuration:
   ```bash
   source ~/.zshrc  # or source ~/.bash_profile
   ```

## Step 6: Verify Setup

Activate your virtual environment and test:
```bash
source audioBook/bin/activate
python -c "from google.cloud import texttospeech; client = texttospeech.TextToSpeechClient(); print('✓ Google Cloud TTS is ready!')"
```

## Free Tier Limits

- **First 1 million characters per month**: FREE (Standard voices)
- **First 1 million characters per month**: FREE (WaveNet/Neural2 voices)
- After that: $4 per 1 million characters (Standard) or $16 per 1 million characters (Neural2)

## Available Neural2 Voices for Audiobooks

Best voices for audiobooks (en-US):

**Male Voices:**
- `en-US-Neural2-D`: Deep and authoritative
- `en-US-Neural2-I`: Friendly
- `en-US-Neural2-J`: Versatile

**Female Voices:**
- `en-US-Neural2-A`: Warm and clear (default)
- `en-US-Neural2-C`: Expressive
- `en-US-Neural2-E`: Professional
- `en-US-Neural2-F`: Young and energetic
- `en-US-Neural2-G`: Calm
- `en-US-Neural2-H`: Mature

**Note:** Gender is automatically detected from the voice name. No need to specify gender separately.

Use with:
```bash
python main.py input/sample.txt --voice en-US-Neural2-D
```

## Troubleshooting

**Error: "Could not automatically determine credentials"**
- Make sure `GOOGLE_APPLICATION_CREDENTIALS` is set correctly
- Verify the JSON file path exists
- Restart your terminal after setting the environment variable

**Error: "API has not been enabled"**
- Go to Google Cloud Console and enable the Text-to-Speech API
- Wait a few minutes for the API to be fully activated
