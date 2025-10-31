import requests
from config.settings import APP_VERSION

def verificar_versao():
    try:
        resposta = requests.get("https://api.proqualis.com/versao")
        if resposta.status_code == 200:
            versao_remota = resposta.json().get("versao")
            return versao_remota != APP_VERSION
    except:
        return False

def atualizar_sistema():
    try:
        resposta = requests.get("https://api.proqualis.com/atualizacao.zip")
        with open("atualizacao.zip", "wb") as f:
            f.write(resposta.content)
        # Aqui você pode implementar a extração e substituição dos arquivos
        return True
    except:
        return False
