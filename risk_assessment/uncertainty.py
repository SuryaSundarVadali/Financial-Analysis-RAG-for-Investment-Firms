import numpy as np
from utils.logger import logger

def quantify_uncertainty(data, n_bootstrap=1000):
    """Quantify uncertainty in financial risk assessment using bootstrapping."""
    if data is None or len(data) == 0:
        logger.error("No data for uncertainty quantification.")
        return None
    boot_means = [np.mean(np.random.choice(data, size=len(data), replace=True)) for _ in range(n_bootstrap)]
    lower = np.percentile(boot_means, 2.5)
    upper = np.percentile(boot_means, 97.5)
    logger.info(f"Uncertainty interval: [{lower}, {upper}]")
    return lower, upper
