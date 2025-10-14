import requests


def fetch_data(api, logger):
    try:
        response = requests.request(
            api["method"],
            api["base_url"],
            headers=api.get("headers", {}),
            params=api.get("params", {}),
        )
        logger.info(f"Sucesso na consulta da API: {api['name']}")
        return response.json()
    except Exception as e:
        logger.error(f"Erro ao consultar {api['name']}: {e}")
        return []
