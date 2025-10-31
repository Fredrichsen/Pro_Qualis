# criar_usuario.py
from models.database import session, criar_tabelas
from models.usuario import Usuario
import bcrypt

criar_tabelas()

nome = "admin"
senha = "123456"
senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()

usuario = Usuario(nome=nome, senha_hash=senha_hash, perfil="admin")
session.add(usuario)
session.commit()

print("Usuário criado com sucesso!")
