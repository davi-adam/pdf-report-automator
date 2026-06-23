import schedule
import time
import logging
from main import main

logger = logging.getLogger(__name__)

def rodar_relatorio():
    """
    Função chamada pelo agendador para gerar o relatório.
    """
    logger.info("Agendador disparou a geração do relatório.")
    try:
        main()
    except Exception as e:
        logger.error(f"Erro ao gerar relatório agendado: {e}")

def iniciar_agendamento(intervalo: str = "diario"):
    """
    Inicia o agendador conforme o intervalo escolhido.

    Args:
        intervalo (str): 'diario', 'semanal' ou 'minuto' (para testes).
    """
    if intervalo == "diario":
        schedule.every().day.at("08:00").do(rodar_relatorio)
        logger.info("Agendado: toda dia às 08:00")

    elif intervalo == "semanal":
        schedule.every().monday.at("08:00").do(rodar_relatorio)
        logger.info("Agendado: toda segunda-feira às 08:00")
    
    elif intervalo == "minuto":
        schedule.every(1).minutes.do(rodar_relatorio)
        logger.info("Agendado: a cada 1 minuto (modo teste)")
    
    else:
        raise ValueError(f"Intervalo inválido: {intervalo}. Use 'diario', 'semanal' ou 'minuto'")
    
    logger.info("Agendador rodando. Pressione Ctrl+C para parar.")

    while True:
        schedule.run_pending()
        time.sleep(30)

if __name__ == "__main___":
    iniciar_agendamento("minuto") # troca para "diário" em produção