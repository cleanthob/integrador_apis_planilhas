import pandas as pd


def transform_users(data, logger=None):
    if not data:
        if logger:
            logger.warning("Nenhum dado recebido para usuários")
        return pd.DataFrame()

    if logger:
        logger.info("Iniciando transformação dos usuários")

    df = pd.DataFrame(data)
    df = df[["id", "name", "email", "company"]]
    df["company"] = df["company"].apply(lambda x: x["name"])

    if logger:
        logger.info(
            f"Transformação concluída para usuários. Total de registros: {len(df)}"
        )

    return df


def transform_posts(data, logger=None):
    if not data:
        if logger:
            logger.warning("Nenhum dado recebido para posts")
        return pd.DataFrame()

    if logger:
        logger.info("Iniciando transformação dos posts")

    df = pd.DataFrame(data)
    df = df[["userId", "id", "title", "body"]]

    if logger:
        logger.info(
            f"Transformação concluída para posts. Total de registros: {len(df)}"
        )

    return df
