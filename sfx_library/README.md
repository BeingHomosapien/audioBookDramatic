# Sound Effects Library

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

## Background Music for Scenes

The AI will suggest appropriate background music for different scenes. Download these music types to the `music/` folder:

**Essential Background Music:**
- `dark_ambient.mp3` - Dark, ominous scenes (horror, thriller)
- `orchestral_tense.mp3` - Tense, dramatic moments
- `orchestral_calm.mp3` - Peaceful, reflective scenes
- `piano_melancholic.mp3` - Sad, emotional moments
- `piano_peaceful.mp3` - Calm, gentle scenes
- `ambient_nature.mp3` - Outdoor, nature scenes
- `action_intense.mp3` - Action, chase scenes
- `mystery.mp3` - Mystery, investigation scenes
- `romantic.mp3` - Romantic moments
- `epic_adventure.mp3` - Adventure, heroic moments

**Free Music Sources:**
- **Incompetech** (https://incompetech.com/music/) - Royalty-free with attribution
- **Free Music Archive** (https://freemusicarchive.org/)
- **YouTube Audio Library** (https://studio.youtube.com/)
- **Bensound** (https://www.bensound.com/) - Free with attribution

## File Naming

Use descriptive names:
- `thunder_loud.mp3`
- `door_wooden_creak.mp3`
- `footsteps_slow_wood.mp3`
- `rain_heavy_ambience.mp3`
- `dark_ambient.mp3`
- `orchestral_tense.mp3`

## After Downloading

Run this to index your library:
```bash
python -c "from src.sfx_manager import SFXManager; sfx = SFXManager(); sfx.auto_index_library()"
```
