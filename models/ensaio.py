from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from models.database import Base

class Ensaio(Base):
    __tablename__ = "ensaio"
    id = Column(Integer, primary_key=True)
    lote_id = Column(Integer, ForeignKey("lote.id"))
    compra_id = Column(Integer, ForeignKey("compra.id"))
    acidez_medida = Column(Float)
    pureza = Column(Float)
    resultado = Column(String)  # OK / NOK
    operador_id = Column(Integer, ForeignKey("usuario.id"))
    data = Column(DateTime)
