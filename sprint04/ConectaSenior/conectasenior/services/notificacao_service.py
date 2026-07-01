import datetime

from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import comunicacao_repo

_EMOJI = {
    "lembrete": "🔔",
    "comunicado": "📢",
    "cancelamento": "❌",
    "confirmacao": "✅",
    "nova_mensagem": "💬",
}

_ROTULO = {
    "lembrete": "Lembrete",
    "comunicado": "Comunicado",
    "cancelamento": "Cancelamento",
    "confirmacao": "Confirmação",
    "nova_mensagem": "Nova Mensagem",
}

_DIAS_PT = {0: "Seg", 1: "Ter", 2: "Qua", 3: "Qui", 4: "Sex", 5: "Sáb", 6: "Dom"}


def _humanizar_tempo(dt: datetime.datetime) -> str:
    agora = datetime.datetime.now()
    delta = agora - dt
    total_seg = int(delta.total_seconds())
    if total_seg < 60:
        return "agora"
    if total_seg < 3600:
        minutos = total_seg // 60
        return f"há {minutos} min"
    if total_seg < 86400:
        horas = total_seg // 3600
        return f"há {horas} hora" + ("s" if horas > 1 else "")
    if total_seg < 172800:
        return "Ontem"
    if total_seg < 7 * 86400:
        return _DIAS_PT[dt.weekday()]
    return dt.strftime("%d/%m")


def _para_dict(n) -> dict:
    return {
        "id": n.id,
        "emoji": _EMOJI.get(n.tipo, "🔔"),
        "tipo": _ROTULO.get(n.tipo, n.tipo.capitalize()),
        "titulo": n.titulo,
        "descricao": n.conteudo or "",
        "tempo": _humanizar_tempo(n.data_envio),
        "lida": n.lida,
    }


def listar_notificacoes(usuario_id: int) -> list[dict]:
    db = SessionLocal()
    try:
        registros = comunicacao_repo.listar_notificacoes(db, usuario_id)
        return [_para_dict(n) for n in registros]
    finally:
        db.close()


def contar_nao_lidas(usuario_id: int) -> int:
    db = SessionLocal()
    try:
        return comunicacao_repo.contar_nao_lidas(db, usuario_id)
    finally:
        db.close()


def marcar_todas_lidas(usuario_id: int) -> None:
    db = SessionLocal()
    try:
        comunicacao_repo.marcar_todas_notificacoes_lidas(db, usuario_id)
        db.commit()
    finally:
        db.close()


def criar_notificacao(
    usuario_id: int, tipo: str, titulo: str, conteudo: str
) -> None:
    db = SessionLocal()
    try:
        comunicacao_repo.criar_notificacao(
            db,
            usuario_id=usuario_id,
            tipo=tipo,
            titulo=titulo,
            conteudo=conteudo,
            data_envio=datetime.datetime.now(),
            lida=False,
        )
        db.commit()
    finally:
        db.close()
