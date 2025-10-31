from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QListWidget, 
                               QListWidgetItem, QPushButton, QHBoxLayout, QFrame)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont, QColor
from controllers.ensaio_controller import listar_cargas_por_status

class PainelAtendimentoWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProQualis - Painel de Atendimento")
        self.setFixedSize(1400, 800)
        self.setup_ui()
        self.apply_styles()
        self.setup_timer()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = QWidget()
        header.setFixedHeight(85)
        header.setStyleSheet("background: white; border-bottom: 1px solid #e5e7eb;")
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(30, 20, 30, 20)
        
        titulo_container = QVBoxLayout()
        titulo_container.setSpacing(4)
        
        titulo = QLabel("📦 Painel de Atendimento")
        titulo.setStyleSheet("font-size: 26px; font-weight: 700; color: #111827;")
        titulo_container.addWidget(titulo)
        
        subtitulo = QLabel("Acompanhamento em tempo real das cargas")
        subtitulo.setStyleSheet("font-size: 14px; color: #6b7280;")
        titulo_container.addWidget(subtitulo)
        
        header_layout.addLayout(titulo_container)
        header_layout.addStretch()
        
        self.atualizar_btn = QPushButton("🔄 Atualizar")
        self.atualizar_btn.setFixedSize(130, 40)
        self.atualizar_btn.setCursor(Qt.PointingHandCursor)
        self.atualizar_btn.setStyleSheet("""
            QPushButton {
                background: #3b82f6; color: white;
                font-size: 14px; font-weight: 600;
                border: none; border-radius: 8px;
            }
            QPushButton:hover { background: #2563eb; }
        """)
        self.atualizar_btn.clicked.connect(self.carregar_cargas)
        header_layout.addWidget(self.atualizar_btn)
        
        header.setLayout(header_layout)
        main_layout.addWidget(header)

        # Board de colunas (estilo Kanban)
        board_container = QWidget()
        board_container.setStyleSheet("background: #f9fafb;")
        colunas_layout = QHBoxLayout()
        colunas_layout.setContentsMargins(20, 25, 20, 25)
        colunas_layout.setSpacing(18)

        # Configuração das colunas
        status_config = {
            "Aguardando": {"color": "#f59e0b", "icon": "⏳"},
            "Em análise": {"color": "#3b82f6", "icon": "🔬"},
            "Aprovadas": {"color": "#10b981", "icon": "✓"},
            "Reprovadas": {"color": "#ef4444", "icon": "✗"}
        }

        self.colunas = {}
        for status, config in status_config.items():
            coluna_widget = self.criar_coluna(status, config["color"], config["icon"])
            self.colunas[status] = coluna_widget["lista"]
            colunas_layout.addWidget(coluna_widget["widget"])

        board_container.setLayout(colunas_layout)
        main_layout.addWidget(board_container)
        self.setLayout(main_layout)
        self.carregar_cargas()

    def criar_coluna(self, titulo, cor, icone):
        """Cria uma coluna do painel Kanban"""
        coluna_frame = QFrame()
        coluna_frame.setStyleSheet(f"""
            QFrame {{
                background: white;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
            }}
        """)
        
        coluna_layout = QVBoxLayout()
        coluna_layout.setContentsMargins(0, 0, 0, 0)
        coluna_layout.setSpacing(0)
        
        # Header da coluna
        header_coluna = QWidget()
        header_coluna.setFixedHeight(60)
        header_coluna.setStyleSheet(f"""
            QWidget {{
                background: {cor};
                border-radius: 12px 12px 0px 0px;
            }}
        """)
        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(18, 15, 18, 15)
        
        titulo_label = QLabel(f"{icone}  {titulo}")
        titulo_label.setStyleSheet("""
            color: white;
            font-size: 16px;
            font-weight: 700;
        """)
        header_layout.addWidget(titulo_label)
        
        # Badge com contador
        self.badge = QLabel("0")
        self.badge.setFixedSize(28, 28)
        self.badge.setAlignment(Qt.AlignCenter)
        self.badge.setStyleSheet("""
            background: rgba(255, 255, 255, 0.3);
            color: white;
            border-radius: 14px;
            font-weight: 700;
            font-size: 13px;
        """)
        header_layout.addWidget(self.badge)
        header_coluna.setLayout(header_layout)
        
        # Lista de cards
        lista = QListWidget()
        lista.setStyleSheet("""
            QListWidget {
                border: none;
                background: white;
                padding: 12px;
                border-radius: 0px 0px 12px 12px;
            }
            QListWidget::item {
                background: #f9fafb;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                padding: 14px;
                margin-bottom: 10px;
                color: #111827;
            }
            QListWidget::item:hover {
                background: #f3f4f6;
                border-color: #d1d5db;
            }
            QListWidget::item:selected {
                background: #eff6ff;
                border-color: #3b82f6;
                color: #1e40af;
            }
        """)
        
        coluna_layout.addWidget(header_coluna)
        coluna_layout.addWidget(lista)
        coluna_frame.setLayout(coluna_layout)
        
        return {"widget": coluna_frame, "lista": lista, "badge": self.badge}

    def apply_styles(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #f9fafb;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }
        """)

    def setup_timer(self):
        """Timer para atualização automática"""
        self.timer = QTimer()
        self.timer.timeout.connect(self.carregar_cargas)
        self.timer.start(30000)  # 30 segundos

    def carregar_cargas(self):
        """Carrega as cargas organizadas por status"""
        try:
            cargas = listar_cargas_por_status()
            
            for status, lista_widget in self.colunas.items():
                lista_widget.clear()
                cargas_status = cargas.get(status, [])
                
                if not cargas_status:
                    item = QListWidgetItem("📭 Nenhuma carga")
                    item.setTextAlignment(Qt.AlignCenter)
                    item.setForeground(QColor("#9ca3af"))
                    lista_widget.addItem(item)
                else:
                    for carga in cargas_status:
                        item_text = f"#{carga['id']}  •  {carga['empresa']}\n🚛 {carga['placa']}"
                        item = QListWidgetItem(item_text)
                        font = QFont()
                        font.setPointSize(12)
                        item.setFont(font)
                        lista_widget.addItem(item)
                        
        except Exception as e:
            for lista_widget in self.colunas.values():
                lista_widget.clear()
