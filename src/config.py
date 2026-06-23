import yaml
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

def carregar_config(caminho: str = "config.yaml") -> dict:
    """
    Lê o arquivo de configuração YAML e retorna como dicionário.

    Args:
        caminho (str): Caminho para o arquivo de conifg.yaml.
    
    Returns:
        dict: Configurações do projeto.
    """
    caminho = Path(caminho)

    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo de configuração não encontrado: {caminho}")

    with open(caminho, "r", encoding="utf-8") as arquivo:
        config = yaml.safe_load(arquivo)

    logger.info(f"Configurações carregadas com sucesso: {caminho}")
    return config