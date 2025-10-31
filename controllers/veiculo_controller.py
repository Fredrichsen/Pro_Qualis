from models.veiculo import Veiculo
from models.empresa import Empresa
from models.database import session

def salvar_veiculo(placa, tipo, motorista, empresa):
    empresa_obj = session.query(Empresa).filter_by(nome=empresa).first()
    veiculo = Veiculo(placa=placa, tipo=tipo, motorista=motorista, empresa_id=empresa_obj.id)
    session.add(veiculo)
    session.commit()

def listar_veiculos():
    return [v.placa for v in session.query(Veiculo).all()]
