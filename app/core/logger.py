from loguru import logger
import sys


def setup_logger():

    logger.remove()

    logger.add(
        sys.stdout,
        level="INFO",
        colorize=True
    )

    logger.add(
        "logs/visionvoice.log",
        rotation="10 MB",
        retention="7 days"
    )

    return logger


log = setup_logger()