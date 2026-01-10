# Configuraciones generales del proyecto

USER_AGENT = "NewsAnalyzerBot/1.0 (+https://wiveb.com)"
TIMEOUT = 10  # Segundos para request

DATA_DIR = "data"
RAW_DIR = f"{DATA_DIR}/raw"
PROCESSED_DIR = f"{DATA_DIR}/processed"
RESULTS_DIR = f"{DATA_DIR}/relsuts"

# Numero maximo de noticias a recoger por fuente
MAX_ARTICLES_PER_SOURCE = 10