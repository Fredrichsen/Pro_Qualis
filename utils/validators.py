import re

def validar_cnpj(cnpj):
    """Valida formato básico de CNPJ"""
    return bool(re.match(r"^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$", cnpj))

def validar_placa(placa):
    """Valida placa no padrão Mercosul"""
    return bool(re.match(r"^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$", placa))

def validar_percentual(valor):
    """Valida se é um número entre 0 e 100"""
    try:
        v = float(valor)
        return 0 <= v <= 100
    except ValueError:
        return False
