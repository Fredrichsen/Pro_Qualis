from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLineEdit, QPushButton, 
                               QLabel, QMessageBox, QHBoxLayout, QComboBox)
from PySide6.QtCore import Qt
from controllers.produto_controller import salvar_produto

class CadastroProdutoWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Cadastro de Produto")
        self.setFixedSize(600, 450)
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = QWidget()
        header.setFixedHeight(80)
        header.setStyleSheet("background: white; border-bottom: 1px solid #e5e7eb;")
        header_layout = QVBoxLayout()
        header_layout.setContentsMargins(30, 20, 30, 20)
        
        titulo = QLabel("📦 Cadastro de Produto")
        titulo.setStyleSheet("font-size: 24px; font-weight: 700; color: #111827;")
        header_layout.addWidget(titulo)
        
        subtitulo = QLabel("Adicione um novo produto ao sistema")
        subtitulo.setStyleSheet("font-size: 14px; color: #6b7280;")
        header_layout.addWidget(subtitulo)
        header.setLayout(header_layout)
        main_layout.addWidget(header)

        # Content
        content = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 40, 30, 40)

        # Nome
        layout.addWidget(self.create_label("Nome do Produto *"))
        self.nome = self.create_input("Ex: Óleo Diesel S10")
        layout.addWidget(self.nome)

        # Tipo
        layout.addWidget(self.create_label("Tipo do Produto *"))
        self.tipo = QComboBox()
        self.tipo.addItems([
            "Selecione o tipo...",
            "Óleo Industrial",
            "Combustível",
            "Lubrificante",
            "Solvente",
            "Produto Químico",
            "Matéria Prima",
            "Outro"
        ])
        self.tipo.setFixedHeight(44)
        self.tipo.setStyleSheet("""
            QComboBox {
                font-size: 14px;
                padding: 0px 14px;
                border: 2px solid #e5e7eb;
                border-radius: 8px;
                background: #ffffff;
                color: #111827;
            }
            QComboBox:focus {
                border: 2px solid #3b82f6;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #6b7280;
                margin-right: 8px;
            }
        """)
        layout.addWidget(self.tipo)

        layout.addStretch()
        content.setLayout(layout)
        main_layout.addWidget(content)

        # Footer
        footer = QWidget()
        footer.setFixedHeight(80)
        footer.setStyleSheet("background: white; border-top: 1px solid #e5e7eb;")
        footer_layout = QHBoxLayout()
        footer_layout.setContentsMargins(30, 20, 30, 20)
        footer_layout.addStretch()
        
        cancelar_btn = QPushButton("Cancelar")
        cancelar_btn.setFixedSize(120, 40)
        cancelar_btn.setCursor(Qt.PointingHandCursor)
        cancelar_btn.setStyleSheet("""
            QPushButton {
                background: #f3f4f6;
                color: #374151;
                font-size: 14px;
                font-weight: 600;
                border: 1px solid #d1d5db;
                border-radius: 8px;
            }
            QPushButton:hover { background: #e5e7eb; }
        """)
        cancelar_btn.clicked.connect(self.close)
        
        salvar_btn = QPushButton("💾 Salvar")
        salvar_btn.setFixedSize(140, 40)
        salvar_btn.setCursor(Qt.PointingHandCursor)
        salvar_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3b82f6, stop:1 #2563eb);
                color: white;
                font-size: 14px;
                font-weight: 600;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2563eb, stop:1 #1d4ed8);
            }
        """)
        salvar_btn.clicked.connect(self.salvar)
        
        footer_layout.addWidget(cancelar_btn)
        footer_layout.addSpacing(12)
        footer_layout.addWidget(salvar_btn)
        footer.setLayout(footer_layout)
        main_layout.addWidget(footer)

        self.setLayout(main_layout)

    def create_label(self, text):
        label = QLabel(text)
        label.setStyleSheet("font-size: 13px; color: #374151; font-weight: 600;")
        return label

    def create_input(self, placeholder):
        input_field = QLineEdit()
        input_field.setPlaceholderText(placeholder)
        input_field.setFixedHeight(44)
        input_field.setStyleSheet("""
            QLineEdit {
                font-size: 14px;
                padding: 0px 14px;
                border: 2px solid #e5e7eb;
                border-radius: 8px;
                background: #ffffff;
                color: #111827;
            }
            QLineEdit:focus {
                border: 2px solid #3b82f6;
            }
        """)
        return input_field

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f9fafb;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
        """)

    def salvar(self):
        if not self.nome.text().strip():
            QMessageBox.warning(self, "Aviso", "Por favor, preencha o nome do produto.")
            self.nome.setFocus()
            return
            
        if self.tipo.currentIndex() == 0:
            QMessageBox.warning(self, "Aviso", "Por favor, selecione o tipo do produto.")
            self.tipo.setFocus()
            return

        try:
            salvar_produto(
                nome=self.nome.text().strip(),
                tipo=self.tipo.currentText()
            )
            QMessageBox.information(self, "Sucesso", "✓ Produto cadastrado com sucesso!")
            self.limpar_campos()
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao salvar produto: {str(e)}")

    def limpar_campos(self):
        self.nome.clear()
        self.tipo.setCurrentIndex(0)
        self.nome.setFocus()