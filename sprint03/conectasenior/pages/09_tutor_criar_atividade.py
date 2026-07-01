from datetime import date, time

import streamlit as st

from conectasenior import componentes as ui, dados

ui.voltar_inicio()

_, centro, _ = st.columns([1, 2, 1])
with centro:
    if st.session_state.get("atividade_criada"):
        ui.barra_topo("Atividade Criada")
        ui.aviso(
            "<strong>✅ Atividade criada!</strong><br>"
            "<span>A comunidade foi comunicada e a atividade entrou na agenda.</span>",
            "#E8F8EF",
            "#27AE60",
        )
        if st.button("Voltar ao Painel", key="verde_voltar_painel", width="stretch"):
            st.session_state["atividade_criada"] = False
            st.switch_page("pages/08_tutor_painel.py")
        st.stop()

    ui.barra_topo("Nova Atividade")

    titulo = st.text_input("Título da atividade", placeholder="Ex.: Roda de conversa")
    if not titulo.strip() or "yoga" in titulo.lower():
        ui.aviso(
            "<strong>⚠️ Já existe uma atividade neste horário:</strong> Yoga às 10h",
            "#FEF0E6",
            "#1A1A2E",
        )

    tipo = st.segmented_control(
        "Tipo de atividade",
        options=list(dados.TIPOS),
        format_func=lambda chave: dados.TIPOS[chave]["rotulo"],
        default="fisica",
        key="tipo_atividade",
    )

    coluna_data, coluna_hora = st.columns(2)
    with coluna_data:
        st.date_input("Data", value=date(2026, 6, 12), format="DD/MM/YYYY")
    with coluna_hora:
        st.time_input("Horário de início", value=time(14, 0))

    st.segmented_control("Duração", ["30min", "1h", "1h30", "2h"], default="1h", key="duracao_atividade")

    st.text_area("Descrição (opcional)", placeholder="Conte mais sobre a atividade...")

    todos = st.toggle("Enviar para todos os membros", value=True)
    if not todos:
        st.markdown("**Selecione os membros:**")
        for membro in dados.MEMBROS:
            st.checkbox(membro["nome"], key=f"membro_{membro['nome']}")

    st.write("")
    if st.button("Criar Atividade", type="primary", key="verde_criar", width="stretch"):
        st.session_state["atividade_criada"] = True
        st.rerun()
    if st.button("Cancelar", width="stretch"):
        st.switch_page("pages/08_tutor_painel.py")
