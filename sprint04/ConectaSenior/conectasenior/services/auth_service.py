import hashlib

from sqlalchemy.orm import Session

from conectasenior.models.usuario import Usuario
from conectasenior.repositories import usuario_repo


def hash_senha(senha: str) -> str:
    return hashlib.sha256(senha.encode()).hexdigest()


def verificar_credenciais(
    db: Session, email_ou_telefone: str, senha: str
) -> Usuario | None:
    h = hash_senha(senha)
    usuario = usuario_repo.buscar_por_email(db, email_ou_telefone)
    if usuario is None:
        usuario = usuario_repo.buscar_por_telefone(db, email_ou_telefone)
    if usuario and usuario.ativo and usuario.senha_hash == h:
        return usuario
    return None
