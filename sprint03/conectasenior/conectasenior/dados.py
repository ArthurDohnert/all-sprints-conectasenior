"""Dados fictícios em memória, em português do Brasil.

Reproduzem o conteúdo do protótipo de alta fidelidade para a demonstração do
Sprint 3. Nenhuma persistência é usada nesta etapa.
"""

SENIOR = {"nome": "Maria Aparecida Silva", "primeiro": "Maria", "idade": 72, "iniciais": "MA"}
TUTOR = {"nome": "Carlos Eduardo Santos", "primeiro": "Carlos", "idade": 48, "iniciais": "CE"}

DATA_DEMO = "Sexta-feira, 5 de junho de 2026"

TIPOS = {
    "cognitiva": {"rotulo": "Cognitiva", "cor": "#1A3A6B"},
    "fisica": {"rotulo": "Física", "cor": "#27AE60"},
    "social": {"rotulo": "Social", "cor": "#E87722"},
    "jogo": {"rotulo": "Jogo ao Vivo", "cor": "#8E44AD"},
}

ATIVIDADES = [
    {
        "id": "yoga",
        "titulo": "Yoga com Professora Ana",
        "tipo": "fisica",
        "dia": "Hoje",
        "data": "05/06",
        "hora": "10h00",
        "duracao": "1h",
        "status": "em-breve",
        "participantes": 12,
        "descricao": (
            "Aula de yoga suave para alongar o corpo e relaxar a mente. Traga uma "
            "toalha e roupas confortáveis. Indicada para todos os níveis."
        ),
    },
    {
        "id": "bingo",
        "titulo": "Bingo ao Vivo",
        "tipo": "jogo",
        "dia": "Amanhã",
        "data": "06/06",
        "hora": "15h00",
        "duracao": "1h30",
        "status": "em-breve",
        "participantes": 28,
        "descricao": (
            "Nosso famoso bingo ao vivo com prêmios e muita diversão. Chame os "
            "amigos e participe!"
        ),
    },
    {
        "id": "palavras",
        "titulo": "Palavras Cruzadas",
        "tipo": "cognitiva",
        "dia": "Sexta",
        "data": "12/06",
        "hora": "14h00",
        "duracao": "1h",
        "status": "em-breve",
        "participantes": 9,
        "descricao": (
            "Exercite a memória e o vocabulário resolvendo palavras cruzadas em "
            "grupo, no seu ritmo."
        ),
    },
    {
        "id": "danca",
        "titulo": "Dança Sênior",
        "tipo": "social",
        "dia": "Sábado",
        "data": "13/06",
        "hora": "09h00",
        "duracao": "1h",
        "status": "em-breve",
        "participantes": 15,
        "descricao": (
            "Movimente-se ao som de músicas animadas. Dançar faz bem ao corpo e ao "
            "coração!"
        ),
    },
]

MEMBROS = [
    {"nome": "Maria Aparecida Silva", "contato": "maria.silva@email.com", "iniciais": "MA"},
    {"nome": "João Batista Souza", "contato": "(11) 98888-1010", "iniciais": "JB"},
    {"nome": "Ana Lúcia Ferreira", "contato": "ana.lucia@email.com", "iniciais": "AL"},
    {"nome": "Pedro Henrique Lima", "contato": "(11) 97777-2020", "iniciais": "PH"},
    {"nome": "Rosa Maria Oliveira", "contato": "rosa.maria@email.com", "iniciais": "RM"},
    {"nome": "Antônio Carlos Dias", "contato": "(11) 96666-3030", "iniciais": "AC"},
]

CONTATOS = [
    {"id": 1, "nome": "Ana Lúcia Ferreira", "iniciais": "AL", "previa": "Bom dia, Maria! Vai na yoga hoje? 😊", "hora": "09:12", "nao_lidas": 2},
    {"id": 2, "nome": "João Batista Souza", "iniciais": "JB", "previa": "Adorei o bingo de ontem!", "hora": "Ontem", "nao_lidas": 0},
    {"id": 3, "nome": "Rosa Maria Oliveira", "iniciais": "RM", "previa": "Te mando a receita do bolo depois 🍰", "hora": "Ontem", "nao_lidas": 1},
    {"id": 4, "nome": "Grupo da Caminhada", "iniciais": "GC", "previa": "Pedro: Amanhã às 7h no parque!", "hora": "Seg", "nao_lidas": 0},
]

CONVERSA_INICIAL = [
    {"de": "contato", "texto": "Bom dia, Maria! Tudo bem com você? 😊"},
    {"de": "contato", "texto": "Vai participar da yoga hoje às 10h?"},
    {"de": "eu", "texto": "Bom dia, Ana! Estou ótima, graças a Deus."},
    {"de": "eu", "texto": "Vou sim! Já estou me arrumando 🧘"},
    {"de": "contato", "texto": "Que maravilha! A gente se vê lá então 💙"},
]

JOGOS = [
    {"emoji": "🔤", "nome": "Palavras Cruzadas"},
    {"emoji": "🧩", "nome": "Jogo da Memória"},
    {"emoji": "🔢", "nome": "Sudoku"},
    {"emoji": "❓", "nome": "Quiz do Dia"},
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

NOTIFICACOES = [
    {"id": 1, "emoji": "🔔", "tipo": "Lembrete", "titulo": "Yoga começa em 2 horas", "descricao": "Yoga com Professora Ana às 10h. Prepare-se!", "tempo": "há 10 min", "lida": False},
    {"id": 2, "emoji": "📢", "tipo": "Comunicado", "titulo": "Novo horário do Bingo", "descricao": "O bingo de amanhã passou para as 15h.", "tempo": "há 1 hora", "lida": False},
    {"id": 3, "emoji": "✅", "tipo": "Confirmação", "titulo": "Inscrição confirmada", "descricao": "Você está inscrita na Dança Sênior de sábado.", "tempo": "há 3 horas", "lida": False},
    {"id": 4, "emoji": "🔔", "tipo": "Lembrete", "titulo": "Aula nova disponível", "descricao": '"Alongamento Matinal" já está nas Aulas Gravadas.', "tempo": "Ontem", "lida": True},
    {"id": 5, "emoji": "❌", "tipo": "Cancelamento", "titulo": "Atividade cancelada", "descricao": "A oficina de pintura de quinta foi cancelada.", "tempo": "Há 2 dias", "lida": True},
]

PARTICIPANTES = [
    {"nome": "João Batista Souza", "iniciais": "JB", "presente": True},
    {"nome": "Ana Lúcia Ferreira", "iniciais": "AL", "presente": True},
    {"nome": "Pedro Henrique Lima", "iniciais": "PH", "presente": False},
    {"nome": "Rosa Maria Oliveira", "iniciais": "RM", "presente": True},
    {"nome": "Antônio Carlos Dias", "iniciais": "AC", "presente": False},
    {"nome": "Benedita Aparecida", "iniciais": "BA", "presente": True},
]

ATIVIDADES_RECENTES = [
    {"titulo": "Yoga com Professora Ana", "quando": "Hoje • 10h", "tipo": "fisica"},
    {"titulo": "Bingo ao Vivo", "quando": "Amanhã • 15h", "tipo": "jogo"},
    {"titulo": "Palavras Cruzadas", "quando": "Sexta • 14h", "tipo": "cognitiva"},
]


def atividade_por_id(atividade_id):
    """Retorna a atividade com o identificador informado ou None."""
    return next((a for a in ATIVIDADES if a["id"] == atividade_id), None)
