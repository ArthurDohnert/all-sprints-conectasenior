import datetime

from sqlalchemy.orm import Session

from conectasenior.models.atividade import Atividade, Participacao


def criar(db: Session, **kwargs) -> Atividade:
    atividade = Atividade(**kwargs)
    db.add(atividade)
    return atividade


def buscar_por_id(db: Session, atividade_id: int) -> Atividade | None:
    return db.query(Atividade).filter(Atividade.id == atividade_id).first()


def listar_todas(db: Session) -> list[Atividade]:
    return db.query(Atividade).order_by(Atividade.data_hora).all()


def listar_por_intervalo(
    db: Session, inicio: datetime.datetime, fim: datetime.datetime
) -> list[Atividade]:
    return (
        db.query(Atividade)
        .filter(Atividade.data_hora >= inicio, Atividade.data_hora <= fim)
        .order_by(Atividade.data_hora)
        .all()
    )


def listar_futuras(db: Session) -> list[Atividade]:
    return (
        db.query(Atividade)
        .filter(Atividade.data_hora >= datetime.datetime.now())
        .order_by(Atividade.data_hora)
        .all()
    )


def listar_ultimas(db: Session, n: int = 3) -> list[Atividade]:
    return db.query(Atividade).order_by(Atividade.data_hora.desc()).limit(n).all()


def contar_no_mes(db: Session, ano: int, mes: int) -> int:
    inicio = datetime.datetime(ano, mes, 1)
    if mes == 12:
        fim = datetime.datetime(ano + 1, 1, 1)
    else:
        fim = datetime.datetime(ano, mes + 1, 1)
    return (
        db.query(Atividade)
        .filter(Atividade.data_hora >= inicio, Atividade.data_hora < fim)
        .count()
    )


def criar_participacao(db: Session, senior_id: int, atividade_id: int) -> Participacao:
    p = Participacao(senior_id=senior_id, atividade_id=atividade_id)
    db.add(p)
    return p


def buscar_participacao(
    db: Session, senior_id: int, atividade_id: int
) -> Participacao | None:
    return (
        db.query(Participacao)
        .filter(
            Participacao.senior_id == senior_id,
            Participacao.atividade_id == atividade_id,
        )
        .first()
    )


def listar_participacoes(db: Session, atividade_id: int) -> list[Participacao]:
    return (
        db.query(Participacao)
        .filter(Participacao.atividade_id == atividade_id)
        .all()
    )


def buscar_participacao_por_id(db: Session, participacao_id: int) -> Participacao | None:
    return db.query(Participacao).filter(Participacao.id == participacao_id).first()


def atualizar_presenca(db: Session, participacao_id: int, presenca: str) -> None:
    p = buscar_participacao_por_id(db, participacao_id)
    if p:
        p.presenca = presenca
        p.data_registro = datetime.datetime.now()


def atualizar(db: Session, atividade_id: int, **kwargs) -> Atividade | None:
    atv = buscar_por_id(db, atividade_id)
    if atv:
        for chave, valor in kwargs.items():
            setattr(atv, chave, valor)
    return atv


def contar_no_mes_por_tutor(db: Session, ano: int, mes: int, tutor_id: int) -> int:
    inicio = datetime.datetime(ano, mes, 1)
    if mes == 12:
        fim = datetime.datetime(ano + 1, 1, 1)
    else:
        fim = datetime.datetime(ano, mes + 1, 1)
    return (
        db.query(Atividade)
        .filter(Atividade.data_hora >= inicio, Atividade.data_hora < fim, Atividade.criado_por_id == tutor_id)
        .count()
    )


def listar_futuras_por_tutor(db: Session, tutor_id: int) -> list[Atividade]:
    return (
        db.query(Atividade)
        .filter(
            Atividade.data_hora >= datetime.datetime.now(),
            Atividade.criado_por_id == tutor_id,
        )
        .order_by(Atividade.data_hora)
        .all()
    )
