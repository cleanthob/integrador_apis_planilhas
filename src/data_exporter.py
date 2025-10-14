import pandas as pd
import os


def save_to_excel(df, filename, logger):
    if df.empty:
        logger.warning(f"Nenhum dado para salvar no arquivo {filename}")
        return

    df.to_excel(filename, index=False)
    logger.info(f"Arquivo Excel salvo: {filename}")
