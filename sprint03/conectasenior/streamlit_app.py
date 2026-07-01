"""Ponto de entrada do protótipo ConectaSênior.

Define a navegação multipage e executa a página selecionada conforme o perfil
autenticado. Execute com: streamlit run streamlit_app.py
"""

import streamlit as st

from conectasenior import componentes as ui
from conectasenior.estilos import injetar_css

logado = st.session_state.get("logado", False)
st.set_page_config(
    page_title="ConectaSênior",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded" if logado else "collapsed",
)
injetar_css()

login = st.Page("pages/login.py", title="Login", icon="🔑")

inicio = st.Page("pages/01_inicio.py", title="Início", icon="🏠")
atividades = st.Page("pages/02_atividades.py", title="Atividades", icon="📅")
mensagens = st.Page("pages/03_mensagens.py", title="Mensagens", icon="💬")
jogos = st.Page("pages/04_jogos.py", title="Jogos", icon="🎮")
aulas = st.Page("pages/05_aulas.py", title="Aulas", icon="🎬")
ajuda = st.Page("pages/06_ajuda.py", title="Central de Ajuda", icon="❓")
notificacoes = st.Page("pages/07_notificacoes.py", title="Notificações", icon="🔔")

painel = st.Page("pages/08_tutor_painel.py", title="Painel", icon="🏠")
criar_atividade = st.Page("pages/09_tutor_criar_atividade.py", title="Criar Atividade", icon="➕")
membros = st.Page("pages/10_tutor_membros.py", title="Membros", icon="👥")
presenca = st.Page("pages/11_tutor_presenca.py", title="Presença", icon="✅")

if not logado:
    pagina = st.navigation([login], position="hidden")
else:
    if ui.perfil_atual() == "tutor":
        paginas = [painel, atividades, criar_atividade, membros, presenca, notificacoes]
    else:
        paginas = [inicio, atividades, mensagens, jogos, aulas, ajuda, notificacoes]
    pagina = st.navigation(paginas, position="hidden")
    ui.barra_lateral(ui.perfil_atual(), pagina)

pagina.run()
