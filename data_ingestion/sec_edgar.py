import requests
from utils.config import DATA_SOURCES
from utils.logger import get_logger
from utils.helpers import normalize_ticker

logger = get_logger(__name__)

def fetch_sec_filings(ticker: str):
    """Fetch SEC filings for a given ticker using sec-api.io."""
    ticker = normalize_ticker(ticker)
    api_key = DATA_SOURCES['sec_edgar']['api_key']
    base_url = DATA_SOURCES['sec_edgar']['base_url']
    if not api_key or 'YOUR_' in api_key:
        logger.error('SEC API key not set in config.')
        return None
    url = f"{base_url}/company-filings?ticker={ticker}&type=10-K&token={api_key}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        logger.info(f"Fetched SEC filings for {ticker}")
        return response.json()
    except Exception as e:
        logger.error(f"Error fetching SEC filings: {e}")
        return None
