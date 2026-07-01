import datetime

from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import comunicacao_repo, usuario_repo

_DIAS_PT = {0: "Seg", 1: "Ter", 2: "Qua", 3: "Qui", 4: "Sex", 5: "Sáb", 6: "Dom"}


def _humanizar_tempo(dt: datetime.datetime) -> str:
    agora = datetime.datetime.now()
    delta = agora - dt
    total_seg = int(delta.total_seconds())
    if total_seg < 60:
        return "agora"
    if total_seg < 3600:
        return f"{total_seg // 60} min"
    if total_seg < 86400:
        return dt.strftime("%H:%M")
    if total_seg < 172800:
        return "Ontem"
    if total_seg < 7 * 86400:
        return _DIAS_PT[dt.weekday()]
    return dt.strftime("%d/%m")


def listar_contatos(usuario_id: int) -> list[dict]:
    db = SessionLocal()
    try:
        usuario = usuario_repo.buscar_por_id(db, usuario_id)
        if not usuario:
            return []

        if usuario.tipo_perfil == "senior" and usuario.tutor_id:
            mesmos_seniors = usuario_repo.listar_seniors_do_tutor(db, usuario.tutor_id)
            contatos_validos = [s for s in mesmos_seniors if s.id != usuario_id]
            tutor = usuario_repo.buscar_por_id(db, usuario.tutor_id)
            if tutor:
                contatos_validos.append(tutor)
        elif usuario.tipo_perfil == "tutor":
            contatos_validos = usuario_repo.listar_seniors_do_tutor(db, usuario_id)
        else:
            contatos_validos = []

        mensagens = comunicacao_repo.listar_mensagens_do_usuario(db, usuario_id)

        contatos = []
        for u in contatos_validos:
            msgs_com_este = [
                m
                for m in mensagens
                if m.remetente_id == u.id or m.destinatario_id == u.id
            ]
            ultima = msgs_com_este[0] if msgs_com_este else None
            nao_lidas = sum(
                1
                for m in msgs_com_este
                if m.destinatario_id == usuario_id and not m.lida
            )
            contatos.append(
                {
                    "id": u.id,
                    "nome": u.nome,
                    "iniciais": u.iniciais,
                    "previa": (ultima.conteudo[:60] if ultima else ""),
                    "hora": (_humanizar_tempo(ultima.data_envio) if ultima else ""),
                    "nao_lidas": nao_lidas,
                    "_tem_msg": ultima is not None,
                    "_ultima_data": ultima.data_envio if ultima else None,
                }
            )
        com_msg = sorted(
            [c for c in contatos if c["_tem_msg"]],
            key=lambda c: c["_ultima_data"],
            reverse=True,
        )
        sem_msg = [c for c in contatos if not c["_tem_msg"]]
        return com_msg + sem_msg
    finally:
        db.close()


def listar_conversa(usuario_id: int, contato_id: int) -> list[dict]:
    db = SessionLocal()
    try:
        msgs = comunicacao_repo.listar_conversa(db, usuario_id, contato_id)
        return [
            {
                "de": "eu" if m.remetente_id == usuario_id else "contato",
                "texto": m.conteudo,
            }
            for m in msgs
        ]
    finally:
        db.close()


def enviar_mensagem(remetente_id: int, destinatario_id: int, conteudo: str) -> int:
    db = SessionLocal()
    try:
        agora = datetime.datetime.now()
        msg = comunicacao_repo.criar_mensagem(
            db,
            remetente_id=remetente_id,
            destinatario_id=destinatario_id,
            conteudo=conteudo,
            tipo="texto",
            data_envio=agora,
            lida=False,
        )

        remetente = usuario_repo.buscar_por_id(db, remetente_id)
        nome_remetente = remetente.nome if remetente else "Alguém"
        previa = conteudo if len(conteudo) <= 80 else conteudo[:77] + "..."
        comunicacao_repo.criar_notificacao(
            db,
            usuario_id=destinatario_id,
            tipo="nova_mensagem",
            titulo=f"Nova mensagem de {nome_remetente}",
            conteudo=previa,
            data_envio=agora,
            lida=False,
        )

        db.commit()
        return msg.id
    finally:
        db.close()
