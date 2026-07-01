import streamlit as st

from conectasenior import componentes as ui, dados


def _encerrar_cadastro():
    for chave in ("cadastrando", "cadastro_sucesso", "novo_membro_nome"):
        st.session_state.pop(chave, None)


ui.voltar_inicio()

if st.session_state.get("cadastro_sucesso"):
    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        ui.barra_topo("Cadastrar Membro")
        primeiro_nome = st.session_state.get("novo_membro_nome", "Membro").split(" ")[0]
        ui.aviso(
            f"<strong>✅ {primeiro_nome} foi cadastrado!</strong><br>"
            "<span>Credenciais de acesso enviadas.</span>",
            "#E8F8EF",
            "#27AE60",
        )
        if st.button("Concluir", key="verde_concluir", width="stretch"):
            _encerrar_cadastro()
            st.rerun()

elif st.session_state.get("cadastrando"):
    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        ui.barra_topo("Cadastrar Membro")
        if st.button("← Voltar", width="stretch"):
            _encerrar_cadastro()
            st.rerun()

        nome = st.text_input("Nome completo", placeholder="Ex.: João Batista Souza")
        canal = st.segmented_control(
            "Forma de contato", ["E-mail", "Telefone"], default="E-mail", key="canal_contato"
        )
        if canal == "Telefone":
            st.text_input("Telefone", placeholder="(11) 99999-0000")
        else:
            st.text_input("E-mail", placeholder="exemplo@email.com")

        if st.button("Cadastrar Membro", type="primary", key="verde_cadastrar", width="stretch"):
            st.session_state["novo_membro_nome"] = nome.strip() or "Membro"
            st.session_state["cadastro_sucesso"] = True
            st.rerun()

else:
    ui.barra_topo("Membros da Comunidade")
    st.text_input("Buscar membro", placeholder="🔍 Buscar membro...", label_visibility="collapsed")

    colunas = st.columns(2)
    for indice, membro in enumerate(dados.MEMBROS):
        with colunas[indice % 2]:
            coluna_avatar, coluna_dados, coluna_status = st.columns([1, 5, 2])
            with coluna_avatar:
                st.markdown(ui.avatar(membro["iniciais"]), unsafe_allow_html=True)
            with coluna_dados:
                st.markdown(f"**{membro['nome']}**  \n{membro['contato']}")
            with coluna_status:
                st.markdown(ui.badge("Ativo", "#27AE60"), unsafe_allow_html=True)

    st.write("")
    coluna_cadastrar, _ = st.columns([1, 2])
    with coluna_cadastrar:
        if st.button("➕ Cadastrar novo membro", type="primary", key="laranja_cadastrar", width="stretch"):
            st.session_state["cadastrando"] = True
            st.rerun()
