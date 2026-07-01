"""Componentes de interface reutilizáveis e utilidades de sessão.

Os elementos puramente visuais (avatares, cartões, badges, balões de conversa)
são renderizados como HTML para reproduzir fielmente a identidade do protótipo.
A interatividade fica a cargo dos widgets nativos do Streamlit.
"""

import streamlit as st

from . import dados


def _html(conteudo):
    st.markdown(conteudo, unsafe_allow_html=True)


# --- Sessão -----------------------------------------------------------------

def fazer_login(usuario_id: int, perfil: str) -> None:
    st.session_state["logado"] = True
    st.session_state["perfil"] = perfil
    st.session_state["usuario_id"] = usuario_id
    st.rerun()


def sair():
    st.session_state.clear()
    st.rerun()


def perfil_atual() -> str:
    return st.session_state.get("perfil", "senior")


def usuario_id_atual() -> int:
    return st.session_state.get("usuario_id")


NAVEGACAO = {
    "senior": [
        ("pages/01_inicio.py", "Início", "🏠"),
        ("pages/02_atividades.py", "Atividades", "📅"),
        ("pages/03_mensagens.py", "Mensagens", "💬"),
        ("pages/04_jogos.py", "Jogos", "🎮"),
        ("pages/05_aulas.py", "Aulas", "🎬"),
        ("pages/06_ajuda.py", "Central de Ajuda", "❓"),
        ("pages/07_notificacoes.py", "Notificações", "🔔"),
    ],
    "tutor": [
        ("pages/08_tutor_painel.py", "Painel", "🏠"),
        ("pages/02_atividades.py", "Atividades", "📅"),
        ("pages/09_tutor_criar_atividade.py", "Criar Atividade", "➕"),
        ("pages/10_tutor_membros.py", "Membros", "👥"),
        ("pages/11_tutor_presenca.py", "Presença", "✅"),
        ("pages/03_mensagens.py", "Mensagens", "💬"),
        ("pages/07_notificacoes.py", "Notificações", "🔔"),
    ],
}


def barra_lateral(perfil, pagina_atual=None):
    """Desenha a navegação na barra lateral nativa, usando botões.

    Esconde-se a navegação automática do Streamlit (via CSS) e a troca de
    páginas é feita com st.switch_page, mantendo a estrutura multipage.
    """
    itens = NAVEGACAO.get(perfil, NAVEGACAO["senior"])
    titulo_atual = getattr(pagina_atual, "title", None)
    rotulo_perfil = "Tutor" if perfil == "tutor" else "Sênior"
    with st.sidebar:
        _html(
            '<div style="font-size:22px;font-weight:800;padding:4px 2px 0;">🤝 ConectaSênior</div>'
            f'<div style="font-size:15px;opacity:.85;padding:0 2px 12px;">Perfil: {rotulo_perfil}</div>'
        )
        for caminho, rotulo, icone in itens:
            destaque = "primary" if rotulo == titulo_atual else "secondary"
            if st.button(f"{icone}  {rotulo}", key=f"nav_{rotulo}", width="stretch", type=destaque):
                st.switch_page(caminho)
        st.divider()
        if st.button("🚪  Sair", key="nav_sair", width="stretch"):
            sair()


def voltar_inicio():
    """Botão para retornar à tela inicial do perfil. Use no topo de cada página."""
    if perfil_atual() == "tutor":
        destino, rotulo = "pages/08_tutor_painel.py", "🏠  Voltar ao Painel"
    else:
        destino, rotulo = "pages/01_inicio.py", "🏠  Voltar ao Início"
    coluna, _ = st.columns([1, 3])
    with coluna:
        if st.button(rotulo, key="voltar_inicio", width="stretch"):
            st.switch_page(destino)


# --- Elementos visuais ------------------------------------------------------

def avatar(iniciais, tamanho=44, cor="#1A3A6B"):
    return (
        f'<span class="cs-avatar" style="width:{tamanho}px;height:{tamanho}px;'
        f'background:{cor};font-size:{round(tamanho * 0.36)}px;">{iniciais}</span>'
    )


def badge(texto, fundo, cor="#fff"):
    return f'<span class="cs-badge" style="background:{fundo};color:{cor};">{texto}</span>'


def barra_topo(titulo):
    _html(f'<div class="cs-barra-topo">{titulo}</div>')


def cabecalho_home(n_notificacoes, is_tutor=False):
    """Cabeçalho da tela inicial: marca à esquerda e sino clicável à direita."""
    selo = badge("Tutor", "#E87722") if is_tutor else ""
    with st.container(key="cab_home"):
        marca, sino = st.columns([5, 1], vertical_alignment="center")
        with marca:
            _html(
                '<div style="display:flex;align-items:center;gap:8px;font-size:24px;'
                f'font-weight:800;">🤝 ConectaSênior {selo}</div>'
            )
        with sino:
            rotulo = f"🔔 {n_notificacoes}" if n_notificacoes else "🔔"
            if st.button(rotulo, key="sino_notificacoes", help="Ver notificações", width="stretch"):
                st.switch_page("pages/07_notificacoes.py")


def card_atividade(atv):
    """Renderiza o cartão visual de uma atividade (sem o botão de ação)."""
    tipo = dados.TIPOS[atv["tipo"]]
    _html(
        f'<div class="cs-card" style="border-left:8px solid {tipo["cor"]};">'
        '<div style="display:flex;justify-content:space-between;align-items:start;gap:8px;">'
        f'<h3>{atv["titulo"]}</h3>{badge(tipo["rotulo"], tipo["cor"])}</div>'
        f'<p class="cs-meta">📅 {atv["dia"]} • ⏰ {atv["hora"]} • ⏱ {atv["duracao"]}</p>'
        "</div>"
    )


def card_estatistica(numero, rotulo, cor):
    return (
        f'<div class="cs-stat"><div class="num" style="color:{cor};">{numero}</div>'
        f'<div class="rotulo">{rotulo}</div></div>'
    )


def bolha(texto, eu):
    classe = "cs-bolha-eu" if eu else "cs-bolha-contato"
    _html(f'<div style="display:flex;"><div class="cs-bolha {classe}">{texto}</div></div>')


def aviso(texto_html, fundo, cor):
    _html(f'<div class="cs-aviso" style="background:{fundo};color:{cor};">{texto_html}</div>')


def item_notificacao(n):
    borda = "8px solid #1A3A6B" if not n["lida"] else "8px solid transparent"
    fundo = "#fff" if not n["lida"] else "#EFEFEC"
    ponto = (
        '<span style="width:10px;height:10px;border-radius:50%;background:#1A3A6B;'
        'display:inline-block;margin-left:8px;"></span>'
        if not n["lida"]
        else ""
    )
    _html(
        f'<div class="cs-card" style="border-left:{borda};background:{fundo};'
        'display:flex;gap:12px;align-items:start;">'
        f'<span style="font-size:24px;">{n["emoji"]}</span><div>'
        f'<div style="margin-bottom:4px;">{badge(n["tipo"], "#E8EDF5", "#1A3A6B")}{ponto}</div>'
        f'<p style="font-weight:800;font-size:18px;margin:0;color:#1A1A2E;">{n["titulo"]}</p>'
        f'<p style="font-size:16px;margin:2px 0 0;color:#6B7280;">{n["descricao"]}</p>'
        f'<p style="font-size:13px;font-weight:600;margin:6px 0 0;color:#6B7280;">{n["tempo"]}</p>'
        "</div></div>"
    )
