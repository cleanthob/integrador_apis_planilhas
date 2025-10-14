import logging
from datetime import datetime
import os


def get_logger():
    os.makedirs("logs", exist_ok=True)
    log_file = f"logs/exec_{datetime.now():%Y-%m-%d}.log"

    logger = logging.getLogger("integrador")
    if logger.hasHandlers():  # evita duplicação de handlers
        return logger

    logger.setLevel(logging.INFO)

    # Handler para arquivo
    fh = logging.FileHandler(log_file, encoding="utf-8")
    fh.setLevel(logging.INFO)
    fh.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))

    # Handler para console
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger
