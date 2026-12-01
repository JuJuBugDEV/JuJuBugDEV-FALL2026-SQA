import logging

logging.basicConfig(
    filename="forensics.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("SLIKUBE")