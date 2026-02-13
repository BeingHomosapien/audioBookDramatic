"""
Text Annotator using Google Gemini
Automatically adds SSML emotion tags to plain text
"""
import os
from google import genai
from google.genai import types


class TextAnnotator:
    def __init__( self, api_key=None ):
        """Initialize the text annotator with Gemini API"""
        self.api_key = api_key or os.environ.get( 'GEMINI_API_KEY' )
        if not self.api_key:
            raise ValueError( "Gemini API key required. Set GEMINI_API_KEY environment variable or pass api_key parameter." )

        self.client = genai.Client( api_key=self.api_key )
        self.model_name = 'gemini-2.5-flash'

    def annotate( self, text ):
        """
        Analyze text and add SSML emotion tags for dramatic audiobook narration

        Args:
            text: Plain text to annotate

        Returns:
            Text with SSML emotion tags added
        """
        prompt = self._create_annotation_prompt( text )

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )
            annotated_text = response.text.strip()

            # Remove markdown code blocks if present
            if annotated_text.startswith( '```' ):
                lines = annotated_text.split( '\n' )
                # Remove first and last lines (```)
                annotated_text = '\n'.join( lines[ 1:-1 ] )

            return annotated_text

        except Exception as e:
            raise Exception( f"Failed to annotate text with Gemini: { e }" )

    def _create_annotation_prompt( self, text ):
        """Create the prompt for Gemini to add SSML tags"""
        return f"""You are an expert audiobook narrator and SSML annotation specialist. Your task is to add SSML (Speech Synthesis Markup Language) tags to the following text to make it more dramatic and emotionally engaging for audiobook narration.

Use these SSML tags appropriately:

1. **<break time="Xs"/>** - Add pauses for dramatic effect, scene changes, or between paragraphs
   - Short pause: 500ms-1s
   - Medium pause: 1s-2s
   - Long pause: 2s-3s

2. **<emphasis level="strong|moderate">** - Emphasize important words or phrases

3. **<prosody rate="slow|medium|fast">** - Adjust speaking speed
   - Slow: for dramatic, tense, or reflective moments
   - Fast: for action, excitement, or urgency

4. **<prosody pitch="low|high|+X%|-X%">** - Adjust pitch for different moods
   - Low pitch: serious, ominous, authoritative
   - High pitch: excitement, surprise, fear

5. **<prosody volume="loud|soft">** - Adjust volume
   - Loud: shouting, emphasis
   - Soft: whispering, intimate moments

6. Combine tags for complex emotions:
   ```xml
   <prosody rate="slow" pitch="low" volume="soft">
   He whispered menacingly...
   </prosody>
   ```

Guidelines:
- Add natural pauses between paragraphs and scene changes
- Identify emotional moments and add appropriate prosody changes
- Make dialogue more expressive with pitch and rate changes
- Add emphasis to key words and phrases
- Don't over-annotate - keep it natural
- Maintain the original text exactly, only add SSML tags

Original text:
```
{ text }
```

Return ONLY the annotated text with SSML tags. Do not include explanations or commentary."""

    def annotate_with_sfx( self, text ):
        """
        Analyze text and suggest sound effects

        Args:
            text: Plain text to analyze

        Returns:
            Text with SFX markers and SSML tags
        """
        prompt = f"""You are an expert audiobook narrator and sound designer. Your task is to add SSML (Speech Synthesis Markup Language) tags AND sound effect markers to make the audiobook dramatic and immersive.

Add THREE types of annotations:

## 1. Background Music Tags

Add background music tags at the START of scenes/chapters using this format: [BGMUSIC:music_name]

Suggest appropriate background music based on the scene mood:
- **[BGMUSIC:dark_ambient]** - Dark, ominous scenes (horror, thriller, suspense)
- **[BGMUSIC:orchestral_tense]** - Tense, dramatic moments
- **[BGMUSIC:orchestral_calm]** - Peaceful, reflective scenes
- **[BGMUSIC:piano_melancholic]** - Sad, emotional moments
- **[BGMUSIC:piano_peaceful]** - Calm, gentle scenes
- **[BGMUSIC:ambient_nature]** - Outdoor, nature scenes
- **[BGMUSIC:action_intense]** - Action, chase scenes
- **[BGMUSIC:mystery]** - Mystery, investigation scenes
- **[BGMUSIC:romantic]** - Romantic moments
- **[BGMUSIC:epic_adventure]** - Adventure, heroic moments
- **[BGMUSIC:none]** - No background music (silence for emphasis)

Place ONE background music tag at the beginning of each scene/chapter. The music will play continuously until the next [BGMUSIC:...] tag.

## 2. SSML Emotion Tags

Use these SSML tags appropriately:

- **<break time="Xs"/>** - Add pauses for dramatic effect, scene changes, or between paragraphs
  - Short pause: 500ms-1s
  - Medium pause: 1s-2s
  - Long pause: 2s-3s

- **<emphasis level="strong|moderate">** - Emphasize important words or phrases

- **<prosody rate="slow|medium|fast">** - Adjust speaking speed
  - Slow: for dramatic, tense, or reflective moments
  - Fast: for action, excitement, or urgency

- **<prosody pitch="low|high|+X%|-X%">** - Adjust pitch for different moods
  - Low pitch: serious, ominous, authoritative
  - High pitch: excitement, surprise, fear

- **<prosody volume="loud|soft">** - Adjust volume
  - Loud: shouting, emphasis
  - Soft: whispering, intimate moments

- Combine tags for complex emotions:
  ```xml
  <prosody rate="slow" pitch="low" volume="soft">
  He whispered menacingly...
  </prosody>
  ```

## 3. Sound Effect Markers

Add sound effect markers using this format: [SFX:effect_name]

Available sound effects:
- **[SFX:thunder]** - Thunder clap for dramatic moments
- **[SFX:rain]** or **[SFX:rain_light]** - Rain sounds
- **[SFX:door_open]** - Door opening
- **[SFX:door_close]** - Door closing
- **[SFX:door_creak]** - Creaking door for suspense
- **[SFX:footsteps]** - Footsteps for walking/running
- **[SFX:wind]** - Wind gust
- **[SFX:creaking]** - Floor/wood creaking
- **[SFX:heartbeat]** - Heartbeat for suspenseful moments
- **[SFX:crash]** - Impact/crash sounds
- **[SFX:ambient_forest]** - Forest background ambience
- **[SFX:ambient_rain]** - Continuous rain ambience
- **[SFX:ambient_wind]** - Wind ambience

Place SFX markers at the appropriate point where the sound should occur.

## Guidelines:
- Add ONE background music tag at the start of each scene/chapter based on the mood
- Add natural pauses between paragraphs and scene changes
- Identify emotional moments and add appropriate prosody changes
- Add emphasis to key words and phrases
- Add SFX markers where sounds are mentioned or implied
- Don't over-annotate - keep it natural
- Maintain the original text exactly, only add tags

Original text:
```
{ text }
```

Return the text with background music tags, SSML tags, AND SFX markers. Example:

```
[BGMUSIC:dark_ambient]
<emphasis level="strong">Chapter One: The Storm</emphasis>

<break time="1s"/>

[SFX:thunder]
<prosody rate="slow" pitch="low">
It was a dark and stormy night.
</prosody>
[SFX:ambient_rain]

<break time="1s"/>

[SFX:door_creak]
<prosody volume="soft" pitch="high">
"Is anyone there?"
</prosody>
she whispered nervously.

<break time="2s"/>

[BGMUSIC:orchestral_tense]
<emphasis level="strong">Chapter Two: The Discovery</emphasis>

<break time="1s"/>

<prosody rate="fast">
She found something unexpected.
</prosody>
```

Return ONLY the annotated text with background music tags, SSML tags, and SFX markers. Do not include explanations or commentary."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )
            annotated_text = response.text.strip()

            # Remove markdown code blocks if present
            if annotated_text.startswith( '```' ):
                lines = annotated_text.split( '\n' )
                annotated_text = '\n'.join( lines[ 1:-1 ] )

            return annotated_text

        except Exception as e:
            raise Exception( f"Failed to annotate text with SFX: { e }" )

    def annotate_file( self, input_path, output_path=None, include_sfx=False ):
        """
        Annotate a text file and save the result

        Args:
            input_path: Path to plain text file
            output_path: Path to save annotated text (optional)
            include_sfx: Whether to include SFX markers (default: False)

        Returns:
            Annotated text
        """
        # Read input file
        with open( input_path, 'r', encoding='utf-8' ) as f:
            text = f.read()

        # Annotate
        if include_sfx:
            print( f"Analyzing text with Gemini (including SFX detection)..." )
            annotated = self.annotate_with_sfx( text )
        else:
            print( f"Analyzing text with Gemini..." )
            annotated = self.annotate( text )

        # Save if output path provided
        if output_path:
            with open( output_path, 'w', encoding='utf-8' ) as f:
                f.write( annotated )
            print( f"✓ Annotated text saved to: { output_path }" )

        return annotated
