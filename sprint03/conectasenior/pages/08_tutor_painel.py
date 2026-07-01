import streamlit as st

from conectasenior import componentes as ui, dados

nao_lidas = sum(1 for n in dados.NOTIFICACOES if not n["lida"])
ui.cabecalho_home(nao_lidas, is_tutor=True)

st.markdown(
    f'<div class="cs-card"><div style="font-size:23px;font-weight:900;color:#1A1A2E;">'
    f"Olá, {dados.TUTOR['primeiro']}! 👋</div>"
    '<div class="cs-meta">Veja o resumo da sua comunidade</div></div>',
    unsafe_allow_html=True,
)

membros, atividades, pendentes = st.columns(3)
with membros:
    st.markdown(ui.card_estatistica("24", "Membros", "#1A3A6B"), unsafe_allow_html=True)
with atividades:
    st.markdown(ui.card_estatistica("8", "Atividades este mês", "#E87722"), unsafe_allow_html=True)
with pendentes:
    st.markdown(ui.card_estatistica("3", "Pendentes", "#C0392B"), unsafe_allow_html=True)

st.write("")
atalhos = st.columns(4)
with atalhos[0]:
    if st.button("➕ Criar Atividade", width="stretch"):
        st.switch_page("pages/09_tutor_criar_atividade.py")
with atalhos[1]:
    if st.button("👥 Membros", width="stretch"):
        st.switch_page("pages/10_tutor_membros.py")
with atalhos[2]:
    if st.button("📢 Comunicados", width="stretch"):
        st.switch_page("pages/07_notificacoes.py")
with atalhos[3]:
    if st.button("📅 Agenda", width="stretch"):
        st.switch_page("pages/02_atividades.py")

st.write("")
st.markdown(
    '<h3 style="font-size:19px;font-weight:800;color:#1A1A2E;">Atividades recentes</h3>',
    unsafe_allow_html=True,
)
colunas_recentes = st.columns(2)
for indice, recente in enumerate(dados.ATIVIDADES_RECENTES):
    with colunas_recentes[indice % 2]:
        cor = dados.TIPOS[recente["tipo"]]["cor"]
        st.markdown(
            f'<div class="cs-card" style="border-left:6px solid {cor};margin-bottom:8px;">'
            f'<div style="font-weight:800;font-size:18px;color:#1A1A2E;">{recente["titulo"]}</div>'
            f'<div class="cs-meta" style="font-size:15px;">{recente["quando"]}</div></div>',
            unsafe_allow_html=True,
        )
        if st.button("✏️ Editar", key=f"editar_{indice}", width="stretch"):
            st.switch_page("pages/09_tutor_criar_atividade.py")
