import datetime

import streamlit as st

from conectasenior import componentes as ui, dados
from conectasenior.services import atividade_service

_DIAS_EXTENSO = {
    0: "Segunda-feira", 1: "Terça-feira", 2: "Quarta-feira", 3: "Quinta-feira",
    4: "Sexta-feira", 5: "Sábado", 6: "Domingo",
}
_MESES_PT = {
    1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril",
    5: "maio", 6: "junho", 7: "julho", 8: "agosto",
    9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro",
}


def mostrar_calendario():
    ui.barra_topo("Atividades")

    if "data_sel" not in st.session_state:
        st.session_state["data_sel"] = datetime.date.today()
    data = st.session_state["data_sel"]

    coluna_seletor, coluna_lista = st.columns([2, 3])
    with coluna_seletor:
        seta_esquerda, centro, seta_direita = st.columns([1, 3, 1], vertical_alignment="center")
        with seta_esquerda:
            if st.button("◀", key="dia_anterior", width="stretch"):
                st.session_state["data_sel"] = data - datetime.timedelta(days=1)
                st.rerun()
        with centro:
            nome_dia = _DIAS_EXTENSO[data.weekday()]
            data_label = f"{data.day} de {_MESES_PT[data.month]}"
            st.markdown(
                "<div style='text-align:center;'>"
                f"<div style='font-size:24px;font-weight:900;color:#1A3A6B;"
                f"text-transform:uppercase;'>{nome_dia}</div>"
                f"<div style='font-size:16px;color:#6B7280;'>{data_label}</div></div>",
                unsafe_allow_html=True,
            )
        with seta_direita:
            if st.button("▶", key="dia_proximo", width="stretch"):
                st.session_state["data_sel"] = data + datetime.timedelta(days=1)
                st.rerun()

    with coluna_lista:
        atividades = atividade_service.listar_por_data(data)
        if not atividades:
            st.markdown(
                '<div class="cs-card" style="text-align:center;padding:28px;">'
                '<div style="font-size:46px;">😊</div>'
                '<div style="font-weight:800;font-size:19px;color:#1A1A2E;">Nenhuma atividade neste dia.</div>'
                '<div class="cs-meta">Aproveite para descansar!</div></div>',
                unsafe_allow_html=True,
            )
        else:
            for atv in atividades:
                ui.card_atividade(atv)
                if st.button("Ver detalhes", key=f"ver_{atv['id']}", type="primary", width="stretch"):
                    st.session_state["atividade_sel"] = atv["id"]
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

        data_hora = atividade["_data_hora"]
        delta = data_hora - datetime.datetime.now()
        minutos_ate = int(delta.total_seconds() // 60)
        if minutos_ate > 0:
            h, m = divmod(minutos_ate, 60)
            if h > 0 and m > 0:
                tempo_str = f"{h}h {m}min"
            elif h > 0:
                tempo_str = f"{h}h"
            else:
                tempo_str = f"{m}min"
            ui.aviso(
                f'<strong style="font-size:18px;">⏳ Começa em {tempo_str}</strong><br>'
                '<span style="opacity:.9;">Prepare-se para participar!</span>',
                "#FEF0E6",
                "#E87722",
            )
        elif atividade["status"] == "em_andamento":
            ui.aviso(
                '<strong style="font-size:18px;">▶ Acontecendo agora!</strong>',
                "#E8F8EF",
                "#27AE60",
            )

        st.toggle("🔔 Receber lembrete", value=True, key="lembrete")

        usuario_id = ui.usuario_id_atual()
        perfil = ui.perfil_atual()

        if perfil == "senior":
            inscrito = atividade_service.esta_inscrito(usuario_id, atividade["id"])
            if inscrito:
                ui.aviso(
                    "<strong>✓ Você está inscrita nesta atividade!</strong><br>"
                    "<span>Bom proveito. O lembrete continuará ativo até o início.</span>",
                    "#E8F8EF",
                    "#27AE60",
                )
                if st.button("Voltar para Atividades", key="voltar_apos_entrar", width="stretch"):
                    st.session_state["ver_detalhe"] = False
                    st.rerun()
            else:
                if st.button("Entrar na Atividade", key="verde_entrar_atividade", type="primary", width="stretch"):
                    atividade_service.inscrever_senior(usuario_id, atividade["id"])
                    st.rerun()


ui.voltar_inicio()

if st.session_state.get("ver_detalhe"):
    atividade_id = st.session_state.get("atividade_sel")
    selecionada = None
    if atividade_id is not None:
        if isinstance(atividade_id, int) or (isinstance(atividade_id, str) and atividade_id.isdigit()):
            selecionada = atividade_service.buscar_por_id_dict(int(atividade_id))
    if selecionada is None:
        st.session_state["ver_detalhe"] = False
        st.rerun()
    else:
        mostrar_detalhe(selecionada)
else:
    mostrar_calendario()
