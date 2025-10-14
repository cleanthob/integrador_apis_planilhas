import json
from logging import log
from pprint import pprint
import pandas as pd
from datetime import datetime


def load_config(path="config/settings.json"):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception as e:
        return "Erro ao carregar arquivo de configuração."


if __name__ == "__main__":
    ...
