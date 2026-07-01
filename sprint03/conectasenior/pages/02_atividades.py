import streamlit as st

from conectasenior import componentes as ui, dados

DIAS_EXTENSO = {
    1: "Segunda-feira", 2: "Terça-feira", 3: "Quarta-feira", 4: "Quinta-feira",
    5: "Sexta-feira", 6: "Sábado", 7: "Domingo",
}
DATAS = {n: f"{n} de junho" for n in DIAS_EXTENSO}
ATIVIDADES_DO_DIA = {5: "yoga", 6: "bingo"}


def mostrar_calendario():
    ui.barra_topo("Atividades")

    if "dia_sel" not in st.session_state:
        st.session_state["dia_sel"] = 5
    dia = st.session_state["dia_sel"]

    coluna_seletor, coluna_lista = st.columns([2, 3])
    with coluna_seletor:
        seta_esquerda, centro, seta_direita = st.columns([1, 3, 1], vertical_alignment="center")
        with seta_esquerda:
            if st.button("‹", key="dia_anterior", width="stretch"):
                st.session_state["dia_sel"] = 7 if dia == 1 else dia - 1
                st.rerun()
        with centro:
            st.markdown(
                "<div style='text-align:center;'>"
                f"<div style='font-size:24px;font-weight:900;color:#1A3A6B;"
                f"text-transform:uppercase;'>{DIAS_EXTENSO[dia]}</div>"
                f"<div style='font-size:16px;color:#6B7280;'>{DATAS[dia]}</div></div>",
                unsafe_allow_html=True,
            )
        with seta_direita:
            if st.button("›", key="dia_proximo", width="stretch"):
                st.session_state["dia_sel"] = 1 if dia == 7 else dia + 1
                st.rerun()
        st.markdown(
            "<p style='text-align:center;color:#6B7280;font-weight:600;margin-top:6px;'>"
            "Dias com atividades: Sexta-feira e Sábado</p>",
            unsafe_allow_html=True,
        )

    with coluna_lista:
        atividade = dados.atividade_por_id(ATIVIDADES_DO_DIA.get(dia))
        if atividade is None:
            st.markdown(
                '<div class="cs-card" style="text-align:center;padding:28px;">'
                '<div style="font-size:46px;">😊</div>'
                '<div style="font-weight:800;font-size:19px;color:#1A1A2E;">Nenhuma atividade neste dia.</div>'
                '<div class="cs-meta">Aproveite para descansar!</div></div>',
                unsafe_allow_html=True,
            )
        else:
            ui.card_atividade(atividade)
            if st.button("Ver detalhes", key=f"ver_{atividade['id']}", type="primary", width="stretch"):
                st.session_state["atividade_sel"] = atividade["id"]
                st.session_state["ver_detalhe"] = True
                st.rerun()


def mostrar_detalhe(atividade):
    tipo = dados.TIPOS[atividade["tipo"]]
    ui.barra_topo(atividade["titulo"])

    coluna_voltar, _ = st.columns([1, 3])
    with coluna_voltar:
        if st.button("← Voltar para Atividades", width="stretch"):
            st.session_state["ver_detalhe"] = False
            st.rerun()

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        st.markdown(ui.badge(tipo["rotulo"], tipo["cor"]), unsafe_allow_html=True)
        st.markdown(
            '<div class="cs-card" style="display:flex;justify-content:space-around;text-align:center;">'
            f'<div><div style="font-size:24px;">📅</div><div style="font-weight:700;">{atividade["data"]}</div></div>'
            f'<div><div style="font-size:24px;">⏰</div><div style="font-weight:700;">{atividade["hora"]}</div></div>'
            f'<div><div style="font-size:24px;">⏱</div><div style="font-weight:700;">{atividade["duracao"]}</div></div>'
            "</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<p style="font-size:18px;line-height:1.6;color:#1A1A2E;">{atividade["descricao"]}</p>'
            f'<p style="font-weight:700;font-size:18px;color:#1A1A2E;">'
            f'👥 {atividade["participantes"]} participantes confirmados</p>',
            unsafe_allow_html=True,
        )

        ui.aviso(
            '<strong style="font-size:18px;">⏳ Começa em 1h 30min</strong><br>'
            '<span style="opacity:.9;">Prepare-se para participar!</span>',
            "#FEF0E6",
            "#E87722",
        )
        st.toggle("🔔 Receber lembrete", value=True, key="lembrete")

        entrou = f"entrou_{atividade['id']}"
        if st.session_state.get(entrou):
            ui.aviso(
                "<strong>✓ Você entrou na atividade!</strong><br>"
                "<span>Bom proveito. O lembrete continuará ativo até o início.</span>",
                "#E8F8EF",
                "#27AE60",
            )
            if st.button("Voltar para Atividades", key="voltar_apos_entrar", width="stretch"):
                st.session_state["ver_detalhe"] = False
                st.rerun()
        else:
            if st.button("Entrar na Atividade", key="verde_entrar_atividade", type="primary", width="stretch"):
                st.session_state[entrou] = True
                st.rerun()


ui.voltar_inicio()

if st.session_state.get("ver_detalhe"):
    selecionada = dados.atividade_por_id(st.session_state.get("atividade_sel")) or dados.ATIVIDADES[0]
    mostrar_detalhe(selecionada)
else:
    mostrar_calendario()
