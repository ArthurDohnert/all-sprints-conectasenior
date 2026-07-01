import streamlit as st

from conectasenior import componentes as ui, dados

ui.voltar_inicio()
ui.barra_topo("Mensagens")

coluna_contatos, coluna_conversa = st.columns([2, 3])

with coluna_contatos:
    st.text_input(
        "Buscar conversa",
        placeholder="🔍 Buscar conversa...",
        label_visibility="collapsed",
    )
    for contato in dados.CONTATOS:
        coluna_avatar, coluna_dados = st.columns([1, 6])
        with coluna_avatar:
            st.markdown(ui.avatar(contato["iniciais"]), unsafe_allow_html=True)
        with coluna_dados:
            rotulo = f"{contato['nome']} — {contato['previa']}"
            if contato["nao_lidas"]:
                rotulo += f"  ({contato['nao_lidas']} novas)"
            if st.button(rotulo, key=f"linha_contato_{contato['id']}", width="stretch"):
                st.session_state["conversa_aberta"] = contato["id"]
                st.session_state["mensagens"] = list(dados.CONVERSA_INICIAL)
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
        contato = next(c for c in dados.CONTATOS if c["id"] == aberta)
        st.markdown(
            f"<div style='font-weight:800;font-size:20px;color:#1A3A6B;margin-bottom:10px;'>"
            f"{contato['nome']}</div>",
            unsafe_allow_html=True,
        )
        for mensagem in st.session_state.get("mensagens", []):
            ui.bolha(mensagem["texto"], eu=mensagem["de"] == "eu")

        with st.form("nova_mensagem", clear_on_submit=True):
            texto = st.text_input(
                "Mensagem",
                placeholder="Escreva uma mensagem...",
                label_visibility="collapsed",
            )
            enviar = st.form_submit_button("Enviar ➤", type="primary", width="stretch")
        if enviar and texto.strip():
            st.session_state["mensagens"].append({"de": "eu", "texto": texto.strip()})
            st.rerun()
