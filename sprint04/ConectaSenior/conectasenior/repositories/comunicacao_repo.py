import datetime

from sqlalchemy import or_
from sqlalchemy.orm import Session

from conectasenior.models.comunicacao import Mensagem, Notificacao


def criar_mensagem(db: Session, **kwargs) -> Mensagem:
    msg = Mensagem(**kwargs)
    db.add(msg)
    return msg


def listar_conversa(
    db: Session, usuario_id: int, contato_id: int
) -> list[Mensagem]:
    return (
        db.query(Mensagem)
        .filter(
            or_(
                (Mensagem.remetente_id == usuario_id)
                & (Mensagem.destinatario_id == contato_id),
                (Mensagem.remetente_id == contato_id)
                & (Mensagem.destinatario_id == usuario_id),
            )
        )
        .order_by(Mensagem.data_envio)
        .all()
    )


def listar_mensagens_do_usuario(db: Session, usuario_id: int) -> list[Mensagem]:
    return (
        db.query(Mensagem)
        .filter(
            or_(
                Mensagem.remetente_id == usuario_id,
                Mensagem.destinatario_id == usuario_id,
            )
        )
        .order_by(Mensagem.data_envio.desc())
        .all()
    )


def contar_nao_lidas_de(db: Session, usuario_id: int, remetente_id: int) -> int:
    return (
        db.query(Mensagem)
        .filter(
            Mensagem.destinatario_id == usuario_id,
            Mensagem.remetente_id == remetente_id,
            Mensagem.lida == False,
        )
        .count()
    )


def criar_notificacao(db: Session, **kwargs) -> Notificacao:
    n = Notificacao(**kwargs)
    db.add(n)
    return n


def listar_notificacoes(db: Session, usuario_id: int) -> list[Notificacao]:
    return (
        db.query(Notificacao)
        .filter(Notificacao.usuario_id == usuario_id)
        .order_by(Notificacao.data_envio.desc())
        .all()
    )


def marcar_todas_notificacoes_lidas(db: Session, usuario_id: int) -> None:
    db.query(Notificacao).filter(
        Notificacao.usuario_id == usuario_id, Notificacao.lida == False
    ).update({"lida": True})


def contar_nao_lidas(db: Session, usuario_id: int) -> int:
    return (
        db.query(Notificacao)
        .filter(Notificacao.usuario_id == usuario_id, Notificacao.lida == False)
        .count()
    )
