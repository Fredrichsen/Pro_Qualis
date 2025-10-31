from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from models.database import session
from models.ensaio import Ensaio
from models.compra import Compra
from models.empresa import Empresa
from models.veiculo import Veiculo
from models.produto import Produto
import datetime

def gerar_pdf(ensaio_id, analista):
    ensaio = session.query(Ensaio).filter_by(id=int(ensaio_id)).first()
    compra = session.query(Compra).filter_by(id=ensaio.compra_id).first()
    empresa = session.query(Empresa).filter_by(id=compra.empresa_id).first()
    veiculo = session.query(Veiculo).filter_by(id=compra.veiculo_id).first()
    produto = session.query(Produto).filter_by(id=compra.produto_id).first()

    nome_arquivo = f"Relatorio_ensaio_{ensaio_id}.pdf"
    c = canvas.Canvas(nome_arquivo, pagesize=A4)
    c.setFont("Helvetica", 12)

    c.drawString(50, 800, "Relatório Técnico - ProQualis")
    c.drawString(50, 780, f"Data: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}")
    c.drawString(50, 760, f"Analista: {analista}")
    c.drawString(50, 740, f"Empresa: {empresa.nome}")
    c.drawString(50, 720, f"Veículo: {veiculo.placa}")
    c.drawString(50, 700, f"Produto: {produto.nome}")
    c.drawString(50, 680, f"Acidez acordada: {compra.acidez_acordada:.2f}%")
    c.drawString(50, 660, f"Acidez medida: {ensaio.acidez_medida:.2f}%")
    c.drawString(50, 640, f"Pureza: {ensaio.pureza:.2f}%")
    c.drawString(50, 620, f"Resultado: {ensaio.resultado}")

    c.drawString(50, 580, "Assinatura digital:")
    c.drawString(50, 560, f"{analista} - {datetime.datetime.now().strftime('%d/%m/%Y')}")

    c.save()
