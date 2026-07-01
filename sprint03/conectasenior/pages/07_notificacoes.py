import streamlit as st

from conectasenior import componentes as ui, dados

if "notificacoes" not in st.session_state:
    st.session_state["notificacoes"] = [dict(n) for n in dados.NOTIFICACOES]

ui.voltar_inicio()

cabecalho, acao = st.columns([4, 1], vertical_alignment="center")
with cabecalho:
    ui.barra_topo("Notificações")
with acao:
    if st.button("Marcar todas como lidas", width="stretch"):
        for notificacao in st.session_state["notificacoes"]:
            notificacao["lida"] = True
        st.rerun()

colunas = st.columns(2)
for indice, notificacao in enumerate(st.session_state["notificacoes"]):
    with colunas[indice % 2]:
        ui.item_notificacao(notificacao)
