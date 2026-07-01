"""Estilos globais da aplicação.

Concentra todo o CSS em um único ponto para manter a identidade visual do
protótipo (cores da marca, tipografia ampliada, alvos de toque grandes e foco
visível) consistente entre as páginas.
"""

import streamlit as st

CORES = {
    "primary": "#1A3A6B",
    "accent": "#E87722",
    "surface": "#FFFFFF",
    "fundo": "#F8F7F4",
    "ink": "#1A1A2E",
    "muted": "#6B7280",
    "error": "#C0392B",
    "success": "#27AE60",
    "moldura": "#D0D5DD",
}

_CSS = """
<style>
:root {
  --cs-primary: #1A3A6B;
  --cs-accent: #E87722;
  --cs-success: #27AE60;
  --cs-error: #C0392B;
  --cs-ink: #1A1A2E;
  --cs-muted: #6B7280;
  --cs-fundo: #F8F7F4;
}

/* Fundo da aplicação na cor da marca */
.stApp { background: #F8F7F4; }

/* Conteúdo central largo, para tela de desktop */
.block-container {
  max-width: 1360px;
  padding: 1.5rem 2.5rem 3rem;
  margin: 0 auto;
}

/* Tipografia ampliada para leitura confortável (mínimo 18px) */
.stMarkdown p, .stMarkdown li { font-size: 18px; line-height: 1.6; color: var(--cs-ink); }

/* Botões: alvos grandes e alto contraste */
.stButton > button, .stFormSubmitButton > button {
  min-height: 56px;
  width: 100%;
  font-size: 19px;
  font-weight: 800;
  border-radius: 12px;
  transition: transform .05s ease;
}
.stButton > button:active, .stFormSubmitButton > button:active { transform: scale(.985); }

/* Botão primário (azul da marca) */
.stButton > button[kind="primary"], .stFormSubmitButton > button {
  background: var(--cs-primary);
  color: #fff;
  border: none;
}

/* Botão secundário no estilo "ghost" (borda azul) */
.stButton > button[kind="secondary"] {
  background: #fff;
  color: var(--cs-primary);
  border: 2px solid var(--cs-primary);
}

/* Ações de confirmação em verde, marcadas pela chave do widget */
[class*="st-key-verde_"] button {
  background: var(--cs-success) !important;
  color: #fff !important;
  border: none !important;
}
/* Ação de destaque em laranja */
[class*="st-key-laranja_"] button {
  background: var(--cs-accent) !important;
  color: #fff !important;
  border: none !important;
}

/* Estado de ausência (presença) em vermelho */
[class*="st-key-vermelho_"] button {
  background: var(--cs-error) !important;
  color: #fff !important;
  border: none !important;
}

/* Linhas de lista clicáveis (ex.: contatos) alinhadas à esquerda */
[class*="st-key-linha_"] button {
  justify-content: flex-start;
  text-align: left;
  font-weight: 700;
}

/* Campos de texto sempre claros (impede o tema escuro do BaseWeb de vazar) */
[data-testid="stTextInputRootElement"],
.stTextArea [data-baseweb="textarea"] {
  background-color: #fff !important;
  border: 2px solid rgba(26,58,107,.25) !important;
  border-radius: 12px !important;
  box-sizing: border-box;
  min-height: 56px;
  overflow: hidden;
}
[data-testid="stTextInputRootElement"]:focus-within,
.stTextArea [data-baseweb="textarea"]:focus-within { border-color: var(--cs-primary) !important; }
.stTextInput input, .stTextArea textarea {
  background-color: #fff !important;
  color: var(--cs-ink) !important;
  border: none !important;
  font-size: 18px !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder { color: var(--cs-muted) !important; }
.stTextInput button { background-color: #fff !important; color: var(--cs-ink) !important; }

/* Expanders (Central de Ajuda): título escuro e legível sobre fundo claro */
[data-testid="stExpander"] summary { color: var(--cs-ink) !important; }
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary div {
  color: var(--cs-ink) !important;
  font-size: 18px !important;
  font-weight: 700;
}

/* Foco visível em todos os elementos interativos (WCAG 2.1 AA) */
a:focus-visible, button:focus-visible, input:focus-visible,
textarea:focus-visible, select:focus-visible, [tabindex]:focus-visible {
  outline: 3px solid var(--cs-primary);
  outline-offset: 2px;
  border-radius: 6px;
}

/* Barra lateral: navegação nativa construída com botões */
[data-testid="stSidebarNav"] { display: none; }
[data-testid="stSidebar"] { background: var(--cs-primary); }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown { color: #fff; }
[data-testid="stSidebar"] .stButton button {
  background: rgba(255,255,255,.10);
  color: #fff;
  border: 1px solid rgba(255,255,255,.28);
  justify-content: flex-start;
  text-align: left;
  font-weight: 700;
}
[data-testid="stSidebar"] .stButton button:hover { background: rgba(255,255,255,.20); }
[data-testid="stSidebar"] .stButton button[kind="primary"] {
  background: rgba(255,255,255,.24);
  border-color: transparent;
}
[data-testid="stSidebar"] *:focus-visible { outline-color: var(--cs-accent); }

/* Cabeçalho nativo transparente (sem barra cinza), com o controle de sidebar visível */
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebarCollapseButton"] { color: #fff; }
[data-testid="stExpandSidebarButton"] { color: var(--cs-primary); }

/* Segmented control (filtros e seletores) com texto legível */
[data-testid="stSegmentedControl"] button { min-height: 48px; font-size: 16px; font-weight: 700; }

/* Seletor de dia (stepper) na tela de Atividades: setas grandes e tocáveis */
[class*="st-key-dia_anterior"] button, [class*="st-key-dia_proximo"] button {
  font-size: 30px;
  font-weight: 900;
  line-height: 1;
}

/* Cabeçalho da tela inicial: marca + sino, em faixa azul da marca (altura ~76px) */
.st-key-cab_home { background: var(--cs-primary); border-radius: 16px; padding: 14px 22px; margin-bottom: 18px; }
.st-key-cab_home, .st-key-cab_home p, .st-key-cab_home span { color: #fff; }
.st-key-cab_home [data-testid="stMarkdownContainer"] { margin: 0; }
.st-key-cab_home .stButton button {
  background: rgba(255,255,255,.16);
  color: #fff;
  border: none;
  min-height: 48px;
  font-size: 20px;
  font-weight: 800;
}
.st-key-cab_home .stButton button:hover { background: rgba(255,255,255,.28); }

/* Componentes HTML reutilizáveis */
.cs-barra-topo {
  background: var(--cs-primary);
  color: #fff;
  border-radius: 14px;
  padding: 22px 24px;
  font-size: 26px;
  font-weight: 800;
  margin-bottom: 18px;
}
.cs-card {
  background: #fff;
  border-radius: 14px;
  padding: 18px;
  box-shadow: 0 1px 3px rgba(0,0,0,.08);
  margin-bottom: 16px;
}
.cs-card h3 { margin: 0; font-size: 20px; line-height: 1.3; color: var(--cs-ink); font-weight: 800; }
.cs-meta { color: var(--cs-muted); font-weight: 600; font-size: 16px; margin: 6px 0 0; }
.cs-badge {
  display: inline-flex;
  align-items: center;
  font-weight: 700;
  font-size: 14px;
  border-radius: 999px;
  padding: 4px 12px;
}
.cs-avatar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  color: #fff;
  font-weight: 800;
}
.cs-bolha {
  border-radius: 18px;
  padding: 12px 16px;
  font-size: 18px;
  line-height: 1.5;
  max-width: 80%;
  box-shadow: 0 1px 2px rgba(0,0,0,.08);
  margin-bottom: 10px;
}
.cs-bolha-eu { background: var(--cs-primary); color: #fff; margin-left: auto; }
.cs-bolha-contato { background: #fff; color: var(--cs-ink); }
.cs-aviso {
  border-radius: 14px;
  padding: 16px;
  margin-bottom: 18px;
  font-size: 17px;
  line-height: 1.4;
}
.cs-stat {
  background: #fff;
  border-radius: 14px;
  padding: 16px 8px;
  text-align: center;
  box-shadow: 0 1px 3px rgba(0,0,0,.08);
}
.cs-stat .num { font-size: 28px; font-weight: 900; line-height: 1; }
.cs-stat .rotulo { color: var(--cs-muted); font-weight: 700; font-size: 13px; margin-top: 6px; }
</style>
"""


def injetar_css():
    """Aplica o CSS global. Deve ser chamado no início de cada página."""
    st.markdown(_CSS, unsafe_allow_html=True)
