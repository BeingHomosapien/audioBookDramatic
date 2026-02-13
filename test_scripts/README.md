# Test Scripts

Utility scripts for testing Google Cloud TTS setup and configuration.

## Available Tests

### test_gcp.py
Tests your Google Cloud Text-to-Speech API connection.

**Usage:**
```bash
source audioBook/bin/activate
python test_scripts/test_gcp.py
```

**What it does:**
- Connects to Google Cloud TTS
- Generates a short test audio file
- Saves output to `output/test_output.mp3`
- Confirms your credentials and API are working

**When to use:**
- After setting up Google Cloud credentials
- To verify API access before creating audiobooks
- To troubleshoot connection issues

---

### test_which_creds.py
Shows which Google Cloud credentials are currently being used.

**Usage:**
```bash
source audioBook/bin/activate
python test_scripts/test_which_creds.py
```

**What it does:**
- Displays `GOOGLE_APPLICATION_CREDENTIALS` environment variable
- Shows the active project and credential type
- Explains credential precedence order

**When to use:**
- To verify directory-specific credentials are loading (with direnv)
- To troubleshoot which GCP project is being used
- To confirm personal vs company credentials

---

## Common Issues

**Import errors:**
Make sure you've activated the virtual environment and installed dependencies:
```bash
source audioBook/bin/activate
pip install -r requirements.txt
```

**Credential errors:**
Make sure you've set up Google Cloud credentials. See [docs/GOOGLE_CLOUD_SETUP.md](../docs/GOOGLE_CLOUD_SETUP.md)
