import streamlit as st

from conectasenior import componentes as ui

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

    email = st.text_input("Seu e-mail ou telefone", placeholder="exemplo@email.com")
    senha = st.text_input("Sua senha", placeholder="••••••••", type="password")

    if st.button("Entrar", type="primary", width="stretch"):
        if not email.strip() or not senha.strip():
            st.error("Por favor, informe seu e-mail/telefone e sua senha.")
        else:
            ui.fazer_login("tutor" if "tutor" in email.lower() else "senior")

    if st.button("Esqueci minha senha", width="stretch"):
        st.info("Procure seu tutor para redefinir a sua senha com segurança.")

    st.markdown(
        '<p style="text-align:center;color:#6B7280;font-size:16px;margin-top:8px;">'
        'Primeira vez? <strong style="color:#1A1A2E;">Fale com seu tutor.</strong></p>',
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown(
        '<p style="text-align:center;color:#6B7280;font-weight:700;font-size:13px;">'
        "ACESSO RÁPIDO (DEMONSTRAÇÃO)</p>",
        unsafe_allow_html=True,
    )
    esquerda, direita = st.columns(2)
    with esquerda:
        if st.button("👤 Sênior", width="stretch"):
            ui.fazer_login("senior")
    with direita:
        if st.button("🎓 Tutor", key="laranja_tutor", width="stretch"):
            ui.fazer_login("tutor")
