import aiosmtplib
from email.message import EmailMessage
from app.config import settings
from typing import Dict

class EmailService:
    async def send_analysis_summary(self, recipient: str, analysis_data: Dict):
        """Send email summary of text analysis"""
        message = EmailMessage()
        message["From"] = settings.EMAIL_USER
        message["To"] = recipient
        message["Subject"] = "Text Analysis Summary"
        
        body = f"""
        Text Analysis Complete
        
        Document: {analysis_data.get('filename', 'Unknown')}
        Word Count: {analysis_data.get('word_count', 0)}
        Sentiment: {analysis_data.get('sentiment_label', 'N/A')} (Score: {analysis_data.get('sentiment_score', 0)})
        Patterns Found: {len(analysis_data.get('patterns_found', []))}
        Keywords: {', '.join(analysis_data.get('keywords', [])[:5])}
        
        Analysis completed successfully.
        """
        
        message.set_content(body)
        
        if settings.EMAIL_USER and settings.EMAIL_PASSWORD:
            try:
                await aiosmtplib.send(
                    message,
                    hostname=settings.EMAIL_HOST,
                    port=settings.EMAIL_PORT,
                    username=settings.EMAIL_USER,
                    password=settings.EMAIL_PASSWORD,
                    start_tls=True
                )
                return {"status": "sent"}
            except Exception as e:
                return {"status": "failed", "error": str(e)}
        return {"status": "skipped", "reason": "Email not configured"}
