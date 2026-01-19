from app.services.parallel_processor import ParallelTextProcessor
from app.services.sentiment_analyzer import RuleBasedSentimentAnalyzer
from app.services.pattern_matcher import PatternMatcher
from app.services.language_detector import LanguageDetector
from typing import Dict

class TextProcessorService:
    def __init__(self):
        self.parallel_processor = ParallelTextProcessor()
        self.sentiment_analyzer = RuleBasedSentimentAnalyzer()
        self.pattern_matcher = PatternMatcher()
        self.language_detector = LanguageDetector()  # Add this
    
    async def process_text(self, text: str) -> Dict[str, any]:
        """Process text with parallel processing and analysis"""
        # Chunk text for parallel processing
        chunks = self.parallel_processor.chunk_text(text, chunk_size=500)
        
        # Detect language
        language_info = self.language_detector.detect_language(text)
        
        # Analyze sentiment
        sentiment_result = self.sentiment_analyzer.analyze(text)
        
        # Find patterns
        patterns = self.pattern_matcher.find_patterns(text)
        
        # Extract keywords
        keywords = self.pattern_matcher.extract_keywords(text)
        
        # Count words
        word_count = len(text.split())
        
        return {
            "word_count": word_count,
            "language": language_info,  # Add language info
            "sentiment_score": sentiment_result["sentiment_score"],
            "sentiment_label": sentiment_result["sentiment_label"],
            "patterns_found": patterns,
            "keywords": keywords,
            "chunks_processed": len(chunks)
        }
