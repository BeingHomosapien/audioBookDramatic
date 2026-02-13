"""
Audio Mixer for adding background music and sound effects
"""
from pydub import AudioSegment
from pydub.playback import play
import os


class AudioMixer:
    def __init__( self ):
        """Initialize the audio mixer"""
        self.sfx_cache = { }

    def add_background_music( self, speech_path, music_path, output_path, music_volume=-20,
                             fade_duration=3000, final_fade_out=3000 ):
        """
        Add background music to speech with fade in/out

        Args:
            speech_path: Path to speech audio file
            music_path: Path to background music file
            output_path: Path to save mixed audio
            music_volume: Volume adjustment for music in dB (negative = quieter)
            fade_duration: Fade in/out duration for music in milliseconds
            final_fade_out: Fade out duration for final mix in milliseconds
        """
        # Load audio files
        speech = AudioSegment.from_file( speech_path )
        music = AudioSegment.from_file( music_path )

        # Adjust music volume
        music = music + music_volume

        # Loop music to match speech length if needed
        if len( music ) < len( speech ):
            loops_needed = ( len( speech ) // len( music ) ) + 1
            music = music * loops_needed

        # Trim music to speech length
        music = music[ :len( speech ) ]

        # Add fade in at start and fade out at end
        music = music.fade_in( fade_duration ).fade_out( fade_duration )

        # Mix speech and music
        mixed = speech.overlay( music )

        # Add final fade out to prevent abrupt ending
        mixed = mixed.fade_out( final_fade_out )

        # Export
        mixed.export( output_path, format="mp3" )
        print( f"✓ Background music added with {final_fade_out}ms fade-out: { output_path }" )

    def add_sound_effect( self, speech_path, sfx_path, output_path, position_ms,
                          sfx_volume=-10, final_fade_out=3000 ):
        """
        Add a sound effect at a specific position

        Args:
            speech_path: Path to speech audio file
            sfx_path: Path to sound effect file
            output_path: Path to save mixed audio
            position_ms: Position in milliseconds where SFX should start
            sfx_volume: Volume adjustment for SFX in dB
            final_fade_out: Fade out duration for final mix in milliseconds
        """
        # Load audio files
        speech = AudioSegment.from_file( speech_path )
        sfx = AudioSegment.from_file( sfx_path )

        # Adjust SFX volume
        sfx = sfx + sfx_volume

        # Overlay SFX at position
        mixed = speech.overlay( sfx, position=position_ms )

        # Add final fade out
        mixed = mixed.fade_out( final_fade_out )

        # Export
        mixed.export( output_path, format="mp3" )
        print( f"✓ Sound effect added at {position_ms}ms with {final_fade_out}ms fade-out: { output_path }" )

    def add_multiple_effects( self, speech_path, sfx_list, background_music=None,
                             output_path=None, music_volume=-25, fade_duration=3000,
                             final_fade_in=1000, final_fade_out=3000 ):
        """
        Add multiple sound effects and optional background music with fades

        Args:
            speech_path: Path to speech audio file
            sfx_list: List of tuples ( sfx_path, position_ms, volume )
            background_music: Optional path to background music file
            output_path: Path to save mixed audio
            music_volume: Volume for background music in dB (default -25 for very subtle)
            fade_duration: Fade in/out duration for background music in ms (default 3000ms)
            final_fade_in: Fade in duration for final mix in ms (default 1000ms)
            final_fade_out: Fade out duration for final mix in ms (default 3000ms)
        """
        # Load speech
        speech = AudioSegment.from_file( speech_path )

        # Add background music if provided
        if background_music:
            print( f"  Loading background music: { os.path.basename( background_music ) }" )
            music = AudioSegment.from_file( background_music )
            original_music_length = len( music )
            music = music + music_volume

            # Loop to match speech length
            if len( music ) < len( speech ):
                loops_needed = ( len( speech ) // len( music ) ) + 1
                music = music * loops_needed
                print( f"  Looping music { loops_needed }x to match speech length" )
            music = music[ :len( speech ) ]

            # Add fade in at start and fade out at end
            music = music.fade_in( fade_duration ).fade_out( fade_duration )

            # Mix with speech
            speech = speech.overlay( music )
            print( f"  ✓ Background music added ({music_volume}dB, {fade_duration}ms fade)" )
        else:
            print( f"  ⚠ No background music to add" )

        # Add each sound effect with volume swell (attack-decay) for clear indication
        for sfx_path, position_ms, volume in sfx_list:
            sfx = AudioSegment.from_file( sfx_path )

            # Create volume swell effect: quick rise then gradual fall
            # This makes SFX changes more noticeable
            attack_ms = min( 300, len( sfx ) // 3 )  # Quick rise (300ms max)
            decay_ms = min( 500, len( sfx ) // 2 )   # Gradual fall (500ms max)

            # Split SFX into attack, sustain, and decay sections
            if len( sfx ) > attack_ms + decay_ms:
                # Attack: fade in with slight volume boost
                attack = sfx[ :attack_ms ].fade_in( attack_ms ) + 3  # +3dB boost

                # Sustain: middle section at normal volume
                sustain = sfx[ attack_ms:-decay_ms ] + volume

                # Decay: fade out
                decay = sfx[ -decay_ms: ].fade_out( decay_ms ) + volume

                # Combine all sections
                sfx = attack + sustain + decay
            else:
                # Short SFX: just add simple fade with slight boost at start
                sfx = sfx.fade_in( len( sfx ) // 3 ).fade_out( len( sfx ) // 2 )
                sfx = sfx + volume + 2  # +2dB boost for short sounds

            speech = speech.overlay( sfx, position=position_ms )
            print( f"  ✓ Added SFX: { os.path.basename( sfx_path ) } at {position_ms/1000:.1f}s (with volume swell)" )

        # Add fade in at the beginning and fade out at the end for smooth start/stop
        speech = speech.fade_in( final_fade_in ).fade_out( final_fade_out )
        print( f"  ✓ Added {final_fade_in}ms fade-in and {final_fade_out}ms fade-out to final mix" )

        # Export final mix
        output_path = output_path or speech_path.replace( '.mp3', '_mixed.mp3' )
        speech.export( output_path, format="mp3" )
        print( f"✓ Final mix saved: { output_path }" )
        return output_path

    def duck_audio( self, speech_path, sfx_path, output_path, position_ms,
                   duck_volume=-15, duck_duration_ms=1000, final_fade_out=3000 ):
        """
        Add SFX with audio ducking (lower speech volume when SFX plays)

        Args:
            speech_path: Path to speech audio
            sfx_path: Path to SFX
            output_path: Output path
            position_ms: When to play SFX
            duck_volume: How much to lower speech (dB)
            duck_duration_ms: How long to duck for
            final_fade_out: Fade out duration for final mix in milliseconds
        """
        speech = AudioSegment.from_file( speech_path )
        sfx = AudioSegment.from_file( sfx_path )

        # Split speech into before, during, and after ducking
        before = speech[ :position_ms ]
        during = speech[ position_ms:position_ms + duck_duration_ms ] + duck_volume
        after = speech[ position_ms + duck_duration_ms: ]

        # Combine ducked speech
        ducked_speech = before + during + after

        # Overlay SFX
        mixed = ducked_speech.overlay( sfx, position=position_ms )

        # Add final fade out
        mixed = mixed.fade_out( final_fade_out )

        # Export
        mixed.export( output_path, format="mp3" )
        print( f"✓ SFX with ducking added with {final_fade_out}ms fade-out: { output_path }" )
