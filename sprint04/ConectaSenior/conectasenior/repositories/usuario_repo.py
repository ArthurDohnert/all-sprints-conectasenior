from sqlalchemy.orm import Session

from conectasenior.models.usuario import Usuario


def buscar_por_id(db: Session, usuario_id: int) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()


def buscar_por_email(db: Session, email: str) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.email == email).first()


def buscar_por_telefone(db: Session, telefone: str) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.telefone == telefone).first()


def listar_seniors(db: Session) -> list[Usuario]:
    return (
        db.query(Usuario)
        .filter(Usuario.tipo_perfil == "senior", Usuario.ativo == True)
        .order_by(Usuario.nome)
        .all()
    )


def listar_todos(db: Session) -> list[Usuario]:
    return db.query(Usuario).filter(Usuario.ativo == True).order_by(Usuario.nome).all()


def email_existe(db: Session, email: str) -> bool:
    return db.query(Usuario).filter(Usuario.email == email).first() is not None


def telefone_existe(db: Session, telefone: str) -> bool:
    return db.query(Usuario).filter(Usuario.telefone == telefone).first() is not None


def listar_seniors_do_tutor(db: Session, tutor_id: int) -> list[Usuario]:
    return (
        db.query(Usuario)
        .filter(Usuario.tipo_perfil == "senior", Usuario.ativo == True, Usuario.tutor_id == tutor_id)
        .order_by(Usuario.nome)
        .all()
    )


def criar(db: Session, **kwargs) -> Usuario:
    usuario = Usuario(**kwargs)
    db.add(usuario)
    return usuario
