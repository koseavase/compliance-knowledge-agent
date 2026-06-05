"""Application logging configuration."""
import logging
import sys
from src.core.config import settings

def setup_logger():
    """Configure application logger."""
    logger = logging.getLogger("compliance-agent")
    logger.setLevel(settings.LOG_LEVEL)
    
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    
    return logger

logger = setup_logger()
