import datetime

from conectasenior.db.engine import SessionLocal
from conectasenior.models.atividade import Atividade


def seed_bingo() -> None:
    db = SessionLocal()
    try:
        bingo_data = datetime.datetime(2026, 7, 5, 18, 0)
        db.add(
            Atividade(
                titulo="Bingo ao Vivo",
                descricao="Nosso famoso bingo ao vivo com prêmios e muita diversão. Chame os amigos e participe!",
                tipo="jogo",
                data_hora=bingo_data,
                duracao_minutos=90,
                criado_por_id=None,
            )
        )
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
