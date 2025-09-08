def normalize_ticker(ticker: str):
    """Normalize ticker symbol format."""
# Helper Functions

def normalize_ticker(ticker: str):
    """Normalize ticker symbol format (uppercase, strip spaces)."""
    return ticker.strip().upper()

def check_api_keys(config):
    """Check if API keys are set in config."""
    missing = []
    for source, params in config.items():
        if 'api_key' in params and (not params['api_key'] or 'YOUR_' in params['api_key']):
            missing.append(source)
    return missing
