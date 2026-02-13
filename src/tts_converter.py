"""
Text-to-Speech converter module
Supports multiple TTS engines
"""
import os

class TTSConverter:
    def __init__( self, engine='gtts', voice_name=None ):
        self.engine = engine
        self.voice_name = voice_name

    def convert( self, text, output_path, speed=1.0 ):
        """Convert text to audio file"""
        if self.engine == 'gtts':
            self._convert_gtts( text, output_path, speed )
        elif self.engine == 'pyttsx3':
            self._convert_pyttsx3( text, output_path, speed )
        elif self.engine == 'google':
            self._convert_google_cloud( text, output_path, speed )
        else:
            raise ValueError( f"Unknown engine: { self.engine }" )

    def _convert_gtts( self, text, output_path, speed ):
        """Convert using Google Text-to-Speech"""
        from gtts import gTTS

        # gTTS doesn't support speed parameter directly, but we can use slow=True for slower speech
        slow = speed < 1.0
        tts = gTTS( text=text, lang='en', slow=slow )
        tts.save( output_path )

    def _convert_pyttsx3( self, text, output_path, speed ):
        """Convert using pyttsx3 (offline)"""
        import pyttsx3

        engine = pyttsx3.init()

        # Set properties
        engine.setProperty( 'rate', 150 * speed )  # Speed of speech
        engine.setProperty( 'volume', 0.9 )  # Volume (0.0 to 1.0)

        # Save to file
        engine.save_to_file( text, output_path )
        engine.runAndWait()

    def _convert_google_cloud( self, text, output_path, speed ):
        """Convert using Google Cloud Text-to-Speech with Neural voices"""
        from google.cloud import texttospeech

        # Initialize client
        client = texttospeech.TextToSpeechClient()

        # Set the text input with SSML support for emotions
        synthesis_input = texttospeech.SynthesisInput( ssml=self._wrap_with_ssml( text ) )

        # Configure voice parameters
        # Use Neural2 voices for best quality and emotional expression
        voice_name = self.voice_name or "en-US-Neural2-A"
        gender = self._detect_gender_from_voice( voice_name )

        voice = texttospeech.VoiceSelectionParams(
            language_code="en-US",
            name=voice_name,
            ssml_gender=gender )

        # Configure audio output
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3,
            speaking_rate=speed,
            pitch=0.0,
            effects_profile_id=[ "headphone-class-device" ] ) # Optimized for audiobooks

        # Perform text-to-speech request
        response = client.synthesize_speech(
            input=synthesis_input,
            voice=voice,
            audio_config=audio_config )

        # Write the response to output file
        with open( output_path, "wb" ) as out:
            out.write( response.audio_content )

    def _detect_gender_from_voice( self, voice_name ):
        """
        Detect gender from Google Cloud voice name

        Args:
            voice_name: Voice name like "en-US-Neural2-D"

        Returns:
            SsmlVoiceGender enum value
        """
        from google.cloud import texttospeech

        # Extract the last character (voice variant letter)
        # Female voices: A, C, E, F, G, H
        # Male voices: D, I, J
        if voice_name:
            last_char = voice_name.split( '-' )[ -1 ]
            if last_char in [ 'D', 'I', 'J' ]:
                return texttospeech.SsmlVoiceGender.MALE
            elif last_char in [ 'A', 'C', 'E', 'F', 'G', 'H' ]:
                return texttospeech.SsmlVoiceGender.FEMALE

        # Default to FEMALE if can't detect
        return texttospeech.SsmlVoiceGender.FEMALE

    def _wrap_with_ssml( self, text ):
        """Wrap text with SSML tags for better prosody"""
        # Basic SSML wrapper - can be enhanced with emotion tags
        ssml = f"""<speak>
        <prosody rate="medium" pitch="default">
        { text }
        </prosody>
        </speak>"""
        return ssml
