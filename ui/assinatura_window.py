from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QFrame
from PySide6.QtCore import Qt
from controllers.auth_controller import validar_assinatura

class AssinaturaWindow(QWidget):
    def __init__(self, ensaio_id):
        super().__init__()
        self.setWindowTitle("Assinatura Digital")
        self.setFixedSize(480, 380)
        self.ensaio_id = ensaio_id
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Card principal
        card = QFrame()
        card.setObjectName("signatureCard")
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(25)

        # Ícone e título
        titulo = QLabel("🔐 Assinatura Digital")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setObjectName("signatureTitle")
        layout.addWidget(titulo)

        subtitulo = QLabel("Confirme sua identidade para assinar o documento")
        subtitulo.setAlignment(Qt.AlignCenter)
        subtitulo.setWordWrap(True)
        subtitulo.setObjectName("signatureSubtitle")
        layout.addWidget(subtitulo)

        # Separador
        separator = QFrame()
        separator.setFixedHeight(1)
        separator.setStyleSheet("background: #E0E0E0; margin: 10px 0px;")
        layout.addWidget(separator)

        # Campo nome
        nome_label = QLabel("Nome do Analista")
        nome_label.setObjectName("fieldLabel")
        layout.addWidget(nome_label)

        self.nome = QLineEdit()
        self.nome.setPlaceholderText("Digite seu nome completo")
        self.nome.setFixedHeight(45)
        self.nome.setObjectName("signatureInput")
        layout.addWidget(self.nome)

        # Campo senha
        senha_label = QLabel("Senha de Autenticação")
        senha_label.setObjectName("fieldLabel")
        layout.addWidget(senha_label)

        self.senha = QLineEdit()
        self.senha.setPlaceholderText("Digite sua senha")
        self.senha.setEchoMode(QLineEdit.Password)
        self.senha.setFixedHeight(45)
        self.senha.setObjectName("signatureInput")
        layout.addWidget(self.senha)

        # Botão assinar
        assinar_btn = QPushButton("✓ Assinar Documento")
        assinar_btn.setFixedHeight(48)
        assinar_btn.setCursor(Qt.PointingHandCursor)
        assinar_btn.setObjectName("signatureButton")
        assinar_btn.clicked.connect(self.assinar)
        layout.addWidget(assinar_btn)

        card.setLayout(layout)
        main_layout.addWidget(card)
        self.setLayout(main_layout)

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #ECF0F1;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
            
            #signatureCard {
                background: white;
                border-radius: 16px;
                border: 1px solid #E0E0E0;
                margin: 20px;
            }
            
            #signatureTitle {
                font-size: 26px;
                font-weight: 700;
                color: #2C3E50;
            }
            
            #signatureSubtitle {
                font-size: 14px;
                color: #7F8C8D;
                margin-bottom: 10px;
            }
            
            #fieldLabel {
                font-size: 13px;
                color: #2C3E50;
                font-weight: 600;
            }
            
            #signatureInput {
                font-size: 14px;
                padding: 0px 16px;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                background: #F9F9F9;
                color: #2C3E50;
            }
            
            #signatureInput:focus {
                border: 2px solid #1ABC9C;
                background: white;
            }
            
            #signatureButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1ABC9C, stop:1 #16A085);
                color: white;
                font-size: 16px;
                font-weight: 700;
                border: none;
                border-radius: 8px;
                margin-top: 10px;
            }
            
            #signatureButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #16A085, stop:1 #138D75);
            }
            
            #signatureButton:pressed {
                background: #138D75;
            }
        """)

    def assinar(self):
        if validar_assinatura(self.nome.text(), self.senha.text()):
            from services.pdf_generator import gerar_pdf
            gerar_pdf(self.ensaio_id, self.nome.text())
            self.close()