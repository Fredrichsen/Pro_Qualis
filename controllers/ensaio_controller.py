from models.ensaio import Ensaio
from models.compra import Compra
from models.veiculo import Veiculo
from models.empresa import Empresa
from models.database import session
from datetime import datetime

def avaliar_conformidade(compra_id, acidez_medida):
    compra = session.query(Compra).filter_by(id=int(compra_id)).first()
    if acidez_medida <= compra.acidez_acordada:
        return "OK"
    return "NOK"

def salvar_ensaio(lote_id, compra_id, acidez_medida, pureza, resultado, operador):
    ensaio = Ensaio(
        lote_id=int(lote_id),
        compra_id=int(compra_id),
        acidez_medida=acidez_medida,
        pureza=pureza,
        resultado=resultado,
        operador_id=1,  # Simples: operador fixo ou buscar por nome
        data=datetime.now()
    )
    session.add(ensaio)
    session.commit()

def listar_cargas_por_status():
    cargas = {
        "Aguardando": [],
        "Em análise": [],
        "Aprovadas": [],
        "Reprovadas": []
    }
    ensaios = session.query(Ensaio).all()
    for e in ensaios:
        compra = session.query(Compra).filter_by(id=e.compra_id).first()
        veiculo = session.query(Veiculo).filter_by(id=compra.veiculo_id).first()
        empresa = session.query(Empresa).filter_by(id=compra.empresa_id).first()
        status = e.resultado if e.resultado else "Em análise"
        cargas[status].append({
            "id": e.id,
            "empresa": empresa.nome,
            "placa": veiculo.placa
        })
    return cargas
