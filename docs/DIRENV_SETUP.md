# direnv Setup - Make it Work Automatically

## The Issue
direnv won't auto-load until you reload your shell after installation.

## Solution

### Option 1: Reload Your Current Terminal (Quick Fix)
```bash
source ~/.zshrc
```

Then cd out and back in:
```bash
cd ..
cd audioBookDramatic
```

You should see:
```
direnv: loading ~/Desktop/RRK/audioBookDramatic/.envrc
✓ Virtual environment activated
✓ Audiobook environment loaded (using personal GCP credentials)
```

### Option 2: Open a New Terminal Tab
- Open a brand new terminal tab/window
- cd into this directory
- direnv should auto-load

## Verify It's Working

Test with these commands:
```bash
# 1. Check virtual environment and credentials
which python
echo $GOOGLE_APPLICATION_CREDENTIALS

# 2. Go up one directory
cd ..
which python
echo $GOOGLE_APPLICATION_CREDENTIALS

# 3. Come back to audiobook directory
cd audioBookDramatic
which python
echo $GOOGLE_APPLICATION_CREDENTIALS
```

**Expected behavior:**
- Inside `audioBookDramatic/`:
  - Python path: `~/Desktop/RRK/audioBookDramatic/audioBook/bin/python`
  - Credentials: Points to `credentials/audiobook-credentials.json`
- Outside the directory:
  - Python path: System python (e.g., `/usr/bin/python3` or `/opt/homebrew/bin/python3`)
  - Credentials: Empty or points to company credentials

## If It Still Doesn't Work

Check direnv status:
```bash
direnv status
```

Manually allow the .envrc (if needed):
```bash
direnv allow .
```

Then try cd-ing out and back in again.

## One-Time Manual Load (Workaround)
If you need to use it right now without restarting:
```bash
eval "$(direnv hook zsh)"
direnv allow .
```
