import matplotlib.pyplot as plt
import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

PASTA_OUTPUT = Path("output")

def gerar_grafico_vendas_por_mes(df: pd.DataFrame, cor: str = "#4C72B0") -> Path:
    """
    Gera um gráfico de barras com total de vendas por mês.

    Args:
        df (pd.DataFrame): DataFrame com colunas 'mes' e 'vendas'.
        cor (str): Cor das barras em hexadecimal.
    
    Returns:
        Path: Caminho do arquivo de imagem gerado.
    """
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(df["mes"], df["vendas"], color=cor)
    ax.set_title("Total de Vendas por Mês")
    ax.set_xlabel("Mês")
    ax.set_ylabel("Vendas")
    ax.tick_params(axis='x', rotation=45)

    plt.tight_layout()

    caminho = PASTA_OUTPUT / "grafico_vendas_por_mes.png"
    fig.savefig(caminho)
    plt.close(fig)

    logger.info(f"Gráfico salvo em: {caminho}")
    return caminho

def gerar_grafico_receita_por_produto(df: pd.DataFrame, cor: str  ="#DD8452") -> Path:
    """
    Gera um gráfico de barras horizontais com receita por produto.

    Args:
        df (pd.DataFrame): DataFrame com colunas 'produto' e 'receita'.
        cor (str): Cor das barras em hexadecimal.
    
    Returns:
        Path: Caminho do arquivo de imagem gerado.
    """
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.barh(df["produto"], df["receita"], color=cor)
    ax.set_title("Receita por Produto")
    ax.set_xlabel("Receita (R$)")
    ax.set_ylabel("Produto")

    plt.tight_layout()

    caminho = PASTA_OUTPUT / "grafico_receita_por_produto.png"
    fig.savefig(caminho)
    plt.close(fig)

    logger.info(f"Gráfico salvo em: {caminho}")
    return caminho