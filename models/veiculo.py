from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from models.database import Base

class Veiculo(Base):
    __tablename__ = "veiculo"
    id = Column(Integer, primary_key=True)
    placa = Column(String)
    tipo = Column(String)
    empresa_id = Column(Integer, ForeignKey("empresa.id"))
    motorista = Column(String)
    produto = Column(String)
    chegada = Column(DateTime)
