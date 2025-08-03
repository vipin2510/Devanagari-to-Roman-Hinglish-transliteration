from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
import logging

logger = logging.getLogger(__name__)

class DevanagariTransliterator:
    """
    Enhanced Devanagari to Hinglish transliterator
    """
    
    def __init__(self):
        self.hinglish_mapping = {
            'ā': 'aa', 'ī': 'ee', 'ū': 'oo', 'ē': 'e', 'ō': 'o',
            'ṃ': 'm', 'ḥ': 'h', 'ṅ': 'ng', 'ñ': 'ny',
            'ṭ': 't', 'ḍ': 'd', 'ṇ': 'n', 'ṣ': 'sh',
            'ś': 'sh', 'ṛ': 'ri', 'ṝ': 'ri', 'ḷ': 'l',
            'ḻ': 'l', 'ṁ': 'm', 'ṟ': 'r', 'ḻ': 'zh'
        }
    
    def transliterate(self, text):
        """
        Transliterate Devanagari text to enhanced Hinglish
        
        Args:
            text (str): Devanagari text
            
        Returns:
            dict: {'success': bool, 'transliterated': str, 'error': str}
        """
        try:
            if not text or not isinstance(text, str):
                return {'success': False, 'error': 'Invalid input text'}
            
            # First convert to IAST
            iast_text = transliterate(text, sanscript.DEVANAGARI, sanscript.IAST)
            
            # Apply custom Hinglish mapping
            hinglish_text = self._apply_hinglish_mapping(iast_text)
            
            return {
                'success': True,
                'transliterated': hinglish_text,
                'intermediate_iast': iast_text
            }
            
        except Exception as e:
            logger.error(f"Transliteration error: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def _apply_hinglish_mapping(self, iast_text):
        """
        Apply custom mapping to convert IAST to readable Hinglish
        """
        hinglish_text = iast_text
        
        for iast_char, hinglish_char in self.hinglish_mapping.items():
            hinglish_text = hinglish_text.replace(iast_char, hinglish_char)
            hinglish_text = hinglish_text.replace(iast_char.upper(), hinglish_char.capitalize())
        
        return hinglish_text
    
    def batch_transliterate(self, texts):
        """
        Batch transliteration for multiple texts
        """
        results = []
        for text in texts:
            result = self.transliterate(text)
            results.append(result)
        return results
