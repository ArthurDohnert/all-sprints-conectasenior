import datetime

import streamlit as st

from conectasenior import componentes as ui, dados
from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import atividade_repo, usuario_repo
from conectasenior.services import atividade_service, notificacao_service

usuario_id = ui.usuario_id_atual()

db = SessionLocal()
try:
    usuario = usuario_repo.buscar_por_id(db, usuario_id)
    primeiro = usuario.primeiro if usuario else "Tutor"
    n_seniors = len(usuario_repo.listar_seniors_do_tutor(db, usuario_id))
    hoje = datetime.date.today()
    n_atividades_mes = atividade_repo.contar_no_mes_por_tutor(db, hoje.year, hoje.month, usuario_id)
finally:
    db.close()

proximas = atividade_service.listar_futuras_do_tutor(usuario_id)
n_agendadas = len(proximas)
nao_lidas = notificacao_service.contar_nao_lidas(usuario_id)

ui.cabecalho_home(nao_lidas, is_tutor=True)

st.markdown(
    f'<div class="cs-card"><div style="font-size:23px;font-weight:900;color:#1A1A2E;">'
    f"Olá, {primeiro}! 👋</div>"
    '<div class="cs-meta">Veja o resumo da sua comunidade</div></div>',
    unsafe_allow_html=True,
)

col_membros, col_atividades, col_pendentes = st.columns(3)
with col_membros:
    st.markdown(ui.card_estatistica(str(n_seniors), "Membros", "#1A3A6B"), unsafe_allow_html=True)
with col_atividades:
    st.markdown(ui.card_estatistica(str(n_atividades_mes), "Atividades este mês", "#E87722"), unsafe_allow_html=True)
with col_pendentes:
    st.markdown(ui.card_estatistica(str(n_agendadas), "Agendadas", "#C0392B"), unsafe_allow_html=True)

st.write("")
atalhos = st.columns(5)
with atalhos[0]:
    if st.button("➕ Criar Atividade", width="stretch"):
        st.session_state.pop("editar_atividade_id", None)
        st.session_state.pop("editar_form_init", None)
        st.switch_page("pages/09_tutor_criar_atividade.py")
with atalhos[1]:
    if st.button("👥 Membros", width="stretch"):
        st.switch_page("pages/10_tutor_membros.py")
with atalhos[2]:
    if st.button("💬 Mensagens", width="stretch"):
        st.switch_page("pages/03_mensagens.py")
with atalhos[3]:
    if st.button("📢 Comunicados", width="stretch"):
        st.switch_page("pages/07_notificacoes.py")
with atalhos[4]:
    if st.button("📅 Agenda", width="stretch"):
        st.switch_page("pages/02_atividades.py")

st.write("")
st.markdown(
    '<h3 style="font-size:19px;font-weight:800;color:#1A1A2E;">Atividades próximas</h3>',
    unsafe_allow_html=True,
)

if not proximas:
    st.markdown(
        '<div class="cs-card" style="text-align:center;padding:20px;color:#6B7280;">'
        "Nenhuma atividade futura encontrada.</div>",
        unsafe_allow_html=True,
    )
else:
    colunas_proximas = st.columns(2)
    for indice, atividade in enumerate(proximas):
        with colunas_proximas[indice % 2]:
            cor = dados.TIPOS.get(atividade["tipo"], {"cor": "#6B7280"})["cor"]
            quando = f"{atividade['dia']} • {atividade['hora']}"
            st.markdown(
                f'<div class="cs-card" style="border-left:6px solid {cor};margin-bottom:8px;">'
                f'<div style="font-weight:800;font-size:18px;color:#1A1A2E;">{atividade["titulo"]}</div>'
                f'<div class="cs-meta" style="font-size:15px;">{quando}</div></div>',
                unsafe_allow_html=True,
            )
            if st.button("✏️ Editar", key=f"editar_{indice}", width="stretch"):
                st.session_state["editar_atividade_id"] = atividade["id"]
                st.session_state.pop("editar_form_init", None)
                st.switch_page("pages/09_tutor_criar_atividade.py")
