import streamlit as st

from conectasenior import componentes as ui
from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import usuario_repo
from conectasenior.services.auth_service import hash_senha


def _encerrar_cadastro():
    for chave in ("cadastrando", "cadastro_sucesso", "novo_membro_nome"):
        st.session_state.pop(chave, None)


ui.voltar_inicio()

tutor_id = ui.usuario_id_atual()

if st.session_state.get("cadastro_sucesso"):
    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        ui.barra_topo("Cadastrar Membro")
        primeiro_nome = st.session_state.get("novo_membro_nome", "Membro").split(" ")[0]
        ui.aviso(
            f"<strong>✅ {primeiro_nome} foi cadastrado!</strong><br>"
            "<span>O membro já pode fazer login com o e-mail e senha definidos.</span>",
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
        contato_email = st.text_input("E-mail (login)", placeholder="exemplo@email.com")
        senha_membro = st.text_input("Senha", placeholder="Mínimo 6 caracteres", type="password")
        contato_tel = st.text_input("Telefone (opcional)", placeholder="(11) 99999-0000")

        if st.button("Cadastrar Membro", type="primary", key="verde_cadastrar", width="stretch"):
            if not nome.strip():
                st.error("Informe o nome completo.")
            elif not (contato_email or "").strip():
                st.error("Informe o e-mail para login.")
            elif len(senha_membro) < 6:
                st.error("A senha deve ter pelo menos 6 caracteres.")
            else:
                db = SessionLocal()
                try:
                    if usuario_repo.email_existe(db, contato_email.strip()):
                        st.error("Este e-mail já está cadastrado.")
                    else:
                        usuario_repo.criar(
                            db,
                            nome=nome.strip(),
                            email=contato_email.strip(),
                            telefone=contato_tel.strip() if contato_tel and contato_tel.strip() else None,
                            senha_hash=hash_senha(senha_membro),
                            tipo_perfil="senior",
                            ativo=True,
                            tutor_id=tutor_id,
                        )
                        db.commit()
                        st.session_state["novo_membro_nome"] = nome.strip()
                        st.session_state["cadastro_sucesso"] = True
                        st.rerun()
                finally:
                    db.close()

else:
    ui.barra_topo("Membros da Comunidade")
    st.text_input("Buscar membro", placeholder="🔍 Buscar membro...", label_visibility="collapsed")

    db = SessionLocal()
    try:
        membros = usuario_repo.listar_seniors_do_tutor(db, tutor_id)
    finally:
        db.close()

    if not membros:
        st.markdown(
            '<div class="cs-card" style="text-align:center;padding:20px;color:#6B7280;">'
            "Nenhum membro cadastrado ainda.</div>",
            unsafe_allow_html=True,
        )
    else:
        colunas = st.columns(2)
        for indice, membro in enumerate(membros):
            with colunas[indice % 2]:
                coluna_avatar, coluna_dados, coluna_status = st.columns([1, 5, 2])
                contato = membro.email or membro.telefone or ""
                with coluna_avatar:
                    st.markdown(ui.avatar(membro.iniciais), unsafe_allow_html=True)
                with coluna_dados:
                    st.markdown(f"**{membro.nome}**  \n{contato}")
                with coluna_status:
                    st.markdown(ui.badge("Ativo", "#27AE60"), unsafe_allow_html=True)

    st.write("")
    coluna_cadastrar, _ = st.columns([1, 2])
    with coluna_cadastrar:
        if st.button("➕ Cadastrar novo membro", type="primary", key="laranja_cadastrar", width="stretch"):
            st.session_state["cadastrando"] = True
            st.rerun()
