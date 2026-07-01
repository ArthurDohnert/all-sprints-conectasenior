import streamlit as st

from conectasenior import componentes as ui
from conectasenior.services import mensagem_service

ui.voltar_inicio()
ui.barra_topo("Mensagens")

usuario_id = ui.usuario_id_atual()
contatos = mensagem_service.listar_contatos(usuario_id)

coluna_contatos, coluna_conversa = st.columns([2, 3])

with coluna_contatos:
    st.text_input(
        "Buscar conversa",
        placeholder="🔍 Buscar conversa...",
        label_visibility="collapsed",
    )
    for contato in contatos:
        coluna_avatar, coluna_dados = st.columns([1, 6])
        with coluna_avatar:
            st.markdown(ui.avatar(contato["iniciais"]), unsafe_allow_html=True)
        with coluna_dados:
            rotulo = f"{contato['nome']} — {contato['previa']}" if contato["previa"] else contato["nome"]
            if contato["nao_lidas"]:
                rotulo += f"  ({contato['nao_lidas']} novas)"
            if st.button(rotulo, key=f"linha_contato_{contato['id']}", width="stretch"):
                st.session_state["conversa_aberta"] = contato["id"]
                st.rerun()

with coluna_conversa:
    aberta = st.session_state.get("conversa_aberta")
    if not aberta:
        st.markdown(
            '<div class="cs-card" style="text-align:center;padding:48px;color:#6B7280;">'
            '<div style="font-size:46px;">💬</div>'
            '<div style="font-weight:700;font-size:18px;">Selecione uma conversa para começar.</div></div>',
            unsafe_allow_html=True,
        )
    else:
        contato_atual = next((c for c in contatos if c["id"] == aberta), None)
        nome_contato = contato_atual["nome"] if contato_atual else "Conversa"
        st.markdown(
            f"<div style='font-weight:800;font-size:20px;color:#1A3A6B;margin-bottom:10px;'>"
            f"{nome_contato}</div>",
            unsafe_allow_html=True,
        )
        mensagens = mensagem_service.listar_conversa(usuario_id, aberta)
        for msg in mensagens:
            ui.bolha(msg["texto"], eu=msg["de"] == "eu")

        with st.form("nova_mensagem", clear_on_submit=True):
            texto = st.text_input(
                "Mensagem",
                placeholder="Escreva uma mensagem...",
                label_visibility="collapsed",
            )
            enviar = st.form_submit_button("Enviar ➤", type="primary", width="stretch")
        if enviar and texto.strip():
            mensagem_service.enviar_mensagem(usuario_id, aberta, texto.strip())
            st.rerun()
