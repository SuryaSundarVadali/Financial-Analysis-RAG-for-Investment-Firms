from models.finbert import finbert_infer
from utils.logger import logger

def analyze_earnings_call_sentiment(transcript):
    """Analyze sentiment from earnings call transcript using FinBERT."""
    if not transcript:
        logger.error("No transcript provided.")
        return None
    result = finbert_infer(transcript)
    logger.info("Analyzed sentiment for earnings call transcript.")
    return result
