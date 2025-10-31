from sqlalchemy import Column, Integer, String
from models.database import Base

class Usuario(Base):
    __tablename__ = "usuario"
    id = Column(Integer, primary_key=True)
    nome = Column(String, unique=True)
    senha_hash = Column(String)
    perfil = Column(String)  # admin, operador
