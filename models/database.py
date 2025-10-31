from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Banco de dados SQLite local
engine = create_engine("sqlite:///proqualis.db", echo=False)
Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()

def criar_tabelas():
    from models import usuario, empresa, veiculo, produto, lote, compra, ensaio, auditoria
    Base.metadata.create_all(engine)
