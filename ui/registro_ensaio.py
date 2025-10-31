from PySide6.QtWidgets import (QWidget, QVBoxLayout, QComboBox, QLineEdit, 
                               QPushButton, QLabel, QHBoxLayout, QScrollArea, 
                               QMessageBox, QTextEdit, QFrame)
from PySide6.QtCore import Qt
from controllers.ensaio_controller import salvar_ensaio, avaliar_conformidade
from controllers.compra_controller import listar_compras
from controllers.produto_controller import listar_lotes

class RegistroEnsaioWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Registro de Ensaio")
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = QWidget()
        header.setFixedHeight(90)
        header.setObjectName("pageHeader")
        header_layout = QVBoxLayout()
        header_layout.setContentsMargins(40, 25, 40, 25)
        
        titulo = QLabel("Registro de Ensaio Laboratorial")
        titulo.setObjectName("pageTitle")
        header_layout.addWidget(titulo)
        
        subtitulo = QLabel("Documente os resultados das análises realizadas")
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
        
        # Form Card
        form_card = QFrame()
        form_card.setObjectName("formCard")
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(40, 40, 40, 40)

        # Lote
        layout.addWidget(self.create_label("Lote do Produto *"))
        self.lote = self.create_combo()
        try:
            lotes = listar_lotes()
            if lotes:
                self.lote.addItem("Selecione o lote...")
                self.lote.addItems(lotes)
            else:
                self.lote.addItem("⚠️ Nenhum lote cadastrado")
        except:
            self.lote.addItem("❌ Erro ao carregar")
        layout.addWidget(self.lote)

        # Compra
        layout.addWidget(self.create_label("Compra Associada *"))
        self.compra = self.create_combo()
        try:
            compras = listar_compras()
            if compras:
                self.compra.addItem("Selecione a compra...")
                self.compra.addItems(compras)
            else:
                self.compra.addItem("⚠️ Nenhuma compra cadastrada")
        except:
            self.compra.addItem("❌ Erro ao carregar")
        layout.addWidget(self.compra)

        # Grid para campos numéricos
        grid_container = QWidget()
        grid_layout = QHBoxLayout()
        grid_layout.setSpacing(20)
        
        # Acidez
        acidez_container = QVBoxLayout()
        acidez_container.addWidget(self.create_label("Acidez Medida (%) *"))
        self.acidez = self.create_input("Ex: 0.48")
        acidez_container.addWidget(self.acidez)
        grid_layout.addLayout(acidez_container)
        
        # Pureza
        pureza_container = QVBoxLayout()
        pureza_container.addWidget(self.create_label("Pureza (%) *"))
        self.pureza = self.create_input("Ex: 99.5")
        pureza_container.addWidget(self.pureza)
        grid_layout.addLayout(pureza_container)
        
        grid_container.setLayout(grid_layout)
        layout.addWidget(grid_container)

        # Operador
        layout.addWidget(self.create_label("Operador Responsável *"))
        self.operador = self.create_input("Nome completo do analista")
        self.operador.setText("Admin")
        layout.addWidget(self.operador)

        # Observações
        layout.addWidget(self.create_label("Observações"))
        self.observacoes = QTextEdit()
        self.observacoes.setPlaceholderText("Observações adicionais sobre o ensaio...")
        self.observacoes.setMaximumHeight(120)
        self.observacoes.setObjectName("textArea")
        layout.addWidget(self.observacoes)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.addStretch()
        
        cancelar_btn = QPushButton("Cancelar")
        cancelar_btn.setObjectName("secondaryButton")
        cancelar_btn.setFixedSize(130, 45)
        cancelar_btn.setCursor(Qt.PointingHandCursor)
        cancelar_btn.clicked.connect(self.close)
        
        salvar_btn = QPushButton("Registrar Ensaio")
        salvar_btn.setObjectName("primaryButton")
        salvar_btn.setFixedSize(170, 45)
        salvar_btn.setCursor(Qt.PointingHandCursor)
        salvar_btn.clicked.connect(self.salvar)
        
        button_layout.addWidget(cancelar_btn)
        button_layout.addWidget(salvar_btn)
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
            
            #pageSubtitle {
                font-size: 14px;
                color: #7F8C8D;
                margin-top: 5px;
            }
            
            #contentScroll {
                background: transparent;
                border: none;
            }
            
            #formCard {
                background: white;
                border-radius: 12px;
                border: 1px solid #E8E8E8;
            }
            
            #formLabel {
                font-size: 14px;
                color: #2C3E50;
                font-weight: 600;
                margin-bottom: 8px;
            }
            
            #formInput, #formCombo {
                font-size: 14px;
                padding: 0px 16px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background: #F9F9F9;
                color: #2C3E50;
            }
            
            #formInput:focus, #formCombo:focus {
                border: 2px solid #1ABC9C;
                background: white;
            }
            
            #formCombo::drop-down {
                border: none;
                width: 30px;
            }
            
            #formCombo::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #7F8C8D;
                margin-right: 10px;
            }
            
            #textArea {
                font-size: 14px;
                padding: 12px 16px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background: #F9F9F9;
                color: #2C3E50;
            }
            
            #textArea:focus {
                border: 2px solid #1ABC9C;
                background: white;
            }
            
            #primaryButton {
                background: #1ABC9C;
                color: white;
                font-size: 15px;
                font-weight: 600;
                border: none;
                border-radius: 8px;
            }
            
            #primaryButton:hover {
                background: #16A085;
            }
            
            #secondaryButton {
                background: #ECF0F1;
                color: #2C3E50;
                font-size: 15px;
                font-weight: 600;
                border: 2px solid #BDC3C7;
                border-radius: 8px;
            }
            
            #secondaryButton:hover {
                background: #BDC3C7;
            }
        """)

    def salvar(self):
        if self.lote.currentIndex() == 0 or "Nenhum" in self.lote.currentText():
            QMessageBox.warning(self, "Aviso", "Selecione um lote válido.")
            return
        if self.compra.currentIndex() == 0 or "Nenhuma" in self.compra.currentText():
            QMessageBox.warning(self, "Aviso", "Selecione uma compra válida.")
            return
        if not self.acidez.text().strip():
            QMessageBox.warning(self, "Aviso", "Preencha a acidez medida.")
            return
        if not self.pureza.text().strip():
            QMessageBox.warning(self, "Aviso", "Preencha a pureza.")
            return
        if not self.operador.text().strip():
            QMessageBox.warning(self, "Aviso", "Preencha o nome do operador.")
            return

        try:
            resultado = avaliar_conformidade(
                compra_id=self.compra.currentText(),
                acidez_medida=float(self.acidez.text())
            )
            salvar_ensaio(
                lote_id=self.lote.currentText(),
                compra_id=self.compra.currentText(),
                acidez_medida=float(self.acidez.text()),
                pureza=float(self.pureza.text()),
                resultado=resultado,
                operador=self.operador.text()
            )
            QMessageBox.information(self, "Sucesso", "✓ Ensaio registrado com sucesso!")
            self.close()
        except ValueError:
            QMessageBox.warning(self, "Erro", "Valores numéricos inválidos.")
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao registrar: {str(e)}")