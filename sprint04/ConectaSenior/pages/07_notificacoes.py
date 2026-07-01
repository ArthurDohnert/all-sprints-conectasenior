import streamlit as st

from conectasenior import componentes as ui
from conectasenior.services import notificacao_service

usuario_id = ui.usuario_id_atual()

ui.voltar_inicio()

cabecalho, acao = st.columns([4, 1], vertical_alignment="center")
with cabecalho:
    ui.barra_topo("Notificações")
with acao:
    if st.button("Marcar todas como lidas", width="stretch"):
        notificacao_service.marcar_todas_lidas(usuario_id)
        st.rerun()

notificacoes = notificacao_service.listar_notificacoes(usuario_id)
colunas = st.columns(2)
for indice, notificacao in enumerate(notificacoes):
    with colunas[indice % 2]:
        ui.item_notificacao(notificacao)
