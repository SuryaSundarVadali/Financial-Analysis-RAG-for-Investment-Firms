import yfinance as yf
from utils.logger import get_logger
from utils.helpers import normalize_ticker

logger = get_logger(__name__)

def fetch_yahoo_data(ticker: str):
    """Fetch historical and real-time market data for a given ticker using yfinance."""
    ticker = normalize_ticker(ticker)
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1y")
        logger.info(f"Fetched Yahoo Finance data for {ticker}")
        return hist
    except Exception as e:
        logger.error(f"Error fetching Yahoo Finance data: {e}")
        return None
