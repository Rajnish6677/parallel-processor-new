import re
from typing import List, Dict

class PatternMatcher:
    def __init__(self):
        self.patterns = {
            "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            "url": r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+',
            "phone": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            "date": r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b'
        }
    
    def find_patterns(self, text: str) -> List[Dict[str, any]]:
        """Find all predefined patterns in text"""
        results = []
        
        for pattern_name, pattern_regex in self.patterns.items():
            matches = re.finditer(pattern_regex, text)
            for match in matches:
                results.append({
                    "type": pattern_name,
                    "value": match.group(),
                    "position": match.start()
                })
        
        return results
    
    def extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """Extract top keywords using simple frequency analysis"""
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'is', 'was', 'are', 'be'}
        
        words = re.findall(r'\b\w{4,}\b', text.lower())
        word_freq = {}
        
        for word in words:
            if word not in stop_words:
                word_freq[word] = word_freq.get(word, 0) + 1
        
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:top_n]]
