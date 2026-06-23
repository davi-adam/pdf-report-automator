import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def ler_csv(caminho:str) -> pd.DataFrame:
    """
    Lê um arquivo CSV e retorna um DataFrame do pandas.

    Args:
        caminho (str): O caminho para o arquivo CSV.

    Returns:
        pd.DataFrame: O DataFrame contendo os dados do CSV.
    """
    caminho = Path(caminho)

    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
    if caminho.suffix != ".csv":
        raise ValueError(f"Formato inválido. Esperado: .csv, recebido: {caminho.suffix}")
    try:
        df = pd.read_csv(caminho)
        logger.info(f"Arquivo lido com sucesso: {caminho.name} | {len(df)} linhas")
        return df
    except Exception as e:
        logger.error(f"Erro inesperado ao ler: {caminho.name}: {e}")
        raise