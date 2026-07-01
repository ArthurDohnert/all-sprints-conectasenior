import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

_dir = os.path.dirname(os.path.abspath(__file__))
_db_path = os.path.join(_dir, "..", "..", "conectasenior.db")

DATABASE_URL = f"sqlite:///{os.path.abspath(_db_path)}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False}, echo=False)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

_db_pronto = False


def inicializar_banco():
    global _db_pronto
    if _db_pronto:
        return
    _db_pronto = True
    import conectasenior.models.usuario  # noqa: F401
    import conectasenior.models.atividade  # noqa: F401
    import conectasenior.models.comunicacao  # noqa: F401
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    from conectasenior.seed import seed_bingo
    seed_bingo()
