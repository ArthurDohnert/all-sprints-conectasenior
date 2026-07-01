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

.stApp { background: #F8F7F4; }

.block-container {
  max-width: 1360px;
  padding: 1.5rem 2.5rem 3rem;
  margin: 0 auto;
}

.stMarkdown p, .stMarkdown li { font-size: 18px; line-height: 1.6; color: var(--cs-ink); }

.stButton > button, .stFormSubmitButton > button {
  min-height: 56px;
  width: 100%;
  font-size: 22px;
  font-weight: 800;
  border-radius: 12px;
  transition: transform .05s ease;
}
.stButton > button:active, .stFormSubmitButton > button:active { transform: scale(.985); }

.stButton > button[kind="primary"], .stFormSubmitButton > button {
  background: var(--cs-primary);
  color: #fff;
  border: none;
}

.stButton > button[kind="secondary"] {
  background: #fff;
  color: var(--cs-primary);
  border: 2px solid var(--cs-primary);
}

[class*="st-key-verde_"] button {
  background: var(--cs-success) !important;
  color: #fff !important;
  border: none !important;
}
[class*="st-key-laranja_"] button {
  background: var(--cs-accent) !important;
  color: #fff !important;
  border: none !important;
}

[class*="st-key-vermelho_"] button {
  background: var(--cs-error) !important;
  color: #fff !important;
  border: none !important;
}

[class*="st-key-linha_"] button {
  justify-content: flex-start;
  text-align: left;
  font-weight: 700;
}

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

[data-testid="stExpander"] summary { color: var(--cs-ink) !important; }
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary div {
  color: var(--cs-ink) !important;
  font-size: 18px !important;
  font-weight: 700;
}

a:focus-visible, button:focus-visible, input:focus-visible,
textarea:focus-visible, select:focus-visible, [tabindex]:focus-visible {
  outline: 3px solid var(--cs-primary);
  outline-offset: 2px;
  border-radius: 6px;
}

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

[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebarCollapseButton"] { color: #fff; }
[data-testid="stExpandSidebarButton"] { color: var(--cs-primary); }

[data-testid="stSegmentedControl"] button { min-height: 48px; font-size: 16px; font-weight: 700; }

/* Seletor de dia: setas bem grandes */
[class*="st-key-dia_anterior"] button, [class*="st-key-dia_proximo"] button {
  font-size: 60px;
  font-weight: 900;
  line-height: 1;
  min-height: 84px;
  color: #1A3A6B;
}

/* Cartas do jogo da memoria */
[class*="st-key-carta_"] button {
  font-size: 38px;
  min-height: 90px;
  padding: 0;
}

/* Sudoku: celulas fixas (originais) */
[class*="st-key-sudo_fix_"] button {
  min-height: 42px !important;
  font-size: 20px !important;
  font-weight: 900 !important;
  padding: 0 !important;
  border-radius: 4px !important;
  background: #E8EDF5 !important;
  color: #1A1A2E !important;
  border: 1px solid #D0D5DD !important;
}

/* Sudoku: celulas editaveis */
[class*="st-key-sudo_edit_"] button {
  min-height: 42px !important;
  font-size: 20px !important;
  font-weight: 600 !important;
  padding: 0 !important;
  border-radius: 4px !important;
  background: #fff !important;
  color: #1A3A6B !important;
  border: 1px solid #D0D5DD !important;
}

/* Sudoku: barra seletora de numeros */
[class*="st-key-sudo_sel_"] button {
  min-height: 50px !important;
  font-size: 22px !important;
  font-weight: 900 !important;
}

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
    st.markdown(_CSS, unsafe_allow_html=True)
