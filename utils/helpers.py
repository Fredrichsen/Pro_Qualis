from datetime import datetime

def formatar_data(data):
    """Formata datetime para dd/mm/yyyy"""
    return data.strftime("%d/%m/%Y")

def formatar_hora(data):
    """Formata datetime para hh:mm"""
    return data.strftime("%H:%M")

def gerar_codigo_lote(produto_nome):
    """Gera código de lote baseado no produto e data"""
    hoje = datetime.now()
    return f"{produto_nome[:3].upper()}-{hoje.strftime('%Y%m%d%H%M')}"
