from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLineEdit, QPushButton, 
                               QLabel, QMessageBox, QHBoxLayout, QComboBox, QFrame)
from PySide6.QtCore import Qt
from controllers.produto_controller import salvar_produto

class CadastroProdutoWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Cadastro de Produto")
        self.setup_ui()
        self.apply_modern_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QWidget()
        header.setFixedHeight(90)
        header.setObjectName("pageHeader")
        header_layout = QVBoxLayout()
        header_layout.setContentsMargins(40, 25, 40, 25)
        
        titulo = QLabel("Cadastro de Produto")
        titulo.setObjectName("pageTitle")
        header_layout.addWidget(titulo)
        
        subtitulo = QLabel("Adicione um novo produto ao sistema")
        subtitulo.setObjectName("pageSubtitle")
        header_layout.addWidget(subtitulo)
        header.setLayout(header_layout)
        main_layout.addWidget(header)

        # Content
        content = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(40, 30, 40, 30)
        
        form_card = QFrame()
        form_card.setObjectName("formCard")
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(40, 40, 40, 40)

        # Nome
        layout.addWidget(self.create_label("Nome do Produto *"))
        self.nome = self.create_input("Ex: Óleo Diesel S10")
        layout.addWidget(self.nome)

        # Tipo
        layout.addWidget(self.create_label("Tipo do Produto *"))
        self.tipo = QComboBox()
        self.tipo.addItems([
            "Selecione o tipo...", "Óleo Industrial", "Combustível",
            "Lubrificante", "Solvente", "Produto Químico", "Matéria Prima", "Outro"
        ])
        self.tipo.setFixedHeight(45)
        self.tipo.setObjectName("formCombo")
        layout.addWidget(self.tipo)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.addStretch()
        
        cancelar_btn = QPushButton("Cancelar")
        cancelar_btn.setObjectName("secondaryButton")
        cancelar_btn.setFixedSize(130, 45)
        cancelar_btn.setCursor(Qt.PointingHandCursor)
        cancelar_btn.clicked.connect(self.close)
        
        salvar_btn = QPushButton("Salvar Produto")
        salvar_btn.setObjectName("primaryButton")
        salvar_btn.setFixedSize(160, 45)
        salvar_btn.setCursor(Qt.PointingHandCursor)
        salvar_btn.clicked.connect(self.salvar)
        
        button_layout.addWidget(cancelar_btn)
        button_layout.addWidget(salvar_btn)
        layout.addLayout(button_layout)
        
        form_card.setLayout(layout)
        content_layout.addWidget(form_card)
        content_layout.addStretch()
        content.setLayout(content_layout)
        main_layout.addWidget(content)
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

    def apply_modern_styles(self):
        self.setStyleSheet("""
            QWidget { background-color: #ECF0F1; font-family: 'Segoe UI'; }
            #pageHeader { background: white; border-bottom: 1px solid #E0E0E0; }
            #pageTitle { font-size: 28px; font-weight: 300; color: #2C3E50; }
            #pageSubtitle { font-size: 14px; color: #7F8C8D; margin-top: 5px; }
            #formCard { background: white; border-radius: 12px; border: 1px solid #E8E8E8; }
            #formLabel { font-size: 14px; color: #2C3E50; font-weight: 600; }
            #formInput, #formCombo { font-size: 14px; padding: 0px 16px; border: 2px solid #E0E0E0;
                border-radius: 8px; background: #F9F9F9; color: #2C3E50; }
            #formInput:focus, #formCombo:focus { border: 2px solid #1ABC9C; background: white; }
            #formCombo::drop-down { border: none; width: 30px; }
            #formCombo::down-arrow { image: none; border-left: 5px solid transparent;
                border-right: 5px solid transparent; border-top: 6px solid #7F8C8D; margin-right: 10px; }
            #primaryButton { background: #1ABC9C; color: white; font-size: 15px;
                font-weight: 600; border: none; border-radius: 8px; }
            #primaryButton:hover { background: #16A085; }
            #secondaryButton { background: #ECF0F1; color: #2C3E50; font-size: 15px;
                font-weight: 600; border: 2px solid #BDC3C7; border-radius: 8px; }
            #secondaryButton:hover { background: #BDC3C7; }
        """)

    def salvar(self):
        if not self.nome.text().strip():
            QMessageBox.warning(self, "Aviso", "Preencha o nome do produto.")
            return
        if self.tipo.currentIndex() == 0:
            QMessageBox.warning(self, "Aviso", "Selecione o tipo do produto.")
            return

        try:
            salvar_produto(nome=self.nome.text().strip(), tipo=self.tipo.currentText())
            QMessageBox.information(self, "Sucesso", "✓ Produto cadastrado!")
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro: {str(e)}")
