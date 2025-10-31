from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QLineEdit, 
                               QPushButton, QMessageBox, QHBoxLayout, QScrollArea, QFrame)
from PySide6.QtCore import Qt
from controllers.empresa_controller import salvar_empresa

class CadastroEmpresaWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Cadastro de Empresa")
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
        
        titulo = QLabel("Cadastro de Empresa")
        titulo.setObjectName("pageTitle")
        header_layout.addWidget(titulo)
        
        subtitulo = QLabel("Preencha as informações da empresa para cadastro no sistema")
        subtitulo.setObjectName("pageSubtitle")
        header_layout.addWidget(subtitulo)
        header.setLayout(header_layout)
        main_layout.addWidget(header)

        # Content Card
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
        form_layout = QVBoxLayout()
        form_layout.setContentsMargins(40, 40, 40, 40)
        form_layout.setSpacing(25)

        # Nome da Empresa
        form_layout.addWidget(self.create_label("Nome da Empresa *"))
        self.nome = self.create_input("Ex: Petróleo Brasileiro S.A.")
        form_layout.addWidget(self.nome)

        # CNPJ
        form_layout.addWidget(self.create_label("CNPJ *"))
        self.cnpj = self.create_input("00.000.000/0000-00")
        self.cnpj.setMaximumWidth(300)
        form_layout.addWidget(self.cnpj)

        # Endereço
        form_layout.addWidget(self.create_label("Endereço Completo"))
        self.endereco = self.create_input("Rua, número, bairro, cidade - UF")
        form_layout.addWidget(self.endereco)

        # Responsável
        form_layout.addWidget(self.create_label("Responsável Comercial"))
        self.responsavel = self.create_input("Nome do responsável")
        self.responsavel.setMaximumWidth(400)
        form_layout.addWidget(self.responsavel)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.addStretch()
        
        cancelar_btn = QPushButton("Cancelar")
        cancelar_btn.setObjectName("secondaryButton")
        cancelar_btn.setFixedSize(130, 45)
        cancelar_btn.setCursor(Qt.PointingHandCursor)
        cancelar_btn.clicked.connect(self.close)
        
        salvar_btn = QPushButton("Salvar Empresa")
        salvar_btn.setObjectName("primaryButton")
        salvar_btn.setFixedSize(160, 45)
        salvar_btn.setCursor(Qt.PointingHandCursor)
        salvar_btn.clicked.connect(self.salvar)
        
        button_layout.addWidget(cancelar_btn)
        button_layout.addWidget(salvar_btn)
        form_layout.addLayout(button_layout)
        
        form_card.setLayout(form_layout)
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
            
            #formInput {
                font-size: 14px;
                padding: 0px 16px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background: #F9F9F9;
                color: #2C3E50;
            }
            
            #formInput:focus {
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
        if not self.nome.text().strip():
            QMessageBox.warning(self, "Aviso", "Por favor, preencha o nome da empresa.")
            self.nome.setFocus()
            return
            
        if not self.cnpj.text().strip():
            QMessageBox.warning(self, "Aviso", "Por favor, preencha o CNPJ.")
            self.cnpj.setFocus()
            return

        try:
            salvar_empresa(
                nome=self.nome.text().strip(),
                cnpj=self.cnpj.text().strip(),
                endereco=self.endereco.text().strip(),
                responsavel=self.responsavel.text().strip()
            )
            QMessageBox.information(self, "Sucesso", "✓ Empresa cadastrada com sucesso!")
            self.limpar_campos()
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao salvar empresa: {str(e)}")

    def limpar_campos(self):
        self.nome.clear()
        self.cnpj.clear()
        self.endereco.clear()
        self.responsavel.clear()
        self.nome.setFocus()