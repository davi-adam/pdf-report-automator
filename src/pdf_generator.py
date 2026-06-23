import logging
from pathlib import Path
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
)
from reportlab.lib import colors

logger = logging.getLogger(__name__)

PASTA_OUTPUT = Path("output")

def formatar_moeda(valor: float) -> str:
    """
    Formata um valor float no padrão monetário brasileiro.

    Args:
        valor (float): Valor a ser formatado.

    Returns:
        str: Valor formatado como R$ 32.000,00
    """
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def gerar_pdf(resumo: dict, graficos: list[Path], titulo: str = "Relatório de Vendas", nome_arquivo: str = "relatorio_vendas.pdf") -> Path:
    """
    Gero o relatóro em PDF com resumo e gráficos.
    
    Args:
        resumo (dict): Dicionário com métricas gerais.
        graficos (list[Path]): Lista com caminhos dos gráficos gerados.
        titulo (str): Título do relatório.
        nome_arquivo (str): Nome do arquivo PDF gerado.

    Returns:
        Path: Caminho do PDF gerado.
    """
    caminho_pdf = PASTA_OUTPUT / "relatorio_vendas.pdf"

    doc = SimpleDocTemplate(
        str(caminho_pdf),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    estilos = getSampleStyleSheet()
    conteudo = []

    # Título
    titulo_pdf = Paragraph(titulo, estilos["Title"])
    conteudo.append(titulo_pdf)
    conteudo.append(Spacer(1, 0.5 * cm))

    # Data de geração
    data_geracao = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    subtitulo = Paragraph(f"Gerado em: {data_geracao}", estilos["Normal"])
    conteudo.append(subtitulo)
    conteudo.append(Spacer(1, 1 * cm))

    # Tabela de resumo
    conteudo.append(Paragraph("Resumo Geral", estilos["Heading2"]))
    conteudo.append(Spacer(1, 0.3 * cm))

    dados_tabela = [
        ["Métrica", "Valor"],
        ["Total de Vendas", str(resumo["total_vendas"])],
        ["Receita Total", formatar_moeda(resumo["total_receita"])],
        ["Média de Vendas por Mês", f"{resumo['media_vendas_mes']:.1f}"],
        ["Produto Mais Vendido", resumo["produto_mais_vendido"]],
    ]

    tabela = Table(dados_tabela, colWidths=[8 * cm, 8 * cm])
    tabela.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4C72B0")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ]))

    conteudo.append(tabela)
    conteudo.append(Spacer(1, 1 * cm))

    conteudo.append(Paragraph("Gráficos", estilos["Heading2"]))
    conteudo.append(Spacer(1, 0.3 * cm))

    for grafico in graficos:
        try:
            imagem = Image(str(grafico), width=15 * cm, height=7.5 * cm)
            conteudo.append(imagem)
            conteudo.append(Spacer(1, 0.5 * cm))
        except Exception as e:
            logger.error(f"Erro ao adicionar gráfico {grafico}: {e}")
    
    doc.build(conteudo)
    logger.info(f"PDF gerado em: {caminho_pdf}")
    return caminho_pdf