from models.produto import Produto
from models.lote import Lote
from models.database import session

def salvar_produto(nome, tipo):
    produto = Produto(nome=nome, tipo=tipo)
    session.add(produto)
    session.commit()

def listar_produtos():
    return [p.nome for p in session.query(Produto).all()]

def listar_lotes():
    return [str(l.id) for l in session.query(Lote).all()]
