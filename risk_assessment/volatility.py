import numpy as np
from data_ingestion.yahoo_finance import fetch_yahoo_data
from utils.logger import logger

def predict_volatility(ticker: str, horizon: int = 30):
    """Predict volatility for a given ticker and time horizon (days)."""
    data = fetch_yahoo_data(ticker)
    if data is None or 'Close' not in data:
        logger.error(f"No price data for {ticker}")
        return None
    returns = np.log(data['Close'] / data['Close'].shift(1)).dropna()
    volatility = returns.rolling(window=horizon).std().iloc[-1] * np.sqrt(252)
    logger.info(f"Predicted volatility for {ticker} over {horizon} days: {volatility}")
    return volatility
