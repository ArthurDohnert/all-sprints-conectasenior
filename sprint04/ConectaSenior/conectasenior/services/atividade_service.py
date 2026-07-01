import datetime

from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import atividade_repo, comunicacao_repo, usuario_repo

_DIAS_PT = {
    0: "Segunda",
    1: "Terça",
    2: "Quarta",
    3: "Quinta",
    4: "Sexta",
    5: "Sábado",
    6: "Domingo",
}
_MESES_PT = {
    1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril",
    5: "maio", 6: "junho", 7: "julho", 8: "agosto",
    9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro",
}


def calcular_status(atv) -> str:
    agora = datetime.datetime.now()
    fim = atv.data_hora + datetime.timedelta(minutes=atv.duracao_minutos)
    if agora < atv.data_hora:
        return "agendada"
    if agora <= fim:
        return "em_andamento"
    return "encerrada"


def _label_dia(dt: datetime.datetime) -> str:
    hoje = datetime.date.today()
    amanha = hoje + datetime.timedelta(days=1)
    d = dt.date()
    if d == hoje:
        return "Hoje"
    if d == amanha:
        return "Amanhã"
    return _DIAS_PT[dt.weekday()]


def _formatar_duracao(minutos: int) -> str:
    h = minutos // 60
    m = minutos % 60
    if m == 0:
        return f"{h}h"
    return f"{h}h{m:02d}"


def atividade_para_dict(atv, senior_id: int | None = None) -> dict:
    return {
        "id": atv.id,
        "titulo": atv.titulo,
        "tipo": atv.tipo,
        "dia": _label_dia(atv.data_hora),
        "data": atv.data_hora.strftime("%d/%m"),
        "hora": atv.data_hora.strftime("%Hh%M"),
        "duracao": _formatar_duracao(atv.duracao_minutos),
        "status": calcular_status(atv),
        "participantes": len(atv.participacoes),
        "descricao": atv.descricao or "",
        "_data_hora": atv.data_hora,
    }


def listar_por_data(data: datetime.date) -> list[dict]:
    db = SessionLocal()
    try:
        inicio = datetime.datetime(data.year, data.month, data.day, 0, 0, 0)
        fim = datetime.datetime(data.year, data.month, data.day, 23, 59, 59)
        atividades = atividade_repo.listar_por_intervalo(db, inicio, fim)
        return [atividade_para_dict(a) for a in atividades]
    finally:
        db.close()


def buscar_por_id_dict(atividade_id: int) -> dict | None:
    db = SessionLocal()
    try:
        atv = atividade_repo.buscar_por_id(db, atividade_id)
        if atv is None:
            return None
        return atividade_para_dict(atv)
    finally:
        db.close()


def proxima_atividade(senior_id: int) -> dict | None:
    db = SessionLocal()
    try:
        futuras = atividade_repo.listar_futuras(db)
        # Prefere atividade em que o sênior está inscrito
        for atv in futuras:
            if atividade_repo.buscar_participacao(db, senior_id, atv.id):
                return atividade_para_dict(atv)
        # Fallback: primeira futura qualquer
        if futuras:
            return atividade_para_dict(futuras[0])
        return None
    finally:
        db.close()


def verificar_conflito(
    data_hora: datetime.datetime, duracao_minutos: int, excluir_id: int | None = None
) -> dict | None:
    db = SessionLocal()
    try:
        fim_nova = data_hora + datetime.timedelta(minutes=duracao_minutos)
        todas = atividade_repo.listar_todas(db)
        for atv in todas:
            if excluir_id and atv.id == excluir_id:
                continue
            fim_atv = atv.data_hora + datetime.timedelta(minutes=atv.duracao_minutos)
            if data_hora < fim_atv and fim_nova > atv.data_hora:
                return atividade_para_dict(atv)
        return None
    finally:
        db.close()


def criar_atividade(
    titulo: str,
    descricao: str,
    tipo: str,
    data_hora: datetime.datetime,
    duracao_minutos: int,
    tutor_id: int,
    senior_ids: list[int],
) -> int:
    db = SessionLocal()
    try:
        atv = atividade_repo.criar(
            db,
            titulo=titulo,
            descricao=descricao,
            tipo=tipo,
            data_hora=data_hora,
            duracao_minutos=duracao_minutos,
            criado_por_id=tutor_id,
        )
        db.flush()

        data_fmt = data_hora.strftime("%d/%m às %Hh%M")
        for sid in senior_ids:
            atividade_repo.criar_participacao(db, senior_id=sid, atividade_id=atv.id)
            comunicacao_repo.criar_notificacao(
                db,
                usuario_id=sid,
                tipo="lembrete",
                titulo=f"Nova atividade: {titulo}",
                conteudo=f"{titulo} agendada para {data_fmt}.",
                data_envio=datetime.datetime.now(),
                lida=False,
            )

        db.commit()
        return atv.id
    finally:
        db.close()


def inscrever_senior(senior_id: int, atividade_id: int) -> bool:
    db = SessionLocal()
    try:
        if atividade_repo.buscar_participacao(db, senior_id, atividade_id):
            return False
        atividade_repo.criar_participacao(db, senior_id=senior_id, atividade_id=atividade_id)

        atv = atividade_repo.buscar_por_id(db, atividade_id)
        senior = usuario_repo.buscar_por_id(db, senior_id)
        # Notifica o tutor responsável: criador da atividade ou tutor do sênior
        tutor_id = (atv.criado_por_id if atv else None) or (
            senior.tutor_id if senior else None
        )
        if tutor_id:
            nome_senior = senior.nome if senior else "Um sênior"
            titulo_atv = atv.titulo if atv else "uma atividade"
            comunicacao_repo.criar_notificacao(
                db,
                usuario_id=tutor_id,
                tipo="confirmacao",
                titulo=f"{nome_senior} confirmou presença",
                conteudo=f"{nome_senior} entrou na atividade \"{titulo_atv}\".",
                data_envio=datetime.datetime.now(),
                lida=False,
            )

        db.commit()
        return True
    finally:
        db.close()


def esta_inscrito(senior_id: int, atividade_id: int) -> bool:
    db = SessionLocal()
    try:
        return atividade_repo.buscar_participacao(db, senior_id, atividade_id) is not None
    finally:
        db.close()


def participantes_da_atividade(atividade_id: int) -> list[dict]:
    db = SessionLocal()
    try:
        participacoes = atividade_repo.listar_participacoes(db, atividade_id)
        resultado = []
        for p in participacoes:
            u = usuario_repo.buscar_por_id(db, p.senior_id)
            if u:
                resultado.append(
                    {
                        "participacao_id": p.id,
                        "nome": u.nome,
                        "iniciais": u.iniciais,
                        "presenca": p.presenca,
                    }
                )
        return resultado
    finally:
        db.close()


def registrar_presenca(participacao_id: int, presenca: str) -> None:
    db = SessionLocal()
    try:
        atividade_repo.atualizar_presenca(db, participacao_id, presenca)
        db.commit()
    finally:
        db.close()


def listar_todas_dict() -> list[dict]:
    db = SessionLocal()
    try:
        atividades = atividade_repo.listar_todas(db)
        return [atividade_para_dict(a) for a in atividades]
    finally:
        db.close()


def contar_agendadas() -> int:
    db = SessionLocal()
    try:
        atividades = atividade_repo.listar_todas(db)
        return sum(1 for a in atividades if calcular_status(a) == "agendada")
    finally:
        db.close()


def listar_recentes(n: int = 3) -> list[dict]:
    db = SessionLocal()
    try:
        atividades = atividade_repo.listar_ultimas(db, n)
        return [atividade_para_dict(a) for a in atividades]
    finally:
        db.close()


def atualizar_atividade(
    atividade_id: int,
    titulo: str,
    descricao: str,
    tipo: str,
    data_hora: datetime.datetime,
    duracao_minutos: int,
) -> None:
    db = SessionLocal()
    try:
        atividade_repo.atualizar(
            db,
            atividade_id,
            titulo=titulo,
            descricao=descricao,
            tipo=tipo,
            data_hora=data_hora,
            duracao_minutos=duracao_minutos,
        )
        db.commit()
    finally:
        db.close()


def listar_futuras_do_tutor(tutor_id: int) -> list[dict]:
    db = SessionLocal()
    try:
        atividades = atividade_repo.listar_futuras_por_tutor(db, tutor_id)
        return [atividade_para_dict(a) for a in atividades]
    finally:
        db.close()


def buscar_para_editar(atividade_id: int) -> dict | None:
    db = SessionLocal()
    try:
        atv = atividade_repo.buscar_por_id(db, atividade_id)
        if atv is None:
            return None
        return {
            "id": atv.id,
            "titulo": atv.titulo,
            "tipo": atv.tipo,
            "data_hora": atv.data_hora,
            "duracao_minutos": atv.duracao_minutos,
            "descricao": atv.descricao or "",
        }
    finally:
        db.close()
