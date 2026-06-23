import pandas as pd
import logging

logger = logging.getLogger(__name__)

def calcular_total_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa os dados por mês e soma vendas e receita.
    
    Args:
        df (pd.DataFrame): DataFrame com os dados brutos.
        
    Returns:
        pd.DataFrame: DataFrame com totais por mês.
    """
    ordem_meses = [
        "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
        "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
    ]
    resultado = df.groupby("mes")[["vendas", "receita"]].sum().reset_index()
    resultado["mes"] = pd.Categorical(resultado["mes"], categories=ordem_meses, ordered=True)
    resultado = resultado.sort_values("mes").reset_index(drop=True)
    
    logger.info(f"Total por mês calculado: | {len(resultado)} meses encontrados")
    return resultado

def calcular_total_por_produto(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa os dados por produto e soma vendas e receita.

    Args:
        df (pd.DataFrame): DataFrame com os dados brutos.

    Returns:
        pd.DataFrame: DataFrame com totais por produto.
    """
    resultado = df.groupby("produto")[["vendas", "receita"]].sum().reset_index()
    logger.info(f"Total por produto calculado: | {len(resultado)} produtos encontrados")
    return resultado

def calcular_resumo_geral(df: pd.DataFrame) -> dict:
    """
    Calcula métricas gerais do período.

    Args:
        df (pd.DataFrame): DataFrame com os dados brutos.

    Returns:
        dict: Dicionário com as métricas gerais.
    """
    resumo = {
        "total_vendas": df["vendas"].sum(),
        "total_receita": float(df["receita"].sum()),
        "media_vendas_mes": float(df.groupby("mes")["vendas"].sum().mean()),
        "produto_mais_vendido": df.groupby("produto")["vendas"].sum().idxmax(),
    }
    logger.info(f"Resumo geral calculado: {resumo}")
    return resumo