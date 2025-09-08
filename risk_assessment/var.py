import numpy as np
from data_ingestion.yahoo_finance import fetch_yahoo_data
from utils.logger import logger

def calculate_var(ticker: str, confidence: float = 0.95, horizon: int = 1):
    """Calculate Value at Risk for a given ticker, confidence level, and time horizon (days)."""
    data = fetch_yahoo_data(ticker)
    if data is None or 'Close' not in data:
        logger.error(f"No price data for {ticker}")
        return None
    returns = np.log(data['Close'] / data['Close'].shift(1)).dropna()
    var = np.percentile(returns, (1 - confidence) * 100)
    logger.info(f"Calculated VaR for {ticker} at {confidence*100}% confidence: {var}")
    return var
