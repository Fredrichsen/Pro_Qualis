from models.empresa import Empresa
from models.database import session

def salvar_empresa(nome, cnpj, endereco, responsavel):
    empresa = Empresa(nome=nome, cnpj=cnpj, endereco=endereco, responsavel=responsavel)
    session.add(empresa)
    session.commit()

def listar_empresas():
    return [e.nome for e in session.query(Empresa).all()]
