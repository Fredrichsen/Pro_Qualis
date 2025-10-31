import json
import os

def carregar_avisos():
    caminho = os.path.join("config", "avisos.json")
    if not os.path.exists(caminho):
        return []

    with open(caminho, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []
