# ConectaSênior — Protótipo Streamlit (Sprint 3)

Protótipo navegável da plataforma ConectaSênior (adultos 65+ e tutores),
reescrito em Streamlit a partir do protótipo de alta fidelidade. Usa dados
fictícios em memória, sem banco de dados.

## Requisitos

- Python 3.11 ou superior

## Instalação

```
python -m venv venv_conectasenior
venv_conectasenior\Scripts\activate      # Windows
source venv_conectasenior/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

## Execução

```
streamlit run streamlit_app.py
```

## Acesso de demonstração

Qualquer e-mail e senha realizam o login. Um e-mail contendo "tutor" abre o
perfil Tutor; caso contrário, abre o perfil Sênior. A tela inicial também
oferece botões de acesso rápido para cada perfil.

## Estrutura

- `streamlit_app.py` — tela de login (ponto de entrada)
- `pages/` — telas do Sênior e do Tutor
- `conectasenior/` — dados fictícios (`dados.py`), estilos (`estilos.py`) e
  componentes reutilizáveis (`componentes.py`)
- `.streamlit/config.toml` — tema visual (cores da marca)
