"""
SFX Parser - Extract and strip SFX and background music markers from text
"""
import re


class SFXParser:
    def __init__( self ):
        """Initialize SFX parser"""
        self.sfx_pattern = re.compile( r'\[SFX:([^\]]+)\]' )
        self.bgmusic_pattern = re.compile( r'\[BGMUSIC:([^\]]+)\]' )

    def parse( self, text ):
        """
        Parse text and extract SFX and background music markers with their positions

        Args:
            text: Text containing [SFX:name] and [BGMUSIC:name] markers

        Returns:
            tuple: (clean_text, sfx_markers, bgmusic_markers)
                clean_text: Text with all markers removed
                sfx_markers: List of dicts with 'name' and 'char_position'
                bgmusic_markers: List of dicts with 'name' and 'char_position'
        """
        sfx_markers = [ ]
        bgmusic_markers = [ ]
        clean_text = text

        # Find all SFX markers with their positions
        for match in self.sfx_pattern.finditer( text ):
            sfx_name = match.group( 1 )
            char_position = match.start()

            sfx_markers.append( {
                'name': sfx_name,
                'char_position': char_position,
                'time_ms': None  # Will be calculated after TTS
            } )

        # Find all background music markers with their positions
        for match in self.bgmusic_pattern.finditer( text ):
            music_name = match.group( 1 )
            char_position = match.start()

            bgmusic_markers.append( {
                'name': music_name,
                'char_position': char_position,
                'time_ms': None  # Will be calculated after TTS
            } )

        # Remove all SFX and background music markers from text
        clean_text = self.sfx_pattern.sub( '', clean_text )
        clean_text = self.bgmusic_pattern.sub( '', clean_text )

        return clean_text, sfx_markers, bgmusic_markers

    def estimate_timing( self, sfx_markers, text_length, audio_duration_ms ):
        """
        Estimate timing of SFX markers based on character positions

        Args:
            sfx_markers: List of SFX marker dicts
            text_length: Total character count of original text
            audio_duration_ms: Total audio duration in milliseconds

        Returns:
            Updated sfx_markers with time_ms calculated
        """
        if text_length == 0:
            return sfx_markers

        for marker in sfx_markers:
            # Simple linear interpolation based on character position
            # (character position / total characters) * total audio duration
            marker[ 'time_ms' ] = int(
                ( marker[ 'char_position' ] / text_length ) * audio_duration_ms
            )

        return sfx_markers

    def get_sfx_summary( self, sfx_markers ):
        """
        Get a summary of detected SFX markers

        Args:
            sfx_markers: List of SFX marker dicts

        Returns:
            Summary string
        """
        if not sfx_markers:
            return "No SFX markers found"

        sfx_counts = { }
        for marker in sfx_markers:
            name = marker[ 'name' ]
            sfx_counts[ name ] = sfx_counts.get( name, 0 ) + 1

        summary = f"Found { len( sfx_markers ) } SFX markers:\n"
        for name, count in sorted( sfx_counts.items() ):
            summary += f"  - { name }: { count }x\n"

        return summary.strip()

    def get_bgmusic_summary( self, bgmusic_markers ):
        """
        Get a summary of detected background music markers

        Args:
            bgmusic_markers: List of background music marker dicts

        Returns:
            Summary string
        """
        if not bgmusic_markers:
            return "No background music markers found"

        summary = f"Found { len( bgmusic_markers ) } background music markers:\n"
        for i, marker in enumerate( bgmusic_markers, 1 ):
            summary += f"  Scene { i }: { marker[ 'name' ] }\n"

        return summary.strip()
