from sqlalchemy import Column, Integer, String
from models.database import Base

class Produto(Base):
    __tablename__ = "produto"
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    tipo = Column(String)
