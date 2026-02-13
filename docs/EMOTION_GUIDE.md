# Adding Emotions to Your Audiobook

Google Cloud Text-to-Speech uses SSML (Speech Synthesis Markup Language) to add emotions and expression to the voice.

## How to Add Emotions to Your Text

You can add SSML tags directly in your text file. The converter will automatically process them.

### Basic Emotion Tags

**Emphasis** - Make words stand out:
```xml
<emphasis level="strong">This is very important!</emphasis>
<emphasis level="moderate">This is somewhat important.</emphasis>
```

**Pauses** - Add dramatic pauses:
```xml
She opened the door<break time="2s"/>and gasped.
Wait for it<break time="500ms"/>now!
```

**Speed Changes** - Speed up or slow down:
```xml
<prosody rate="slow">He spoke slowly and deliberately.</prosody>
<prosody rate="fast">She rattled off the instructions quickly.</prosody>
<prosody rate="150%">Even faster speech here.</prosody>
```

**Pitch Changes** - Adjust voice pitch:
```xml
<prosody pitch="high">Her voice went up in surprise.</prosody>
<prosody pitch="low">He rumbled in a deep voice.</prosody>
<prosody pitch="+20%">Slightly higher pitch.</prosody>
```

**Volume Changes**:
```xml
<prosody volume="loud">SHOUTING!</prosody>
<prosody volume="soft">whispering...</prosody>
```

### Combining Multiple Effects

```xml
<prosody rate="slow" pitch="low" volume="soft">
He whispered slowly in a deep voice.
</prosody>

<emphasis level="strong">
<prosody rate="fast">
She shouted urgently!
</prosody>
</emphasis>
```

## Example Audiobook Text with Emotions

```xml
Chapter One: The Discovery

It was a dark and stormy night. <break time="1s"/>

<prosody rate="slow" pitch="low">
Thunder rumbled across the valley,
</prosody>
<emphasis level="strong">shaking the very foundations</emphasis>
of the old mansion.

Sarah <break time="500ms"/> hesitated at the door.

<prosody volume="soft" rate="slow">
"Is anyone there?"
</prosody>
she whispered.

<break time="2s"/>

<prosody rate="fast" pitch="high">
A crash from upstairs made her jump!
</prosody>
```

## Tips for Audiobook Narration

1. **Use pauses** between paragraphs and scenes:
   - Short scenes: `<break time="1s"/>`
   - Chapter breaks: `<break time="3s"/>`

2. **Vary the pace**:
   - Action scenes: faster rate
   - Reflective moments: slower rate
   - Dialogue: natural medium rate

3. **Dialogue emotion**:
   ```xml
   <prosody pitch="high" rate="fast">"I can't believe it!"</prosody> she exclaimed.

   <prosody pitch="low" rate="slow">"Calm down,"</prosody> he said soothingly.
   ```

4. **Character voices** - Use different pitch for different characters:
   - High pitch for younger/female characters
   - Low pitch for older/male characters
   - Combine with rate changes for personality

5. **Emphasis on key words**:
   ```xml
   The treasure was <emphasis level="strong">here</emphasis>,
   right under their noses the <emphasis level="strong">whole time</emphasis>.
   ```

## Advanced: Say-As for Special Text

**Dates**:
```xml
<say-as interpret-as="date" format="mdy">12/31/2025</say-as>
```

**Numbers**:
```xml
<say-as interpret-as="cardinal">12345</say-as> (twelve thousand three hundred forty-five)
<say-as interpret-as="ordinal">1</say-as> (first)
```

**Phone numbers**:
```xml
<say-as interpret-as="telephone">555-1234</say-as>
```

## Sample Update

You can edit `input/sample.txt` or create your own text file to include SSML tags:

```xml
<prosody rate="medium" pitch="default">
Welcome to this audiobook. <break time="1s"/>

<emphasis level="strong">Chapter One:</emphasis> The Beginning

<prosody rate="slow">
Once upon a time, in a land far away,
</prosody>
there lived a curious adventurer.

<prosody pitch="high" rate="fast">
"Adventure awaits!"
</prosody>
she cried with excitement.
</prosody>
```

## Usage

Just add these tags to your text file, then run:
```bash
python main.py your_text_file.txt --engine google --voice en-US-Neural2-A
```

The converter will automatically handle the SSML markup!
