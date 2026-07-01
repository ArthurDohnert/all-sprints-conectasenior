import streamlit as st

from conectasenior import componentes as ui, dados

ui.voltar_inicio()
ui.barra_topo("Participantes — Yoga")

if "participantes" not in st.session_state:
    st.session_state["participantes"] = [dict(p) for p in dados.PARTICIPANTES]

lista = st.session_state["participantes"]
confirmados = sum(1 for p in lista if p["presente"])
ausentes = len(lista) - confirmados

st.markdown(
    '<p style="font-weight:700;font-size:18px;">'
    f'<span style="color:#27AE60;">{confirmados} confirmados</span> • '
    f'<span style="color:#C0392B;">{ausentes} ausentes</span></p>',
    unsafe_allow_html=True,
)

filtro = st.segmented_control(
    "Filtro", ["Todos", "Confirmados", "Ausentes"], default="Todos", key="filtro_presenca"
)
if filtro == "Confirmados":
    visiveis = [p for p in lista if p["presente"]]
elif filtro == "Ausentes":
    visiveis = [p for p in lista if not p["presente"]]
else:
    visiveis = lista

colunas_participantes = st.columns(2)
for indice, participante in enumerate(visiveis):
    with colunas_participantes[indice % 2]:
        coluna_avatar, coluna_nome, coluna_acao = st.columns([1, 4, 3])
        with coluna_avatar:
            st.markdown(ui.avatar(participante["iniciais"]), unsafe_allow_html=True)
        with coluna_nome:
            st.markdown(f"**{participante['nome']}**")
        with coluna_acao:
            if participante["presente"]:
                alternar = st.button(
                    "Presente ✓", key=f"verde_presenca_{participante['nome']}", width="stretch"
                )
            else:
                alternar = st.button(
                    "Ausente ✗", key=f"vermelho_presenca_{participante['nome']}", width="stretch"
                )
            if alternar:
                participante["presente"] = not participante["presente"]
                st.rerun()

st.write("")
coluna_adicionar, coluna_salvar, _ = st.columns([1, 1, 2])
with coluna_adicionar:
    if st.button("➕ Adicionar participante", width="stretch"):
        st.toast("Selecione um membro para adicionar.")
with coluna_salvar:
    if st.button("Salvar Presença", type="primary", key="verde_salvar", width="stretch"):
        st.success("Presença salva com sucesso!")
