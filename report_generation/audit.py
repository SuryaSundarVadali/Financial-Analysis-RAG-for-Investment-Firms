from utils.logger import logger
import datetime

def log_audit_event(event):
    """Log audit event for regulatory compliance."""
    timestamp = datetime.datetime.now().isoformat()
    logger.info(f"AUDIT EVENT [{timestamp}]: {event}")
