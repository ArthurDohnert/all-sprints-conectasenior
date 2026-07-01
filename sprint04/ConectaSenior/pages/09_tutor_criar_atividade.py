import datetime

import streamlit as st

from conectasenior import componentes as ui, dados
from conectasenior.db.engine import SessionLocal
from conectasenior.repositories import usuario_repo
from conectasenior.services import atividade_service

_DURACAO_MINUTOS = {"30min": 30, "1h": 60, "1h30": 90, "2h": 120}
_MINUTOS_DURACAO = {v: k for k, v in _DURACAO_MINUTOS.items()}

ui.voltar_inicio()

editar_id = st.session_state.get("editar_atividade_id")
editando = False
atv_data = None

if editar_id:
    atv_data = atividade_service.buscar_para_editar(editar_id)
    if atv_data:
        editando = True
    else:
        st.session_state.pop("editar_atividade_id", None)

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

    if st.session_state.get("atividade_editada"):
        ui.barra_topo("Atividade Atualizada")
        ui.aviso(
            "<strong>✅ Atividade atualizada com sucesso!</strong>",
            "#E8F8EF",
            "#27AE60",
        )
        if st.button("Voltar ao Painel", key="verde_voltar_painel_edit", width="stretch"):
            st.session_state["atividade_editada"] = False
            st.session_state.pop("editar_atividade_id", None)
            st.session_state.pop("editar_form_init", None)
            st.switch_page("pages/08_tutor_painel.py")
        st.stop()

    if editando:
        ui.barra_topo("Editar Atividade")
    else:
        ui.barra_topo("Nova Atividade")

    if editando and "editar_form_init" not in st.session_state:
        st.session_state["tipo_atividade"] = atv_data["tipo"]
        duracao_key = _MINUTOS_DURACAO.get(atv_data["duracao_minutos"], "1h")
        st.session_state["duracao_atividade"] = duracao_key
        st.session_state["editar_form_init"] = True

    titulo_default = atv_data["titulo"] if editando else ""
    titulo = st.text_input("Título da atividade", value=titulo_default, placeholder="Ex.: Roda de conversa")

    tipo = st.segmented_control(
        "Tipo de atividade",
        options=list(dados.TIPOS),
        format_func=lambda chave: dados.TIPOS[chave]["rotulo"],
        default="fisica",
        key="tipo_atividade",
    )

    data_default = atv_data["data_hora"].date() if editando else datetime.date.today()
    hora_default = atv_data["data_hora"].time() if editando else datetime.time(14, 0)

    coluna_data, coluna_hora = st.columns(2)
    with coluna_data:
        data_val = st.date_input("Data", value=data_default, format="DD/MM/YYYY")
    with coluna_hora:
        hora_val = st.time_input("Horário de início", value=hora_default)

    duracao_opcao = st.segmented_control(
        "Duração", list(_DURACAO_MINUTOS.keys()), default="1h", key="duracao_atividade"
    )
    duracao_min = _DURACAO_MINUTOS.get(duracao_opcao, 60)

    descricao_default = atv_data["descricao"] if editando else ""
    descricao = st.text_area(
        "Descrição (opcional)", value=descricao_default,
        placeholder="Conte mais sobre a atividade..."
    )

    if data_val and hora_val:
        data_hora_nova = datetime.datetime.combine(data_val, hora_val)
        excluir = editar_id if editando else None
        conflito = atividade_service.verificar_conflito(data_hora_nova, duracao_min, excluir_id=excluir)
        if conflito:
            ui.aviso(
                f"<strong>⚠️ Conflito com atividade existente:</strong> "
                f"{conflito['titulo']} — {conflito['dia']} às {conflito['hora']}",
                "#FEF0E6",
                "#1A1A2E",
            )

    if not editando:
        db = SessionLocal()
        try:
            seniors = usuario_repo.listar_seniors_do_tutor(db, ui.usuario_id_atual())
        finally:
            db.close()

        todos = st.toggle("Enviar para todos os membros", value=True)
        senior_ids_selecionados = []
        if not todos:
            st.markdown("**Selecione os membros:**")
            for s in seniors:
                if st.checkbox(s.nome, key=f"membro_{s.id}"):
                    senior_ids_selecionados.append(s.id)
        else:
            senior_ids_selecionados = [s.id for s in seniors]

    st.write("")

    if editando:
        if st.button("Salvar Alterações", type="primary", key="verde_salvar_edicao", width="stretch"):
            if not titulo.strip():
                st.error("Informe o título da atividade.")
            elif not data_val or not hora_val:
                st.error("Informe a data e o horário.")
            else:
                data_hora_nova = datetime.datetime.combine(data_val, hora_val)
                conflito = atividade_service.verificar_conflito(
                    data_hora_nova, duracao_min, excluir_id=editar_id
                )
                if conflito:
                    st.error(f"Não é possível salvar: conflito com '{conflito['titulo']}' no mesmo horário.")
                else:
                    atividade_service.atualizar_atividade(
                        atividade_id=editar_id,
                        titulo=titulo.strip(),
                        descricao=descricao.strip(),
                        tipo=tipo or "fisica",
                        data_hora=data_hora_nova,
                        duracao_minutos=duracao_min,
                    )
                    st.session_state["atividade_editada"] = True
                    st.rerun()
    else:
        if st.button("Criar Atividade", type="primary", key="verde_criar", width="stretch"):
            if not titulo.strip():
                st.error("Informe o título da atividade.")
            elif not data_val or not hora_val:
                st.error("Informe a data e o horário.")
            else:
                data_hora_nova = datetime.datetime.combine(data_val, hora_val)
                conflito = atividade_service.verificar_conflito(data_hora_nova, duracao_min)
                if conflito:
                    st.error(
                        f"Não é possível criar: conflito com '{conflito['titulo']}' no mesmo horário."
                    )
                else:
                    atividade_service.criar_atividade(
                        titulo=titulo.strip(),
                        descricao=descricao.strip(),
                        tipo=tipo or "fisica",
                        data_hora=data_hora_nova,
                        duracao_minutos=duracao_min,
                        tutor_id=ui.usuario_id_atual(),
                        senior_ids=senior_ids_selecionados,
                    )
                    st.session_state["atividade_criada"] = True
                    st.rerun()

    if st.button("Cancelar", width="stretch"):
        st.session_state.pop("editar_atividade_id", None)
        st.session_state.pop("editar_form_init", None)
        st.switch_page("pages/08_tutor_painel.py")
