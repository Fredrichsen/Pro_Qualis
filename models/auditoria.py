from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from models.database import Base

class Auditoria(Base):
    __tablename__ = "auditoria"
    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id"))
    acao = Column(String)
    data_hora = Column(DateTime)
