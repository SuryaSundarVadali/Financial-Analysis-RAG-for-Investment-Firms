from models.finbert import finbert_infer
from utils.logger import logger

def analyze_news_sentiment(news_data):
    """Analyze sentiment from financial news data using FinBERT."""
    if not news_data:
        logger.error("No news data provided.")
        return None
    results = [finbert_infer(article) for article in news_data]
    logger.info("Analyzed sentiment for news articles.")
    return results
