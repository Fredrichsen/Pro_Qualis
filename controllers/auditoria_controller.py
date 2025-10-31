from models.ensaio import Ensaio
from models.produto import Produto
from models.lote import Lote
from models.database import session

def buscar_historico(filtro):
    resultados = []
    ensaios = session.query(Ensaio).all()
    for e in ensaios:
        lote = session.query(Lote).filter_by(id=e.lote_id).first()
        produto = session.query(Produto).filter_by(id=lote.produto_id).first()
        if filtro.lower() in produto.nome.lower():
            resultados.append({
                "data": e.data.strftime("%d/%m/%Y"),
                "produto": produto.nome,
                "resultado": e.resultado
            })
    return resultados
