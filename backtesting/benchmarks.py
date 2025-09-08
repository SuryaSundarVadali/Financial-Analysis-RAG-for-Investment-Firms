
from utils.logger import logger

def benchmark_performance(results, baseline=None):
    """Benchmark system performance against baseline results."""
    if results is None:
        logger.error("No results to benchmark.")
        return None
    if baseline is None:
        logger.info("No baseline provided. Returning mean result.")
        return sum(results) / len(results)
    improvement = (sum(results) / len(results)) - (sum(baseline) / len(baseline))
    logger.info(f"Performance improvement over baseline: {improvement}")
    return improvement
