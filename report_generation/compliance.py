from report_generation.nlg import generate_report
from utils.logger import logger

def generate_compliance_report(data):
    """Generate compliance report from data using NLG template."""
    prompt_template = "Generate a compliance report for the following financial data:"
    report = generate_report(data, prompt_template=prompt_template)
    logger.info("Generated compliance report.")
    return report
