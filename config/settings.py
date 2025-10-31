import os

# Caminho base do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Versão atual do sistema
APP_VERSION = "1.0.0"

# Caminho para o arquivo de estilo visual
STYLE_PATH = os.path.join(BASE_DIR, "assets", "estilos.qss")

# Caminho para o logo da aplicação
LOGO_PATH = os.path.join(BASE_DIR, "assets", "logo.png")

def load_stylesheet(path=STYLE_PATH):
    """Carrega o arquivo de estilo QSS"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("Arquivo de estilo não encontrado.")
        return ""
