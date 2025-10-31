from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTableWidget, 
                               QTableWidgetItem, QHBoxLayout, QLineEdit, QPushButton, QHeaderView)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from models.ensaio import Ensaio
from models.compra import Compra
from models.empresa import Empresa
from models.veiculo import Veiculo
from models.produto import Produto
from models.database import session

class HistoricoWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Histórico de Ensaios")
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = QWidget()
        header.setObjectName("pageHeader")
        header_layout = QVBoxLayout()
        header_layout.setContentsMargins(40, 25, 40, 25)
        header_layout.setSpacing(16)
        
        # Título
        titulo_layout = QHBoxLayout()
        titulo = QLabel("Histórico de Ensaios")
        titulo.setObjectName("pageTitle")
        titulo_layout.addWidget(titulo)
        titulo_layout.addStretch()
        
        # Botão atualizar
        refresh_btn = QPushButton("🔄 Atualizar")
        refresh_btn.setObjectName("refreshButton")
        refresh_btn.setFixedSize(130, 40)
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.clicked.connect(self.carregar_historico)
        titulo_layout.addWidget(refresh_btn)
        header_layout.addLayout(titulo_layout)
        
        # Search bar
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Buscar por empresa, veículo ou produto...")
        self.search_input.setFixedHeight(45)
        self.search_input.setObjectName("searchInput")
        header_layout.addWidget(self.search_input)
        
        header.setLayout(header_layout)
        main_layout.addWidget(header)

        # Table Container
        table_container = QWidget()
        table_container.setObjectName("tableContainer")
        table_layout = QVBoxLayout()
        table_layout.setContentsMargins(40, 30, 40, 30)
        
        self.tabela = QTableWidget()
        self.tabela.setColumnCount(7)
        self.tabela.setHorizontalHeaderLabels([
            "ID", "Data/Hora", "Empresa", "Veículo", "Produto", "Resultado", "Operador"
        ])
        
        self.tabela.setObjectName("historyTable")
        
        # Configurar colunas
        header = self.tabela.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.Stretch)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents)
        
        self.tabela.verticalHeader().setVisible(False)
        self.tabela.setAlternatingRowColors(True)
        self.tabela.setSelectionBehavior(QTableWidget.SelectRows)
        
        table_layout.addWidget(self.tabela)
        table_container.setLayout(table_layout)
        main_layout.addWidget(table_container)
        
        self.setLayout(main_layout)
        self.carregar_historico()

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #ECF0F1;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
            
            #pageHeader {
                background: white;
                border-bottom: 1px solid #E0E0E0;
            }
            
            #pageTitle {
                font-size: 28px;
                font-weight: 300;
                color: #2C3E50;
            }
            
            #refreshButton {
                background: #1ABC9C;
                color: white;
                font-size: 14px;
                font-weight: 600;
                border: none;
                border-radius: 8px;
            }
            
            #refreshButton:hover {
                background: #16A085;
            }
            
            #searchInput {
                font-size: 14px;
                padding: 0px 20px;
                border: 2px solid #E0E0E0;
                border-radius: 22px;
                background: #F9F9F9;
                color: #2C3E50;
            }
            
            #searchInput:focus {
                border: 2px solid #1ABC9C;
                background: white;
            }
            
            #tableContainer {
                background: white;
                border-radius: 12px;
                margin: 0px 30px 30px 30px;
            }
            
            #historyTable {
                background-color: white;
                border: none;
                gridline-color: #ECF0F1;
                font-size: 13px;
                border-radius: 12px;
            }
            
            #historyTable::item {
                padding: 14px 10px;
                border-bottom: 1px solid #ECF0F1;
            }
            
            #historyTable::item:selected {
                background-color: #E8F8F5;
                color: #2C3E50;
            }
            
            #historyTable::item:hover {
                background-color: #F8F9FA;
            }
            
            QHeaderView::section {
                background-color: #F8F9FA;
                color: #2C3E50;
                padding: 16px 10px;
                border: none;
                border-bottom: 2px solid #E0E0E0;
                font-weight: 700;
                font-size: 13px;
                text-align: left;
            }
            
            #historyTable::item:alternate {
                background-color: #FAFAFA;
            }
        """)

    def carregar_historico(self):
        ensaios = session.query(Ensaio).all()
        self.tabela.setRowCount(len(ensaios))

        for row, ensaio in enumerate(ensaios):
            compra = session.query(Compra).filter_by(id=ensaio.compra_id).first()
            empresa = session.query(Empresa).filter_by(id=compra.empresa_id).first() if compra else None
            veiculo = session.query(Veiculo).filter_by(id=compra.veiculo_id).first() if compra else None
            produto = session.query(Produto).filter_by(id=compra.produto_id).first() if compra else None

            # ID
            id_item = QTableWidgetItem(f"#{ensaio.id}")
            id_item.setForeground(QColor("#7F8C8D"))
            self.tabela.setItem(row, 0, id_item)
            
            # Data
            data_item = QTableWidgetItem(ensaio.data.strftime("%d/%m/%Y %H:%M") if ensaio.data else "")
            self.tabela.setItem(row, 1, data_item)
            
            # Empresa
            self.tabela.setItem(row, 2, QTableWidgetItem(empresa.nome if empresa else "N/A"))
            
            # Veículo
            placa_item = QTableWidgetItem(veiculo.placa if veiculo else "N/A")
            self.tabela.setItem(row, 3, placa_item)
            
            # Produto
            self.tabela.setItem(row, 4, QTableWidgetItem(produto.nome if produto else "N/A"))
            
            # Resultado
            resultado = ensaio.resultado or "Pendente"
            resultado_item = QTableWidgetItem(resultado)
            if "Aprovad" in resultado:
                resultado_item.setForeground(QColor("#27AE60"))
            elif "Reprovad" in resultado:
                resultado_item.setForeground(QColor("#E74C3C"))
            else:
                resultado_item.setForeground(QColor("#F39C12"))
            self.tabela.setItem(row, 5, resultado_item)
            
            # Operador
            self.tabela.setItem(row, 6, QTableWidgetItem("Admin"))