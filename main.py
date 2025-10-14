import json
import os
from src.data_exporter import save_to_excel
import pandas as pd
from src.api_client import fetch_data
from src.logger import get_logger
from src.data_processor import transform_users, transform_posts

logger = get_logger()


def load_config(path="config/settings.json"):
    try:
        with open(path, "r", encoding="utf-8") as file:
            logger.info(f"Carregando configuração de {path}")
            return json.load(file)
    except Exception as e:
        logger.critical(f"Erro ao carregar configuração: {e}")
        return None


if __name__ == "__main__":
    config = load_config()
    if not config:
        logger.critical("Falha ao carregar as configurações. Encerrando.")
        exit(1)

    os.makedirs(config["output_path"], exist_ok=True)

    for api in config["apis"]:
        file_output = os.path.join(config["output_path"], f"{api['name']}.xlsx")
        logger.info(f"Coletando dados de {api['name']}...")
        data = fetch_data(api, logger)

        if api["name"] == "Users":
            df = transform_users(data, logger)
            save_to_excel(df, file_output, logger)
        elif api["name"] == "Posts":
            df = transform_posts(data, logger)
            save_to_excel(df, file_output, logger)
        else:
            df = pd.DataFrame(data)
            logger.warning(
                f"Nenhuma transformação definida para {api['name']}. Salvando dados brutos."
            )
            save_to_excel(df, file_output, logger)

    logger.info("Execução concluída com sucesso!")
