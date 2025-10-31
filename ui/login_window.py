import os
from PySide6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QIcon
from controllers.auth_controller import autenticar_usuario


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        # Definir ícone da janela (fallback local em assets/logo.ico)
        try:
            base = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
            icon_path = os.path.join(base, "assets", "logo.ico")
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except Exception:
            pass
        self.setWindowTitle("ProQualis - Sistema de Qualidade Industrial")
        self.setFixedSize(800, 500)
        self.setup_ui()

    def setup_ui(self):
        # Layout principal
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ========== PAINEL ESQUERDO ==========
        left_panel = QWidget()
        left_panel.setFixedWidth(420)
        left_panel.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1A73E8, stop:1 #4F5962);
                border: none;
            }
        """)

        left_layout = QVBoxLayout()
        left_layout.setContentsMargins(40, 40, 40, 40)
        left_layout.setSpacing(20)
        left_layout.setAlignment(Qt.AlignTop)

        brand_label = QLabel()
        try:
            pix = QPixmap('assets/logo2.png')
            if not pix.isNull():
                pix = pix.scaledToHeight(100, Qt.SmoothTransformation)
                brand_label.setPixmap(pix)
            else:
                brand_label.setText("🏭  ProQualis")
        except Exception:
            brand_label.setText("🏭  ProQualis")

        brand_label.setAlignment(Qt.AlignLeft)
        brand_label.setStyleSheet("""
            QLabel { color: white; font-size: 18px; font-weight: 700; background: transparent; border: none; }
        """)

        welcome_title = QLabel("Olá, seja\nbem-vindo!")
        welcome_title.setAlignment(Qt.AlignLeft)
        welcome_title.setStyleSheet("""
            QLabel { color: white; font-size: 36px; font-weight: 800; line-height: 1.1; background: transparent; border: none; }
        """)

        welcome_desc = QLabel("Sistema completo de controle de qualidade industrial. Gerenciamento eficiente e confiável.")
        welcome_desc.setAlignment(Qt.AlignLeft)
        welcome_desc.setWordWrap(True)
        welcome_desc.setStyleSheet("""
            QLabel { color: rgba(255,255,255,0.95); font-size: 13px; line-height: 1.4; background: transparent; border: none; }
        """)

        left_layout.addWidget(brand_label)
        left_layout.addSpacing(20)
        left_layout.addWidget(welcome_title)
        left_layout.addWidget(welcome_desc)
        left_layout.addStretch()
        left_panel.setLayout(left_layout)

        # ========== PAINEL DIREITO ==========
        right_panel = QWidget()
        right_panel.setStyleSheet("""
            QWidget { background-color: #f7f9fc; border: none; }
        """)

        right_layout = QVBoxLayout()
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setAlignment(Qt.AlignCenter)

        # Container do formulário
        form_container = QWidget()
        form_container.setFixedWidth(320)
        form_container.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e0e6ee;
            }
        """)

        form_container_layout = QVBoxLayout()
        form_container_layout.setContentsMargins(30, 30, 30, 30)
        form_container_layout.setSpacing(0)

        # ======== FORMULÁRIO DE LOGIN ========
        form_title = QLabel("Entrar")
        form_title.setAlignment(Qt.AlignLeft)
        form_title.setStyleSheet("""
            QLabel { 
                color: #2d3748; 
                font-size: 26px; 
                font-weight: 700; 
                border: none;
                margin-bottom: 4px;
            }
        """)

        form_subtitle = QLabel("Digite suas credenciais")
        form_subtitle.setAlignment(Qt.AlignLeft)
        form_subtitle.setStyleSheet("""
            QLabel { 
                color: #718096;
                font-size: 13px; 
                border: none;
                margin-bottom: 24px;
            }
        """)

        # Campo de usuário
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Nome de usuário")
        self.username_input.setFixedHeight(42)
        self.username_input.setStyleSheet("""
            QLineEdit {
                font-size: 14px;
                padding: 0px 12px;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                background-color: #ffffff;
            }
            QLineEdit:focus {
                border: 2px solid #1A73E8;
                background-color: #ffffff;
            }
        """)

        # Campo de senha unificado com o botão "olho"
        pw_widget = QWidget()
        pw_widget.setFixedHeight(42)
        pw_layout = QHBoxLayout()
        pw_layout.setContentsMargins(0, 0, 0, 0)
        pw_layout.setSpacing(0)

        pw_widget.setStyleSheet("""
            QWidget {
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                background-color: #ffffff;
            }
        """)

        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Senha")
        self.password_input.setStyleSheet("""
            QLineEdit {
                border: none;
                background: transparent;
                font-size: 14px;
                padding-left: 12px;
                padding-right: 0px;
            }
            QLineEdit:focus {
                border: none;
            }
        """)

        self.eye_button = QPushButton('👁')
        self.eye_button.setCursor(Qt.PointingHandCursor)
        self.eye_button.setFixedSize(40, 42)
        self.eye_button.setFocusPolicy(Qt.NoFocus)
        self.eye_button.setStyleSheet("""
            QPushButton {
                border: none;
                background: transparent;
                color: #718096;
                font-size: 16px;
                border-radius: 0px;
            }
            QPushButton:hover {
                background-color: #f7fafc;
                border-radius: 0px 8px 8px 0px;
            }
        """)
        self.eye_button.clicked.connect(self.toggle_password_visibility)

        pw_layout.addWidget(self.password_input)
        pw_layout.addWidget(self.eye_button)
        pw_widget.setLayout(pw_layout)

        # Link "Esqueceu a senha?"
        forgot_pw_btn = QLabel('<a href="#" style="color: #1A73E8; text-decoration: none; font-weight: 500;">Esqueceu a senha?</a>')
        forgot_pw_btn.setStyleSheet('QLabel { font-size: 12px; border: none; }')
        forgot_pw_btn.setAlignment(Qt.AlignRight)
        forgot_pw_btn.linkActivated.connect(lambda: self.show_reset_form(True))

        # Área de erro
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("""
            QLabel {
                color: #e53e3e;
                font-size: 12px;
                padding: 10px 12px;
                border-radius: 6px;
                background-color: #fff5f5;
                border: 1px solid #feb2b2;
            }
        """)
        self.error_label.setAlignment(Qt.AlignLeft)
        self.error_label.setWordWrap(True)
        self.error_label.hide()

        # Botão de login
        login_button = QPushButton("Entrar")
        login_button.setFixedHeight(42)
        login_button.setCursor(Qt.PointingHandCursor)
        login_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 #1A73E8, stop:1 #4285F4);
                color: white; 
                font-size: 14px; 
                font-weight: 600;
                border: none; 
                border-radius: 8px;
            }
            QPushButton:hover { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 #1557b0, stop:1 #3367d6);
            }
            QPushButton:pressed {
                background: #1557b0;
            }
        """)
        login_button.clicked.connect(self.fazer_login)
        self.password_input.returnPressed.connect(self.fazer_login)

        # Layout do login
        self.login_widget = QWidget()
        lw_layout = QVBoxLayout()
        lw_layout.setSpacing(0)
        lw_layout.setContentsMargins(0, 0, 0, 0)
        
        lw_layout.addWidget(form_title)
        lw_layout.addWidget(form_subtitle)
        lw_layout.addSpacing(8)
        lw_layout.addWidget(self.username_input)
        lw_layout.addSpacing(14)
        lw_layout.addWidget(pw_widget)
        lw_layout.addSpacing(8)
        lw_layout.addWidget(forgot_pw_btn)
        lw_layout.addSpacing(16)
        lw_layout.addWidget(self.error_label)
        lw_layout.addSpacing(4)
        lw_layout.addWidget(login_button)
        
        self.login_widget.setLayout(lw_layout)

        # ======== FORMULÁRIO DE RECUPERAÇÃO DE SENHA ========
        self.reset_widget = QWidget()
        rw_layout = QVBoxLayout()
        rw_layout.setSpacing(0)
        rw_layout.setContentsMargins(0, 0, 0, 0)
        
        reset_title = QLabel("Recuperar senha")
        reset_title.setAlignment(Qt.AlignLeft)
        reset_title.setStyleSheet("""
            QLabel {
                font-size: 24px; 
                font-weight: 700; 
                color: #2d3748;
                border: none;
                margin-bottom: 4px;
            }
        """)
        
        reset_sub = QLabel("Informe seu e-mail ou usuário para receber instruções")
        reset_sub.setAlignment(Qt.AlignLeft)
        reset_sub.setWordWrap(True)
        reset_sub.setStyleSheet("""
            QLabel {
                color: #718096; 
                font-size: 13px; 
                border: none;
                margin-bottom: 20px;
            }
        """)
        
        self.reset_input = QLineEdit()
        self.reset_input.setPlaceholderText("E-mail ou usuário")
        self.reset_input.setFixedHeight(42)
        self.reset_input.setStyleSheet("""
            QLineEdit {
                font-size: 14px;
                padding: 0px 12px;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                background-color: #ffffff;
            }
            QLineEdit:focus {
                border: 2px solid #1A73E8;
            }
        """)
        
        send_btn = QPushButton("Enviar instruções")
        send_btn.setFixedHeight(42)
        send_btn.setCursor(Qt.PointingHandCursor)
        send_btn.setStyleSheet("""
            QPushButton {
                background: #1A73E8; 
                color: white; 
                font-size: 14px;
                font-weight: 600;
                border-radius: 8px; 
                border: none;
            }
            QPushButton:hover {
                background: #1557b0;
            }
        """)
        send_btn.clicked.connect(self.send_reset_instructions)

        self.reset_msg_label = QLabel("")
        self.reset_msg_label.setStyleSheet("""
            QLabel {
                color: #065f46; 
                font-size: 12px; 
                background: #d1fae5;
                border: 1px solid #6ee7b7;
                border-radius: 6px;
                padding: 10px 12px;
            }
        """)
        self.reset_msg_label.setWordWrap(True)
        self.reset_msg_label.setAlignment(Qt.AlignLeft)
        self.reset_msg_label.hide()

        back_link = QLabel('<a href="#" style="color: #718096; text-decoration: none; font-weight: 500;">← Voltar para login</a>')
        back_link.linkActivated.connect(lambda: self.show_reset_form(False))
        back_link.setAlignment(Qt.AlignCenter)
        back_link.setStyleSheet('QLabel { font-size: 13px; border: none; }')

        rw_layout.addWidget(reset_title)
        rw_layout.addWidget(reset_sub)
        rw_layout.addSpacing(8)
        rw_layout.addWidget(self.reset_input)
        rw_layout.addSpacing(16)
        rw_layout.addWidget(send_btn)
        rw_layout.addSpacing(12)
        rw_layout.addWidget(self.reset_msg_label)
        rw_layout.addSpacing(16)
        rw_layout.addWidget(back_link)
        
        self.reset_widget.setLayout(rw_layout)

        # Adicionar tudo ao container
        form_container_layout.addWidget(self.login_widget)
        form_container_layout.addWidget(self.reset_widget)
        self.reset_widget.hide()
        form_container.setLayout(form_container_layout)

        right_layout.addWidget(form_container)
        right_panel.setLayout(right_layout)

        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_panel)
        self.setLayout(main_layout)

    # ======== LÓGICA ========
    def toggle_password_visibility(self, checked=None):
        current = self.password_input.echoMode()
        if current == QLineEdit.Password:
            self.password_input.setEchoMode(QLineEdit.Normal)
            self.eye_button.setText('🙈')
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
            self.eye_button.setText('👁')

    def fazer_login(self):
        usuario = self.username_input.text().strip()
        senha = self.password_input.text()

        if not usuario or not senha:
            self.show_error("Por favor, preencha usuário e senha.")
            return

        if autenticar_usuario(usuario, senha):
            from ui.dashboard_window import DashboardWindow
            self.dashboard = DashboardWindow(usuario)
            self.dashboard.show()
            self.close()
        else:
            self.show_error("Usuário ou senha incorretos.")
            self.password_input.clear()
            self.password_input.setFocus()

    def show_error(self, message):
        self.error_label.setText(message)
        self.error_label.show()

    def show_reset_form(self, show: bool):
        if show:
            self.login_widget.hide()
            self.reset_widget.show()
            self.reset_input.clear()
            self.reset_msg_label.hide()
            self.error_label.hide()
        else:
            self.reset_widget.hide()
            self.login_widget.show()
            self.error_label.hide()
            self.reset_msg_label.hide()

    def send_reset_instructions(self):
        value = self.reset_input.text().strip()
        if not value:
            self.reset_msg_label.setStyleSheet("""
                QLabel {
                    color: #b91c1c; 
                    font-size: 12px; 
                    background: #fee2e2;
                    border: 1px solid #fecaca;
                    border-radius: 6px;
                    padding: 10px 12px;
                }
            """)
            self.reset_msg_label.setText("Por favor, informe seu e-mail ou usuário.")
            self.reset_msg_label.show()
            return

        self.reset_msg_label.setStyleSheet("""
            QLabel {
                color: #065f46; 
                font-size: 12px; 
                background: #d1fae5;
                border: 1px solid #6ee7b7;
                border-radius: 6px;
                padding: 10px 12px;
            }
        """)
        self.reset_msg_label.setText("Instruções enviadas (simulado). Verifique sua caixa de entrada.")
        self.reset_msg_label.show()