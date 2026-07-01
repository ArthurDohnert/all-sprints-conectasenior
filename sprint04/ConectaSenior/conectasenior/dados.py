"""Dados estáticos de exibição.

Contém apenas constantes de interface que não provêm do banco:
tipos de atividade (rótulos e cores), jogos, aulas gravadas, categorias e tutoriais.
"""

TIPOS = {
    "cognitiva": {"rotulo": "Cognitiva", "cor": "#1A3A6B"},
    "fisica": {"rotulo": "Física", "cor": "#27AE60"},
    "social": {"rotulo": "Social", "cor": "#E87722"},
    "jogo": {"rotulo": "Jogo ao Vivo", "cor": "#8E44AD"},
}

JOGOS = [
    {"emoji": "🔤", "nome": "SêniorLingo", "key": "alfabetos"},
    {"emoji": "🧩", "nome": "Jogo da Memória", "key": "memoria"},
    {"emoji": "🔢", "nome": "Sudoku", "key": "sudoku"},
    {"emoji": "❓", "nome": "Quiz do Dia", "key": "quiz"},
    {"emoji": "🎯", "nome": "Jogo da Forca", "key": "forca"},
    {"emoji": "🔎", "nome": "Caça-Palavras", "key": "caca"},
]

AULAS = [
    {"id": 1, "titulo": "Yoga para Iniciantes", "instrutor": "Profa. Ana Beatriz", "duracao": "45min", "categoria": "Yoga", "cor": "#1A3A6B"},
    {"id": 2, "titulo": "Alongamento Matinal", "instrutor": "Prof. Roberto Alves", "duracao": "30min", "categoria": "Alongamento", "cor": "#27AE60"},
    {"id": 3, "titulo": "Dança de Salão Básica", "instrutor": "Profa. Cláudia Reis", "duracao": "60min", "categoria": "Dança", "cor": "#8E44AD"},
    {"id": 4, "titulo": "Caminhada Guiada", "instrutor": "Prof. Marcos Pinho", "duracao": "20min", "categoria": "Alongamento", "cor": "#E87722"},
]

CATEGORIAS_AULA = ["Todas", "Alongamento", "Yoga", "Dança"]

TUTORIAIS = [
    {
        "emoji": "📅",
        "titulo": "Como entrar em uma atividade",
        "descricao": "Passo a passo para participar das atividades.",
        "passos": [
            'Toque em "Atividades" na tela inicial.',
            'Escolha a atividade desejada e toque em "Ver detalhes".',
            'Toque no botão verde "Entrar na Atividade".',
            "Pronto! Você já está participando. 🎉",
        ],
    },
    {
        "emoji": "💬",
        "titulo": "Como enviar uma mensagem",
        "descricao": "Converse com seus amigos e tutores.",
        "passos": [
            'Toque em "Mensagens" na barra lateral.',
            "Escolha a pessoa com quem deseja falar.",
            "Digite sua mensagem na caixa de texto.",
            "Toque no botão azul de enviar. ✉️",
        ],
    },
    {
        "emoji": "🎮",
        "titulo": "Como usar os jogos",
        "descricao": "Divirta-se com jogos e passatempos.",
        "passos": [
            'Abra a seção "Jogos".',
            'Escolha um jogo e toque em "Jogar".',
            "Siga as instruções na tela.",
            "Bom jogo! 🎲",
        ],
    },
    {
        "emoji": "🎬",
        "titulo": "Como assistir uma aula",
        "descricao": "Veja aulas gravadas quando quiser.",
        "passos": [
            'Abra a seção "Aulas".',
            'Escolha uma aula e toque em "Assistir".',
            "Use os controles para pausar ou voltar.",
            "Aproveite a aula! ▶️",
        ],
    },
    {
        "emoji": "🔑",
        "titulo": "Como recuperar minha senha",
        "descricao": "Esqueceu a senha? Sem problemas.",
        "passos": [
            'Na tela de login, toque em "Esqueci minha senha".',
            "Informe seu e-mail ou telefone.",
            "Você receberá um código para criar uma nova senha.",
            "Crie uma senha nova e fácil de lembrar. 🔐",
        ],
    },
]
