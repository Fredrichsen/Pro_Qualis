from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from models.database import Base

class Compra(Base):
    __tablename__ = "compra"
    id = Column(Integer, primary_key=True)
    empresa_id = Column(Integer, ForeignKey("empresa.id"))
    veiculo_id = Column(Integer, ForeignKey("veiculo.id"))
    produto_id = Column(Integer, ForeignKey("produto.id"))
    acidez_acordada = Column(Float)
    data = Column(DateTime)
