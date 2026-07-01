import streamlit as st

from conectasenior import componentes as ui
from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import atividade_repo
from conectasenior.services import atividade_service

ui.voltar_inicio()

db = SessionLocal()
try:
    todas_atividades = atividade_repo.listar_todas(db)
finally:
    db.close()

if not todas_atividades:
    ui.barra_topo("Presença")
    st.info("Nenhuma atividade cadastrada ainda.")
    st.stop()

opcoes = {a.id: f"{a.titulo} — {a.data_hora.strftime('%d/%m às %Hh%M')}" for a in todas_atividades}
atividade_id = st.selectbox(
    "Selecionar atividade",
    options=list(opcoes.keys()),
    format_func=lambda k: opcoes[k],
    label_visibility="collapsed",
)

titulo_atividade = opcoes[atividade_id].split(" — ")[0]
ui.barra_topo(f"Participantes — {titulo_atividade}")

participantes = atividade_service.participantes_da_atividade(atividade_id)

confirmados = sum(1 for p in participantes if p["presenca"] == "completa")
ausentes = len(participantes) - confirmados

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
    visiveis = [p for p in participantes if p["presenca"] == "completa"]
elif filtro == "Ausentes":
    visiveis = [p for p in participantes if p["presenca"] != "completa"]
else:
    visiveis = participantes

if not visiveis:
    st.markdown(
        '<div class="cs-card" style="text-align:center;padding:20px;color:#6B7280;">'
        "Nenhum participante neste filtro.</div>",
        unsafe_allow_html=True,
    )

colunas_participantes = st.columns(2)
for indice, participante in enumerate(visiveis):
    with colunas_participantes[indice % 2]:
        coluna_avatar, coluna_nome, coluna_acao = st.columns([1, 4, 3])
        with coluna_avatar:
            st.markdown(ui.avatar(participante["iniciais"]), unsafe_allow_html=True)
        with coluna_nome:
            st.markdown(f"**{participante['nome']}**")
        with coluna_acao:
            presente = participante["presenca"] == "completa"
            if presente:
                if st.button(
                    "Presente ✓",
                    key=f"verde_presenca_{participante['participacao_id']}",
                    width="stretch",
                ):
                    atividade_service.registrar_presenca(participante["participacao_id"], "ausente")
                    st.rerun()
            else:
                if st.button(
                    "Ausente ✗",
                    key=f"vermelho_presenca_{participante['participacao_id']}",
                    width="stretch",
                ):
                    atividade_service.registrar_presenca(participante["participacao_id"], "completa")
                    st.rerun()

st.write("")
coluna_adicionar, coluna_salvar, _ = st.columns([1, 1, 2])
with coluna_adicionar:
    if st.button("➕ Adicionar participante", width="stretch"):
        st.toast("Selecione um membro para adicionar.")
with coluna_salvar:
    if st.button("Salvar Presença", type="primary", key="verde_salvar", width="stretch"):
        st.success("Presença registrada com sucesso!")
