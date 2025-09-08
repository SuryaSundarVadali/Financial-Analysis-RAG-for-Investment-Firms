import numpy as np
from utils.logger import logger

def recognize_temporal_patterns(sentiment_series):
    """Recognize temporal patterns in sentiment data (e.g., trend, cycle, abrupt shift)."""
    if sentiment_series is None or len(sentiment_series) == 0:
        logger.error("No sentiment series provided.")
        return None
    arr = np.array(sentiment_series)
    trend = np.polyfit(np.arange(len(arr)), arr, 1)[0]
    pattern = "steady" if abs(trend) < 0.01 else ("upward" if trend > 0 else "downward")
    logger.info(f"Recognized temporal pattern: {pattern}")
    return pattern
