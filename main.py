import sys
import os
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from ui.login_window import LoginWindow
from config.settings import load_stylesheet

def main():
    app = QApplication(sys.argv)

    # Aplica o estilo visual (QSS)
    stylesheet = load_stylesheet("assets/estilos.qss")
    app.setStyleSheet(stylesheet)

    # Ícone da aplicação (usa assets/logo.ico quando disponível)
    base = os.path.abspath(os.path.dirname(__file__))
    icon_path = os.path.join(base, "assets", "logo.ico")
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))

    # Inicializa a tela de login
    login = LoginWindow()
    login.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
