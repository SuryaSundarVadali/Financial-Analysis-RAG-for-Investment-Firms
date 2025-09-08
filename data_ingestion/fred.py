from fredapi import Fred
from utils.config import DATA_SOURCES
from utils.logger import get_logger

logger = get_logger(__name__)

def fetch_fred_series(series_id: str):
    """Fetch FRED economic time series data by series ID using fredapi."""
    api_key = DATA_SOURCES['fred']['api_key']
    if not api_key or 'YOUR_' in api_key:
        logger.error('FRED API key not set in config.')
        return None
    try:
        fred = Fred(api_key=api_key)
        data = fred.get_series(series_id)
        logger.info(f"Fetched FRED series {series_id}")
        return data
    except Exception as e:
        logger.error(f"Error fetching FRED data: {e}")
        return None
