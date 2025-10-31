from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from models.database import Base

class Lote(Base):
    __tablename__ = "lote"
    id = Column(Integer, primary_key=True)
    produto_id = Column(Integer, ForeignKey("produto.id"))
    codigo = Column(String)
    data_fabricacao = Column(DateTime)
