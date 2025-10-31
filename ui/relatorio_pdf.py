from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLineEdit, QPushButton, 
                               QLabel, QMessageBox, QHBoxLayout, QComboBox, 
                               QFileDialog, QScrollArea, QFrame)
from PySide6.QtCore import Qt
from services.pdf_generator import gerar_pdf
from models.ensaio import Ensaio
from models.database import session
import os

class RelatorioPDFWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Gerador de Relatório PDF")
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QWidget()
        header.setFixedHeight(90)
        header.setObjectName("pageHeader")
        header_layout = QVBoxLayout()
        header_layout.setContentsMargins(40, 25, 40, 25)
        
        titulo = QLabel("Gerador de Relatório PDF")
        titulo.setObjectName("pageTitle")
        header_layout.addWidget(titulo)
        
        subtitulo = QLabel("Crie relatórios profissionais dos ensaios realizados")
        subtitulo.setObjectName("pageSubtitle")
        header_layout.addWidget(subtitulo)
        header.setLayout(header_layout)
        main_layout.addWidget(header)

        # Content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)
        scroll.setObjectName("contentScroll")
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_layout.setContentsMargins(40, 30, 40, 30)
        
        form_card = QFrame()
        form_card.setObjectName("formCard")
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(40, 40, 40, 40)

        # Seleção de ensaio
        layout.addWidget(self.create_label("Ensaio para Relatório *"))
        self.ensaio_combo = self.create_combo()
        self.carregar_ensaios()
        layout.addWidget(self.ensaio_combo)

        # Nome do analista
        layout.addWidget(self.create_label("Analista Responsável *"))
        self.analista = self.create_input("Nome completo do analista")
        self.analista.setText("Admin")
        layout.addWidget(self.analista)

        # Local para salvar
        layout.addWidget(self.create_label("Local para Salvar *"))
        local_container = QWidget()
        local_layout = QHBoxLayout()
        local_layout.setContentsMargins(0, 0, 0, 0)
        local_layout.setSpacing(12)
        
        self.caminho = self.create_input("Caminho do arquivo PDF")
        self.caminho.setText(os.path.join(os.getcwd(), "relatorio_ensaio.pdf"))
        local_layout.addWidget(self.caminho)
        
        procurar_btn = QPushButton("📁 Procurar")
        procurar_btn.setObjectName("secondaryButton")
        procurar_btn.setFixedSize(120, 45)
        procurar_btn.setCursor(Qt.PointingHandCursor)
        procurar_btn.clicked.connect(self.escolher_local)
        local_layout.addWidget(procurar_btn)
        
        local_container.setLayout(local_layout)
        layout.addWidget(local_container)

        # Info card
        info_card = QWidget()
        info_card.setObjectName("infoCard")
        info_layout = QVBoxLayout()
        info_layout.setSpacing(10)
        info_layout.setContentsMargins(20, 20, 20, 20)
        
        info_icon = QLabel("ℹ️  Informação")
        info_icon.setObjectName("infoTitle")
        info_layout.addWidget(info_icon)
        
        info_text = QLabel("O relatório PDF incluirá todos os dados do ensaio selecionado, incluindo resultados de análises, dados do produto e assinatura digital do analista responsável.")
        info_text.setWordWrap(True)
        info_text.setObjectName("infoText")
        info_layout.addWidget(info_text)
        
        info_card.setLayout(info_layout)
        layout.addWidget(info_card)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.addStretch()
        
        cancelar_btn = QPushButton("Cancelar")
        cancelar_btn.setObjectName("secondaryButton")
        cancelar_btn.setFixedSize(130, 45)
        cancelar_btn.setCursor(Qt.PointingHandCursor)
        cancelar_btn.clicked.connect(self.close)
        
        gerar_btn = QPushButton("📥 Gerar PDF")
        gerar_btn.setObjectName("primaryButton")
        gerar_btn.setFixedSize(150, 45)
        gerar_btn.setCursor(Qt.PointingHandCursor)
        gerar_btn.clicked.connect(self.gerar)
        
        button_layout.addWidget(cancelar_btn)
        button_layout.addWidget(gerar_btn)
        layout.addLayout(button_layout)
        
        form_card.setLayout(layout)
        scroll_layout.addWidget(form_card)
        scroll_layout.addStretch()
        scroll_widget.setLayout(scroll_layout)
        scroll.setWidget(scroll_widget)
        main_layout.addWidget(scroll)

        self.setLayout(main_layout)

    def create_label(self, text):
        label = QLabel(text)
        label.setObjectName("formLabel")
        return label

    def create_input(self, placeholder):
        input_field = QLineEdit()
        input_field.setPlaceholderText(placeholder)
        input_field.setFixedHeight(45)
        input_field.setObjectName("formInput")
        return input_field

    def create_combo(self):
        combo = QComboBox()
        combo.setFixedHeight(45)
        combo.setObjectName("formCombo")
        return combo

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget { background-color: #ECF0F1; font-family: 'Segoe UI'; }
            #pageHeader { background: white; border-bottom: 1px solid #E0E0E0; }
            #pageTitle { font-size: 28px; font-weight: 300; color: #2C3E50; }
            #pageSubtitle { font-size: 14px; color: #7F8C8D; margin-top: 5px; }
            #contentScroll { background: transparent; border: none; }
            #formCard { background: white; border-radius: 12px; border: 1px solid #E8E8E8; }
            #formLabel { font-size: 14px; color: #2C3E50; font-weight: 600; }
            #formInput, #formCombo { font-size: 14px; padding: 0px 16px; border: 2px solid #E0E0E0;
                border-radius: 8px; background: #F9F9F9; color: #2C3E50; }
            #formInput:focus, #formCombo:focus { border: 2px solid #1ABC9C; background: white; }
            #formCombo::drop-down { border: none; width: 30px; }
            #formCombo::down-arrow { image: none; border-left: 5px solid transparent;
                border-right: 5px solid transparent; border-top: 6px solid #7F8C8D; margin-right: 10px; }
            #infoCard { background: #E8F8F5; border: 1px solid #A9DFBF; border-radius: 10px; }
            #infoTitle { color: #27AE60; font-weight: 700; font-size: 14px; }
            #infoText { color: #27AE60; font-size: 13px; line-height: 1.5; }
            #primaryButton { background: #1ABC9C; color: white; font-size: 15px;
                font-weight: 600; border: none; border-radius: 8px; }
            #primaryButton:hover { background: #16A085; }
            #secondaryButton { background: #ECF0F1; color: #2C3E50; font-size: 15px;
                font-weight: 600; border: 2px solid #BDC3C7; border-radius: 8px; }
            #secondaryButton:hover { background: #BDC3C7; }
        """)

    def carregar_ensaios(self):
        try:
            ensaios = session.query(Ensaio).all()
            self.ensaio_combo.clear()
            
            if not ensaios:
                self.ensaio_combo.addItem("⚠️ Nenhum ensaio encontrado")
            else:
                self.ensaio_combo.addItem("Selecione um ensaio...")
                for ensaio in ensaios:
                    texto = f"Ensaio #{ensaio.id} - {ensaio.data.strftime('%d/%m/%Y') if ensaio.data else 'Sem data'}"
                    self.ensaio_combo.addItem(texto, ensaio.id)
                    
        except Exception:
            self.ensaio_combo.addItem("❌ Erro ao carregar ensaios")

    def escolher_local(self):
        arquivo, _ = QFileDialog.getSaveFileName(
            self, "Salvar Relatório PDF", "relatorio_ensaio.pdf", "PDF Files (*.pdf)"
        )
        if arquivo:
            self.caminho.setText(arquivo)

    def gerar(self):
        if self.ensaio_combo.currentIndex() == 0 or "Nenhum" in self.ensaio_combo.currentText():
            QMessageBox.warning(self, "Aviso", "Selecione um ensaio válido.")
            return
        if not self.analista.text().strip():
            QMessageBox.warning(self, "Aviso", "Preencha o nome do analista.")
            return
        if not self.caminho.text().strip():
            QMessageBox.warning(self, "Aviso", "Escolha o local para salvar o PDF.")
            return

        try:
            ensaio_id = self.ensaio_combo.currentData()
            resultado = gerar_pdf(str(ensaio_id), self.analista.text().strip())
            
            if resultado:
                QMessageBox.information(self, "Sucesso", 
                    f"✓ Relatório PDF gerado com sucesso!\n\nSalvo em:\n{self.caminho.text()}")
                self.close()
            else:
                QMessageBox.warning(self, "Aviso", "Não foi possível gerar o relatório.")
                
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao gerar PDF:\n{str(e)}")
