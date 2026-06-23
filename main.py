import logging
from src.reader import ler_csv
from src.processor import calcular_total_por_mes, calcular_total_por_produto, calcular_resumo_geral
from src.chart_builder import gerar_grafico_vendas_por_mes, gerar_grafico_receita_por_produto
from src.pdf_generator import gerar_pdf
from src.config import carregar_config

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

logger = logging.getLogger(__name__)

def main():
    """
    Orquestra a geração do relatório de vendas em PDF.
    """
    logger.info("Iniciando geração do relatório...")

    config = carregar_config()

    df = ler_csv(config["dados"]["caminho_csv"])

    df_por_mes = calcular_total_por_mes(df)
    df_por_produto = calcular_total_por_produto(df)
    resumo = calcular_resumo_geral(df)

    grafico_mes = gerar_grafico_vendas_por_mes(df_por_mes, cor=config["graficos"]["cor_barras_vertical"])
    grafico_produto = gerar_grafico_receita_por_produto(df_por_produto, cor=config["graficos"]["cor_barras_horizontal"])
    graficos = [grafico_mes, grafico_produto]
    caminho_pdf = gerar_pdf(
        resumo,
        graficos,
        titulo=config["relatorio"]["titulo"],
        nome_arquivo=config["relatorio"]["nome_arquivo"]    
    )

    logger.info(f"Relatório gerado com sucesso: {caminho_pdf}")

if __name__ == "__main__":
    main()