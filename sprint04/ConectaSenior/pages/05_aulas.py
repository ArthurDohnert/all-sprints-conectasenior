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
            'align-items:center;justify-content:center;margin-bottom:12px;position:relative;">'
            '<div style="text-align:center;">'
            '<div style="font-size:36px;font-weight:900;color:#E87722;'
            'background:rgba(0,0,0,.6);padding:18px 36px;border-radius:14px;">'
            'EM BREVE</div>'
            '<div style="color:rgba(255,255,255,.7);font-size:16px;margin-top:12px;">'
            'Este conteúdo ainda não está disponível.</div>'
            '</div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div style="font-weight:800;font-size:21px;color:#1A1A2E;">{aula["titulo"]}</div>'
            f'<div class="cs-meta">{aula["instrutor"]} • {aula["duracao"]}</div>',
            unsafe_allow_html=True,
        )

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
                st.rerun()
