import re
from typing import Dict, List

class RuleBasedSentimentAnalyzer:
    def __init__(self):
        # Simple rule-based sentiment lexicon
        self.positive_words = {
            'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
            'love', 'best', 'happy', 'joy', 'perfect', 'beautiful', 'awesome'
        }
        self.negative_words = {
            'bad', 'terrible', 'awful', 'horrible', 'worst', 'hate', 'poor',
            'sad', 'angry', 'disgusting', 'disappointing', 'useless'
        }
    
    def analyze(self, text: str) -> Dict[str, any]:
        """Analyze sentiment using rule-based approach"""
        words = re.findall(r'\b\w+\b', text.lower())
        
        positive_count = sum(1 for word in words if word in self.positive_words)
        negative_count = sum(1 for word in words if word in self.negative_words)
        
        total_sentiment_words = positive_count + negative_count
        
        if total_sentiment_words == 0:
            sentiment_score = 0.0
            sentiment_label = "neutral"
        else:
            sentiment_score = (positive_count - negative_count) / len(words) if len(words) > 0 else 0
            
            if sentiment_score > 0.05:
                sentiment_label = "positive"
            elif sentiment_score < -0.05:
                sentiment_label = "negative"
            else:
                sentiment_label = "neutral"
        
        return {
            "sentiment_score": round(sentiment_score, 4),
            "sentiment_label": sentiment_label,
            "positive_count": positive_count,
            "negative_count": negative_count
        }
