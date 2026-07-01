import streamlit as st

from conectasenior import componentes as ui, dados

ui.voltar_inicio()
ui.barra_topo("Central de Ajuda")

st.markdown(
    '<h2 style="font-size:22px;font-weight:900;color:#1A1A2E;">Como posso te ajudar?</h2>',
    unsafe_allow_html=True,
)

coluna_esquerda, coluna_direita = st.columns(2)
for indice, tutorial in enumerate(dados.TUTORIAIS):
    coluna = coluna_esquerda if indice % 2 == 0 else coluna_direita
    with coluna, st.expander(f"{tutorial['emoji']}  {tutorial['titulo']}"):
        st.markdown(f"**{tutorial['descricao']}**")
        for numero, passo in enumerate(tutorial["passos"], start=1):
            st.markdown(
                '<div style="display:flex;gap:12px;align-items:start;margin-bottom:8px;">'
                '<span style="width:28px;height:28px;flex-shrink:0;border-radius:50%;'
                'background:#E87722;color:#fff;font-weight:700;display:inline-flex;'
                f'align-items:center;justify-content:center;">{numero}</span>'
                f'<span style="font-size:17px;line-height:1.5;color:#1A1A2E;">{passo}</span></div>',
                unsafe_allow_html=True,
            )
