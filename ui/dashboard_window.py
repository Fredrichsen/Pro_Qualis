from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
                               QPushButton, QLabel, QGridLayout, QFrame, QScrollArea)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt

class DashboardWindow(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        self.setWindowTitle("ProQualis - Sistema de Qualidade")
        self.usuario = usuario
        self.janelas_abertas = {}
        self.setup_ui()
        self.apply_styles()
        self.showMaximized()

    def setup_ui(self):
        central = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ========== SIDEBAR ==========
        sidebar = QWidget()
        sidebar.setFixedWidth(240)
        sidebar.setObjectName("sidebar")
        
        sidebar_layout = QVBoxLayout()
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)

        # Logo
        logo_container = QWidget()
        logo_container.setFixedHeight(100)
        logo_container.setObjectName("logoContainer")
        logo_layout = QVBoxLayout()
        logo_layout.setContentsMargins(25, 30, 25, 20)
        logo_layout.setSpacing(5)
        
        logo_title = QLabel("Hixme")
        logo_title.setObjectName("logoTitle")
        logo_layout.addWidget(logo_title)
        
        logo_subtitle = QLabel("Admin")
        logo_subtitle.setObjectName("logoSubtitle")
        logo_layout.addWidget(logo_subtitle)
        logo_container.setLayout(logo_layout)
        sidebar_layout.addWidget(logo_container)

        # Menu
        menu_scroll = QScrollArea()
        menu_scroll.setWidgetResizable(True)
        menu_scroll.setFrameShape(QScrollArea.NoFrame)
        menu_scroll.setObjectName("menuScroll")
        
        menu_widget = QWidget()
        menu_layout = QVBoxLayout()
        menu_layout.setContentsMargins(15, 10, 15, 10)
        menu_layout.setSpacing(5)
        menu_layout.setAlignment(Qt.AlignTop)

        # Menu items
        menu_items = [
            ("🏠", "Home", self.mostrar_tela_inicial),
            ("🔍", "Health plan search", None),
            ("📊", "Prospects", None),
            ("📈", "State ranking", None),
            ("👥", "Search employees", self.abrir_cadastro_empresa),
            ("🏢", "Company profile", self.abrir_cadastro_veiculo),
            ("📋", "Data & Reports", self.abrir_cadastro_produto),
            ("📚", "Resources", self.abrir_registro_compra),
        ]

        self.menu_buttons = []
        for icon, text, action in menu_items:
            btn = self.create_menu_button(icon, text, action)
            menu_layout.addWidget(btn)
            self.menu_buttons.append(btn)

        menu_layout.addStretch()
        
        # Footer menu
        footer_items = ["Tour", "Webinars", "Contact", "Sign out"]
        for item in footer_items:
            label = QLabel(item)
            label.setObjectName("footerMenuItem")
            menu_layout.addWidget(label)

        menu_widget.setLayout(menu_layout)
        menu_scroll.setWidget(menu_widget)
        sidebar_layout.addWidget(menu_scroll)

        sidebar.setLayout(sidebar_layout)

        # ========== CONTENT AREA ==========
        self.content_area = QWidget()
        self.content_area.setObjectName("contentArea")
        
        self.content_layout = QVBoxLayout()
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(0)
        self.content_area.setLayout(self.content_layout)
        
        self.mostrar_tela_inicial()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.content_area)
        central.setLayout(main_layout)
        self.setCentralWidget(central)

    def create_menu_button(self, icon, text, action):
        btn = QPushButton(f"{icon}  {text}")
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedHeight(40)
        btn.setObjectName("menuButton")
        if action:
            btn.clicked.connect(lambda: self.handle_menu_click(btn, action))
        return btn

    def handle_menu_click(self, clicked_btn, action):
        for btn in self.menu_buttons:
            btn.setProperty("active", False)
            btn.style().unpolish(btn)
            btn.style().polish(btn)
        
        clicked_btn.setProperty("active", True)
        clicked_btn.style().unpolish(clicked_btn)
        clicked_btn.style().polish(clicked_btn)
        
        action()

    def apply_styles(self):
        self.setStyleSheet("""
            /* Sidebar */
            #sidebar {
                background: #2C3E50;
            }
            
            #logoContainer {
                background: rgba(0, 0, 0, 0.1);
                border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            }
            
            #logoTitle {
                color: #1ABC9C;
                font-size: 32px;
                font-weight: 700;
                font-family: 'Segoe UI', Arial;
            }
            
            #logoSubtitle {
                color: rgba(255, 255, 255, 0.7);
                font-size: 16px;
                font-weight: 400;
            }
            
            #menuScroll {
                background: transparent;
                border: none;
            }
            
            #menuButton {
                background: transparent;
                color: rgba(255, 255, 255, 0.8);
                border: none;
                border-radius: 6px;
                padding: 10px 15px;
                text-align: left;
                font-size: 14px;
                font-weight: 500;
            }
            
            #menuButton:hover {
                background: rgba(255, 255, 255, 0.1);
                color: white;
            }
            
            #menuButton[active="true"] {
                background: #1ABC9C;
                color: white;
                font-weight: 600;
            }
            
            #footerMenuItem {
                color: rgba(255, 255, 255, 0.5);
                font-size: 12px;
                padding: 8px 15px;
            }
            
            #footerMenuItem:hover {
                color: rgba(255, 255, 255, 0.8);
            }
            
            /* Content Area */
            #contentArea {
                background: #ECF0F1;
            }
            
            /* Header */
            #header {
                background: white;
                border-bottom: 1px solid #E0E0E0;
            }
            
            #headerTitle {
                font-size: 28px;
                font-weight: 300;
                color: #2C3E50;
            }
            
            #searchBox {
                background: #F5F5F5;
                border: 1px solid #E0E0E0;
                border-radius: 20px;
                padding: 8px 20px;
                font-size: 14px;
                color: #2C3E50;
            }
            
            #searchBox:focus {
                border: 1px solid #1ABC9C;
                background: white;
            }
            
            /* Cards */
            .dashboardCard {
                background: white;
                border-radius: 12px;
                border: 1px solid #E8E8E8;
                padding: 30px;
            }
            
            .dashboardCard:hover {
                border-color: #1ABC9C;
                box-shadow: 0 4px 12px rgba(26, 188, 156, 0.1);
            }
            
            .cardIcon {
                font-size: 48px;
                color: #1ABC9C;
            }
            
            .cardTitle {
                font-size: 18px;
                font-weight: 600;
                color: #2C3E50;
                margin-top: 15px;
            }
            
            .cardDescription {
                font-size: 13px;
                color: #7F8C8D;
                margin-top: 8px;
                line-height: 1.5;
            }
            
            .cardButton {
                background: #1ABC9C;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 24px;
                font-size: 14px;
                font-weight: 600;
                margin-top: 20px;
            }
            
            .cardButton:hover {
                background: #16A085;
            }
            
            /* Scrollbar */
            QScrollBar:vertical {
                background: transparent;
                width: 8px;
            }
            
            QScrollBar::handle:vertical {
                background: rgba(255, 255, 255, 0.3);
                border-radius: 4px;
            }
            
            QScrollBar::handle:vertical:hover {
                background: rgba(255, 255, 255, 0.5);
            }
        """)

    def mostrar_widget(self, widget_instance):
        try:
            self.limpar_conteudo()
            widget_instance.setParent(self.content_area)
            self.content_layout.addWidget(widget_instance)
        except Exception:
            pass

    def limpar_conteudo(self):
        while self.content_layout.count():
            child = self.content_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

    def mostrar_tela_inicial(self):
        self.limpar_conteudo()
        
        # Header
        header = QWidget()
        header.setFixedHeight(90)
        header.setObjectName("header")
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(40, 0, 40, 0)
        
        welcome_label = QLabel(f"Welcome back, {self.usuario}.")
        welcome_label.setObjectName("headerTitle")
        header_layout.addWidget(welcome_label)
        
        header_layout.addStretch()
        
        # Search, Add, User icons placeholder
        from PySide6.QtWidgets import QLineEdit
        search = QLineEdit()
        search.setPlaceholderText("🔍 Search...")
        search.setObjectName("searchBox")
        search.setFixedWidth(200)
        header_layout.addWidget(search)
        
        header.setLayout(header_layout)
        self.content_layout.addWidget(header)

        # Main content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)
        scroll.setStyleSheet("background: transparent; border: none;")
        
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_layout.setContentsMargins(40, 30, 40, 30)
        scroll_layout.setSpacing(30)

        # Cards Grid
        cards_grid = QGridLayout()
        cards_grid.setSpacing(25)
        
        cards_data = [
            ("🔍", "Search", "View your personal information as well\nas departmental information.", self.abrir_registro_ensaio),
            ("📊", "Data & Reports", "View your personal information as well\nas departmental information.", self.abrir_painel_atendimento),
            ("🏢", "Company profile", "View your personal information as well\nas departmental information.", self.abrir_cadastro_empresa),
            ("📚", "Resources", "View your personal information as well\nas departmental information.", self.abrir_historico),
            ("👤", "My Personal Info", "View your personal information as well\nas departmental information.", None),
            ("❓", "Hixme Help", "A fun and easy way to educate yourself\nin the ways of Hixme.", None),
        ]
        
        for i, (icon, title, desc, action) in enumerate(cards_data):
            card = self.create_dashboard_card(icon, title, desc, action)
            row = i // 3
            col = i % 3
            cards_grid.addWidget(card, row, col)
        
        scroll_layout.addLayout(cards_grid)
        scroll_layout.addStretch()
        
        scroll_widget.setLayout(scroll_layout)
        scroll.setWidget(scroll_widget)
        self.content_layout.addWidget(scroll)

    def create_dashboard_card(self, icon, title, description, action):
        card = QFrame()
        card.setObjectName("dashboardCard")
        card.setProperty("class", "dashboardCard")
        card.setFixedSize(320, 280)
        card.setCursor(Qt.PointingHandCursor)
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        layout.setContentsMargins(25, 30, 25, 25)
        
        icon_label = QLabel(icon)
        icon_label.setProperty("class", "cardIcon")
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        
        title_label = QLabel(title)
        title_label.setProperty("class", "cardTitle")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        desc_label = QLabel(description)
        desc_label.setProperty("class", "cardDescription")
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        if action:
            view_btn = QPushButton("View")
            view_btn.setProperty("class", "cardButton")
            view_btn.clicked.connect(action)
            layout.addWidget(view_btn, alignment=Qt.AlignCenter)
        
        card.setLayout(layout)
        return card

    # Navigation methods
    def abrir_cadastro_empresa(self):
        from ui.cadastro_empresa import CadastroEmpresaWindow
        janela = CadastroEmpresaWindow()
        self.mostrar_widget(janela)

    def abrir_cadastro_veiculo(self):
        from ui.cadastro_veiculo import CadastroVeiculoWindow
        janela = CadastroVeiculoWindow()
        self.mostrar_widget(janela)

    def abrir_cadastro_produto(self):
        from ui.cadastro_produto import CadastroProdutoWindow
        janela = CadastroProdutoWindow()
        self.mostrar_widget(janela)

    def abrir_registro_compra(self):
        from ui.registro_compra import RegistroCompraWindow
        janela = RegistroCompraWindow()
        self.mostrar_widget(janela)

    def abrir_registro_ensaio(self):
        from ui.registro_ensaio import RegistroEnsaioWindow
        janela = RegistroEnsaioWindow()
        self.mostrar_widget(janela)

    def abrir_painel_atendimento(self):
        from ui.painel_atendimento import PainelAtendimentoWindow
        janela = PainelAtendimentoWindow()
        self.mostrar_widget(janela)

    def abrir_relatorio_pdf(self):
        from ui.relatorio_pdf import RelatorioPDFWindow
        janela = RelatorioPDFWindow()
        self.mostrar_widget(janela)

    def abrir_historico(self):
        from ui.historico_window import HistoricoWindow
        janela = HistoricoWindow()
        self.mostrar_widget(janela)