import streamlit as st

from conectasenior import componentes as ui, dados

ui.voltar_inicio()

aberta = st.session_state.get("aula_aberta")

if aberta:
    aula = next(a for a in dados.AULAS if a["id"] == aberta)
    ui.barra_topo(aula["titulo"])

    coluna_voltar, _ = st.columns([1, 3])
    with coluna_voltar:
        if st.button("← Voltar para Aulas", width="stretch"):
            st.session_state["aula_aberta"] = None
            st.rerun()

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        st.markdown(
            '<div style="height:380px;background:#1A1A2E;border-radius:14px;display:flex;'
            'align-items:center;justify-content:center;margin-bottom:12px;">'
            '<span style="color:#fff;font-size:72px;">▶</span></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div style="font-weight:800;font-size:21px;color:#1A1A2E;">{aula["titulo"]}</div>'
            f'<div class="cs-meta">{aula["instrutor"]} • {aula["duracao"]}</div>'
            '<div style="height:10px;background:#E8EDF5;border-radius:999px;margin-top:10px;">'
            '<div style="height:10px;width:35%;background:#1A3A6B;border-radius:999px;"></div></div>'
            '<div style="display:flex;justify-content:space-between;color:#6B7280;font-weight:600;'
            f'font-size:14px;margin:4px 0 12px;"><span>00:14</span><span>{aula["duracao"]}</span></div>',
            unsafe_allow_html=True,
        )

        tocando = st.session_state.get("tocando", True)
        voltar, central, avancar = st.columns(3)
        with voltar:
            st.button("⏮ 10s", key="retroceder", width="stretch")
        with central:
            if st.button("⏸ Pausar" if tocando else "▶ Reproduzir", key="play_pause", type="primary", width="stretch"):
                st.session_state["tocando"] = not tocando
                st.rerun()
        with avancar:
            st.button("⏭ 10s", key="avancar", width="stretch")
else:
    ui.barra_topo("Aulas Gravadas")
    categoria = st.segmented_control(
        "Categoria",
        dados.CATEGORIAS_AULA,
        default="Todas",
        key="categoria_aula",
        label_visibility="collapsed",
    )
    if categoria in (None, "Todas"):
        lista = dados.AULAS
    else:
        lista = [a for a in dados.AULAS if a["categoria"] == categoria]

    colunas = st.columns(2)
    for indice, aula in enumerate(lista):
        with colunas[indice % 2]:
            st.markdown(
                '<div class="cs-card" style="padding:0;overflow:hidden;">'
                f'<div style="height:160px;background:{aula["cor"]};display:flex;align-items:center;'
                'justify-content:center;position:relative;">'
                '<span style="color:#fff;font-size:52px;">▶</span>'
                '<span style="position:absolute;bottom:8px;right:8px;background:rgba(0,0,0,.55);'
                'color:#fff;border-radius:6px;padding:2px 8px;font-size:13px;font-weight:700;">'
                f'{aula["duracao"]}</span></div>'
                '<div style="padding:14px;">'
                f'<div style="font-weight:800;font-size:19px;color:#1A1A2E;">{aula["titulo"]}</div>'
                f'<div class="cs-meta">{aula["instrutor"]}</div></div></div>',
                unsafe_allow_html=True,
            )
            if st.button("Assistir", key=f"assistir_{aula['id']}", type="primary", width="stretch"):
                st.session_state["aula_aberta"] = aula["id"]
                st.session_state["tocando"] = True
                st.rerun()
