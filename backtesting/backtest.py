from utils.logger import logger

def run_backtest(strategy, historical_data):
    """Run backtest for a given strategy and historical data."""
    if historical_data is None or len(historical_data) == 0:
        logger.error("No historical data provided for backtest.")
        return None
    results = []
    for i in range(1, len(historical_data)):
        signal = strategy(historical_data[:i])
        results.append(signal)
    logger.info("Backtest completed.")
    return results
