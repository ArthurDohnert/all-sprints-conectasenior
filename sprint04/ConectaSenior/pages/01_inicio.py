import datetime

import streamlit as st

from conectasenior import componentes as ui
from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import usuario_repo
from conectasenior.services import atividade_service, notificacao_service

_DIAS_PT = {
    0: "Segunda-feira", 1: "Terça-feira", 2: "Quarta-feira", 3: "Quinta-feira",
    4: "Sexta-feira", 5: "Sábado", 6: "Domingo",
}
_MESES_PT = {
    1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril",
    5: "maio", 6: "junho", 7: "julho", 8: "agosto",
    9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro",
}

usuario_id = ui.usuario_id_atual()

db = SessionLocal()
try:
    usuario = usuario_repo.buscar_por_id(db, usuario_id)
    primeiro = usuario.primeiro if usuario else "Olá"
finally:
    db.close()

nao_lidas = notificacao_service.contar_nao_lidas(usuario_id)
proxima = atividade_service.proxima_atividade(usuario_id)

ui.cabecalho_home(nao_lidas)

hoje = datetime.date.today()
data_fmt = f"{_DIAS_PT[hoje.weekday()]}, {hoje.day} de {_MESES_PT[hoje.month]} de {hoje.year}"

coluna_saudacao, coluna_proxima = st.columns(2)
with coluna_saudacao:
    st.markdown(
        f'<div class="cs-card"><div style="font-size:24px;font-weight:900;color:#1A1A2E;">'
        f"Olá, {primeiro}! Bom dia 😊</div>"
        f'<div class="cs-meta">{data_fmt}</div></div>',
        unsafe_allow_html=True,
    )
with coluna_proxima:
    if proxima:
        data_hora = proxima["_data_hora"]
        delta = data_hora - datetime.datetime.now()
        minutos_ate = int(delta.total_seconds() // 60)
        if minutos_ate > 0:
            h, m = divmod(minutos_ate, 60)
            if h > 0 and m > 0:
                tempo_label = f"Em {h}h {m}min"
            elif h > 0:
                tempo_label = f"Em {h}h"
            else:
                tempo_label = f"Em {m}min"
        else:
            tempo_label = "Acontecendo agora"

        st.markdown(
            f'<div class="cs-card" style="border-left:8px solid #E87722;">'
            '<div style="color:#E87722;font-weight:700;font-size:15px;">PRÓXIMA ATIVIDADE</div>'
            f"<h3>{proxima['titulo']}</h3>"
            f'<div class="cs-meta" style="font-size:17px;">{proxima["dia"]} às {proxima["hora"]}</div>'
            f'<div style="color:#E87722;font-weight:700;font-size:16px;margin-top:4px;">'
            f"⏳ {tempo_label}</div></div>",
            unsafe_allow_html=True,
        )
        if st.button("Entrar", key="verde_entrar_proxima", type="primary", width="stretch"):
            st.session_state["atividade_sel"] = proxima["id"]
            st.session_state["ver_detalhe"] = True
            st.switch_page("pages/02_atividades.py")
    else:
        st.markdown(
            '<div class="cs-card" style="border-left:8px solid #6B7280;">'
            '<div style="color:#6B7280;font-weight:700;font-size:15px;">PRÓXIMA ATIVIDADE</div>'
            '<div style="font-size:18px;color:#1A1A2E;margin-top:8px;">Nenhuma atividade agendada.</div>'
            "</div>",
            unsafe_allow_html=True,
        )

st.write("")
navegacao = st.columns(4)
with navegacao[0]:
    if st.button("📅 Atividades", width="stretch"):
        st.switch_page("pages/02_atividades.py")
with navegacao[1]:
    if st.button("💬 Mensagens", width="stretch"):
        st.switch_page("pages/03_mensagens.py")
with navegacao[2]:
    if st.button("🎮 Jogos", width="stretch"):
        st.switch_page("pages/04_jogos.py")
with navegacao[3]:
    if st.button("🎬 Aulas", width="stretch"):
        st.switch_page("pages/05_aulas.py")

st.write("")
_, centro_ajuda, _ = st.columns([2, 1, 2])
with centro_ajuda:
    if st.button("❓ Central de Ajuda", width="stretch"):
        st.switch_page("pages/06_ajuda.py")
