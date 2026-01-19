from langdetect import detect, detect_langs, LangDetectException
from langcodes import Language
from typing import Dict, List

class LanguageDetector:
    def __init__(self):
        # Language name mapping for common languages
        self.language_names = {
            'en': 'English',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'pt': 'Portuguese',
            'nl': 'Dutch',
            'ru': 'Russian',
            'zh-cn': 'Chinese (Simplified)',
            'zh-tw': 'Chinese (Traditional)',
            'ja': 'Japanese',
            'ko': 'Korean',
            'ar': 'Arabic',
            'hi': 'Hindi',
            'bn': 'Bengali',
            'pa': 'Punjabi',
            'te': 'Telugu',
            'mr': 'Marathi',
            'ta': 'Tamil',
            'ur': 'Urdu',
            'gu': 'Gujarati',
            'kn': 'Kannada',
            'ml': 'Malayalam',
            'th': 'Thai',
            'vi': 'Vietnamese',
            'id': 'Indonesian',
            'tr': 'Turkish',
            'pl': 'Polish',
            'uk': 'Ukrainian',
            'ro': 'Romanian',
            'sv': 'Swedish',
            'cs': 'Czech',
            'el': 'Greek',
            'he': 'Hebrew',
            'fa': 'Persian',
            'da': 'Danish',
            'fi': 'Finnish',
            'no': 'Norwegian',
            'hu': 'Hungarian',
            'bg': 'Bulgarian',
            'hr': 'Croatian',
            'sk': 'Slovak',
            'lt': 'Lithuanian',
            'sl': 'Slovenian',
            'et': 'Estonian',
            'lv': 'Latvian'
        }
    
    def detect_language(self, text: str) -> Dict[str, any]:
        """
        Detect the primary language of the text
        Returns language code, name, and confidence
        """
        try:
            if not text or len(text.strip()) < 3:
                return {
                    "language_code": "unknown",
                    "language_name": "Unknown",
                    "confidence": 0.0,
                    "error": "Text too short for detection"
                }
            
            # Detect primary language
            lang_code = detect(text)
            
            # Get language name
            lang_name = self.get_language_name(lang_code)
            
            # Get confidence scores for all detected languages
            lang_probs = detect_langs(text)
            
            # Find confidence for detected language
            confidence = 0.0
            all_languages = []
            
            for lang_prob in lang_probs:
                lang_info = {
                    "code": lang_prob.lang,
                    "name": self.get_language_name(lang_prob.lang),
                    "probability": round(lang_prob.prob, 4)
                }
                all_languages.append(lang_info)
                
                if lang_prob.lang == lang_code:
                    confidence = round(lang_prob.prob, 4)
            
            return {
                "language_code": lang_code,
                "language_name": lang_name,
                "confidence": confidence,
                "all_detected_languages": all_languages,
                "is_multilingual": len(all_languages) > 1 and all_languages[1]["probability"] > 0.1
            }
            
        except LangDetectException as e:
            return {
                "language_code": "unknown",
                "language_name": "Unknown",
                "confidence": 0.0,
                "error": str(e)
            }
        except Exception as e:
            return {
                "language_code": "error",
                "language_name": "Error",
                "confidence": 0.0,
                "error": str(e)
            }
    
    def get_language_name(self, lang_code: str) -> str:
        """Get full language name from code"""
        # Try custom mapping first
        if lang_code in self.language_names:
            return self.language_names[lang_code]
        
        # Try langcodes library
        try:
            lang = Language.get(lang_code)
            return lang.display_name()
        except:
            return lang_code.upper()
    
    def detect_language_chunks(self, text: str, chunk_size: int = 500) -> List[Dict]:
        """
        Detect language in different chunks to identify multilingual text
        Useful for documents with mixed languages
        """
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size):
            chunk_text = ' '.join(words[i:i + chunk_size])
            if len(chunk_text.strip()) > 10:
                detection = self.detect_language(chunk_text)
                chunks.append({
                    "chunk_index": i // chunk_size,
                    "detection": detection
                })
        
        return chunks
    
    def get_language_statistics(self, text: str) -> Dict[str, any]:
        """Get detailed language statistics"""
        detection = self.detect_language(text)
        
        # Character set analysis
        char_stats = self._analyze_character_sets(text)
        
        return {
            **detection,
            "character_statistics": char_stats,
            "text_length": len(text),
            "word_count": len(text.split())
        }
    
    def _analyze_character_sets(self, text: str) -> Dict[str, int]:
        """Analyze which character sets are present"""
        stats = {
            "latin": 0,
            "cyrillic": 0,
            "arabic": 0,
            "devanagari": 0,
            "chinese": 0,
            "japanese": 0,
            "korean": 0,
            "greek": 0,
            "hebrew": 0,
            "thai": 0,
            "other": 0
        }
        
        for char in text:
            code_point = ord(char)
            
            if 0x0020 <= code_point <= 0x007F or 0x00A0 <= code_point <= 0x00FF:
                stats["latin"] += 1
            elif 0x0400 <= code_point <= 0x04FF:
                stats["cyrillic"] += 1
            elif 0x0600 <= code_point <= 0x06FF:
                stats["arabic"] += 1
            elif 0x0900 <= code_point <= 0x097F:
                stats["devanagari"] += 1
            elif 0x4E00 <= code_point <= 0x9FFF:
                stats["chinese"] += 1
            elif 0x3040 <= code_point <= 0x309F or 0x30A0 <= code_point <= 0x30FF:
                stats["japanese"] += 1
            elif 0xAC00 <= code_point <= 0xD7AF:
                stats["korean"] += 1
            elif 0x0370 <= code_point <= 0x03FF:
                stats["greek"] += 1
            elif 0x0590 <= code_point <= 0x05FF:
                stats["hebrew"] += 1
            elif 0x0E00 <= code_point <= 0x0E7F:
                stats["thai"] += 1
            else:
                stats["other"] += 1
        
        return stats
