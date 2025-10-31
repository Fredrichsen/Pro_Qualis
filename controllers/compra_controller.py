from models.compra import Compra
from models.empresa import Empresa
from models.veiculo import Veiculo
from models.produto import Produto
from models.database import session
from datetime import datetime

def salvar_compra(empresa, veiculo, produto, acidez_acordada):
    empresa_obj = session.query(Empresa).filter_by(nome=empresa).first()
    veiculo_obj = session.query(Veiculo).filter_by(placa=veiculo).first()
    produto_obj = session.query(Produto).filter_by(nome=produto).first()
    compra = Compra(
        empresa_id=empresa_obj.id,
        veiculo_id=veiculo_obj.id,
        produto_id=produto_obj.id,
        acidez_acordada=acidez_acordada,
        data=datetime.now()
    )
    session.add(compra)
    session.commit()

def listar_compras():
    return [str(c.id) for c in session.query(Compra).all()]
