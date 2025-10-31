from PySide6.QtWidgets import (QWidget, QVBoxLayout, QComboBox, QLineEdit, 
                               QPushButton, QLabel, QHBoxLayout, QScrollArea, QMessageBox, QFrame)
from PySide6.QtCore import Qt
from controllers.compra_controller import salvar_compra
from controllers.empresa_controller import listar_empresas
from controllers.veiculo_controller import listar_veiculos
from controllers.produto_controller import listar_produtos

class RegistroCompraWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Registro de Compra")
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
        
        titulo = QLabel("Registro de Compra")
        titulo.setObjectName("pageTitle")
        header_layout.addWidget(titulo)
        
        subtitulo = QLabel("Registre uma nova transação comercial")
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

        # Empresa
        layout.addWidget(self.create_label("Empresa Fornecedora *"))
        self.empresa = self.create_combo()
        try:
            empresas = listar_empresas()
            if empresas:
                self.empresa.addItem("Selecione a empresa...")
                self.empresa.addItems(empresas)
            else:
                self.empresa.addItem("⚠️ Nenhuma empresa cadastrada")
        except:
            self.empresa.addItem("❌ Erro ao carregar")
        layout.addWidget(self.empresa)

        # Veículo
        layout.addWidget(self.create_label("Veículo de Transporte *"))
        self.veiculo = self.create_combo()
        try:
            veiculos = listar_veiculos()
            if veiculos:
                self.veiculo.addItem("Selecione o veículo...")
                self.veiculo.addItems(veiculos)
            else:
                self.veiculo.addItem("⚠️ Nenhum veículo cadastrado")
        except:
            self.veiculo.addItem("❌ Erro ao carregar")
        layout.addWidget(self.veiculo)

        # Produto
        layout.addWidget(self.create_label("Produto Adquirido *"))
        self.produto = self.create_combo()
        try:
            produtos = listar_produtos()
            if produtos:
                self.produto.addItem("Selecione o produto...")
                self.produto.addItems(produtos)
            else:
                self.produto.addItem("⚠️ Nenhum produto cadastrado")
        except:
            self.produto.addItem("❌ Erro ao carregar")
        layout.addWidget(self.produto)

        # Acidez
        layout.addWidget(self.create_label("Acidez Acordada (%) *"))
        self.acidez = self.create_input("Ex: 0.5")
        self.acidez.setMaximumWidth(200)
        layout.addWidget(self.acidez)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.addStretch()
        
        cancelar_btn = QPushButton("Cancelar")
        cancelar_btn.setObjectName("secondaryButton")
        cancelar_btn.setFixedSize(130, 45)
        cancelar_btn.setCursor(Qt.PointingHandCursor)
        cancelar_btn.clicked.connect(self.close)
        
        salvar_btn = QPushButton("Registrar Compra")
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

    def apply_modern_styles(self):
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
            #primaryButton { background: #1ABC9C; color: white; font-size: 15px;
                font-weight: 600; border: none; border-radius: 8px; }
            #primaryButton:hover { background: #16A085; }
            #secondaryButton { background: #ECF0F1; color: #2C3E50; font-size: 15px;
                font-weight: 600; border: 2px solid #BDC3C7; border-radius: 8px; }
            #secondaryButton:hover { background: #BDC3C7; }
        """)

    def salvar(self):
        if self.empresa.currentIndex() == 0 or "Nenhuma" in self.empresa.currentText():
            QMessageBox.warning(self, "Aviso", "Selecione uma empresa válida.")
            return
        if self.veiculo.currentIndex() == 0 or "Nenhum" in self.veiculo.currentText():
            QMessageBox.warning(self, "Aviso", "Selecione um veículo válido.")
            return
        if self.produto.currentIndex() == 0 or "Nenhum" in self.produto.currentText():
            QMessageBox.warning(self, "Aviso", "Selecione um produto válido.")
            return
        if not self.acidez.text().strip():
            QMessageBox.warning(self, "Aviso", "Preencha a acidez acordada.")
            return

        try:
            salvar_compra(
                empresa=self.empresa.currentText(),
                veiculo=self.veiculo.currentText(),
                produto=self.produto.currentText(),
                acidez_acordada=float(self.acidez.text())
            )
            QMessageBox.information(self, "Sucesso", "✓ Compra registrada!")
            self.close()
        except ValueError:
            QMessageBox.warning(self, "Erro", "Acidez deve ser um número válido.")
