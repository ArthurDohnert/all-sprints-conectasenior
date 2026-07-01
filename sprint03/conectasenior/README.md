# ConectaSênior — Protótipo (Sprint 3)

Protótipo navegável da plataforma ConectaSênior, construído em [Streamlit](https://streamlit.io/). Simula os fluxos de um usuário sênior e de um tutor, com dados fictícios em memória (sem banco de dados).

## Requisitos

- Python 3.8 ou superior
- pip

## Como rodar

1. (Opcional, mas recomendado) Crie e ative um ambiente virtual:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Execute a aplicação a partir desta pasta (`ConectaSenior/`):

   ```bash
   streamlit run streamlit_app.py
   ```

4. O Streamlit abrirá automaticamente no navegador em `http://localhost:8501`. Caso não abra, acesse o endereço manualmente.

## Acesso de demonstração

Na tela de login, use os botões de **Acesso Rápido** para entrar direto como:

- 👤 **Sênior** — acessa Início, Atividades, Mensagens, Jogos, Aulas, Central de Ajuda e Notificações.
- 🎓 **Tutor** — acessa Painel, Atividades, Criar Atividade, Membros, Presença e Notificações.

Também é possível digitar qualquer e-mail/senha: se o e-mail contiver a palavra "tutor", o login entra como perfil Tutor; caso contrário, entra como Sênior.

## Estrutura do projeto

```
ConectaSenior/
├── streamlit_app.py        # Ponto de entrada: navegação multipage e roteamento por perfil
├── conectasenior/
│   ├── componentes.py       # Componentes de UI reutilizáveis e funções de sessão (login, navegação)
│   ├── dados.py              # Dados fictícios em memória (atividades, membros, mensagens, etc.)
│   └── estilos.py            # CSS global da aplicação
├── pages/
│   ├── login.py
│   ├── 01_inicio.py ... 07_notificacoes.py   # Páginas do perfil Sênior
│   └── 08_tutor_painel.py ... 11_tutor_presenca.py  # Páginas do perfil Tutor
└── requirements.txt
```

Não há persistência: todos os dados (atividades, mensagens, notificações etc.) ficam em memória e são reiniciados a cada nova execução do servidor.
