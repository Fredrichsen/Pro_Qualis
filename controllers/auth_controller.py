from models.usuario import Usuario
from models.database import session
import bcrypt

def autenticar_usuario(nome, senha):
    usuario = session.query(Usuario).filter_by(nome=nome).first()
    if usuario and bcrypt.checkpw(senha.encode(), usuario.senha_hash.encode()):
        return True
    return False

def validar_assinatura(nome, senha):
    return autenticar_usuario(nome, senha)
