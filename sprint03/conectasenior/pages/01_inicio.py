import streamlit as st

from conectasenior import componentes as ui, dados

nao_lidas = sum(1 for n in dados.NOTIFICACOES if not n["lida"])
ui.cabecalho_home(nao_lidas)

coluna_saudacao, coluna_proxima = st.columns(2)
with coluna_saudacao:
    st.markdown(
        f'<div class="cs-card"><div style="font-size:24px;font-weight:900;color:#1A1A2E;">'
        f"Olá, {dados.SENIOR['primeiro']}! Bom dia 😊</div>"
        f'<div class="cs-meta">{dados.DATA_DEMO}</div></div>',
        unsafe_allow_html=True,
    )
with coluna_proxima:
    proxima = dados.ATIVIDADES[0]
    st.markdown(
        f'<div class="cs-card" style="border-left:8px solid #E87722;">'
        '<div style="color:#E87722;font-weight:700;font-size:15px;">PRÓXIMA ATIVIDADE</div>'
        f"<h3>{proxima['titulo']}</h3>"
        '<div class="cs-meta" style="font-size:17px;">Hoje às 10h</div>'
        '<div style="color:#E87722;font-weight:700;font-size:16px;margin-top:4px;">'
        "⏳ Em 2 horas</div></div>",
        unsafe_allow_html=True,
    )
    if st.button("Entrar", key="verde_entrar_proxima", type="primary", width="stretch"):
        st.session_state["atividade_sel"] = proxima["id"]
        st.session_state["ver_detalhe"] = True
        st.switch_page("pages/02_atividades.py")

st.write("")
navegacao = st.columns(4)
with navegacao[0]:
    if st.button("📅 Atividades", width="stretch"):
        st.switch_page("pages/02_atividades.py")
with navegacao[1]:
    if st.button("💬 Mensagens", width="stretch"):
        st.switch_page("pages/03_mensagens.py")
with navegacao[2]:
    if st.button("🎮 Jogos", width="stretch"):
        st.switch_page("pages/04_jogos.py")
with navegacao[3]:
    if st.button("🎬 Aulas", width="stretch"):
        st.switch_page("pages/05_aulas.py")

st.write("")
_, centro_ajuda, _ = st.columns([2, 1, 2])
with centro_ajuda:
    if st.button("❓ Central de Ajuda", width="stretch"):
        st.switch_page("pages/06_ajuda.py")
