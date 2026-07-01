import streamlit as st

from conectasenior import componentes as ui
from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import usuario_repo
from conectasenior.services.auth_service import hash_senha, verificar_credenciais

_, centro, _ = st.columns([1, 1.4, 1])
with centro:
    st.markdown(
        """
        <div style="background:linear-gradient(160deg,#1A3A6B,#22508F);border-radius:18px;
        padding:34px 20px;text-align:center;margin-bottom:24px;">
          <div style="font-size:46px;">🤝</div>
          <div style="color:#fff;font-size:30px;font-weight:900;">ConectaSênior</div>
          <div style="color:rgba(255,255,255,.85);font-size:16px;margin-top:6px;">
            Conectando pessoas, fortalecendo comunidades</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.get("cadastro_tutor"):
        st.markdown(
            '<p style="font-size:20px;font-weight:800;color:#1A1A2E;text-align:center;">'
            "Cadastro de Tutor</p>",
            unsafe_allow_html=True,
        )

        nome = st.text_input("Nome completo", placeholder="Ex.: Ana Paula Souza")
        email_cad = st.text_input("E-mail", placeholder="exemplo@email.com", key="cad_email")
        senha_cad = st.text_input("Senha", placeholder="Mínimo 6 caracteres", type="password", key="cad_senha")
        senha_conf = st.text_input("Confirmar senha", placeholder="Repita a senha", type="password", key="cad_conf")

        if st.button("Cadastrar", type="primary", key="verde_cadastrar_tutor", width="stretch"):
            if not nome.strip():
                st.error("Informe o nome completo.")
            elif not email_cad.strip():
                st.error("Informe o e-mail.")
            elif len(senha_cad) < 6:
                st.error("A senha deve ter pelo menos 6 caracteres.")
            elif senha_cad != senha_conf:
                st.error("As senhas não coincidem.")
            else:
                db = SessionLocal()
                try:
                    if usuario_repo.email_existe(db, email_cad.strip()):
                        st.error("Este e-mail já está cadastrado.")
                    else:
                        usuario_repo.criar(
                            db,
                            nome=nome.strip(),
                            email=email_cad.strip(),
                            senha_hash=hash_senha(senha_cad),
                            tipo_perfil="tutor",
                            ativo=True,
                        )
                        db.commit()
                        st.session_state["cadastro_tutor"] = False
                        st.success("Cadastro realizado! Faça login com suas credenciais.")
                        st.rerun()
                finally:
                    db.close()

        if st.button("← Voltar para Login", width="stretch"):
            st.session_state["cadastro_tutor"] = False
            st.rerun()

    else:
        email = st.text_input("Seu e-mail ou telefone", placeholder="exemplo@email.com")
        senha = st.text_input("Sua senha", placeholder="••••••••", type="password")

        if st.button("Entrar", type="primary", width="stretch"):
            if not email.strip() or not senha.strip():
                st.error("Por favor, informe seu e-mail/telefone e sua senha.")
            else:
                db = SessionLocal()
                try:
                    usuario = verificar_credenciais(db, email.strip(), senha.strip())
                finally:
                    db.close()
                if usuario:
                    ui.fazer_login(usuario.id, usuario.tipo_perfil)
                else:
                    st.error("E-mail/telefone ou senha incorretos.")

        if st.button("Esqueci minha senha", width="stretch"):
            st.info(
                "Procure seu tutor para redefinir a sua senha com segurança. "
                "Caso você seja um tutor, entre em contato com nossa equipe: "
                "suporte@conectasenior.com"
            )

        st.markdown("---")

        if st.button("Cadastrar como Tutor", key="laranja_cadastrar_tutor", width="stretch"):
            st.session_state["cadastro_tutor"] = True
            st.rerun()
