import streamlit as st

from conectasenior import componentes as ui, dados

ui.voltar_inicio()
ui.barra_topo("Jogos e Passatempos")

st.markdown(
    '<div style="background:linear-gradient(135deg,#E87722,#F39C4A);border-radius:14px;'
    'padding:18px;margin-bottom:14px;">'
    '<div style="color:#fff;font-weight:800;font-size:20px;">🎱 Bingo ao Vivo</div>'
    '<div style="color:rgba(255,255,255,.92);font-weight:600;">Acontecendo agora!</div></div>',
    unsafe_allow_html=True,
)
if st.button("Entrar no Bingo", type="primary", width="stretch"):
    st.session_state["atividade_sel"] = "bingo"
    st.session_state["ver_detalhe"] = True
    st.switch_page("pages/02_atividades.py")

st.write("")
colunas = st.columns(4)
for coluna, jogo in zip(colunas, dados.JOGOS):
    with coluna:
        st.markdown(
            f'<div class="cs-card" style="text-align:center;">'
            f'<div style="font-size:46px;">{jogo["emoji"]}</div>'
            f'<div style="font-weight:800;font-size:17px;color:#1A1A2E;">{jogo["nome"]}</div>'
            "</div>",
            unsafe_allow_html=True,
        )
        if st.button("Jogar", key=f"jogar_{jogo['nome']}", type="primary", width="stretch"):
            st.toast(f"Abrindo {jogo['nome']}...")
