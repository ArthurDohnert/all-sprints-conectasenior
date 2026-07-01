HIRAGANA = {
    "あ": "a", "い": "i", "う": "u", "え": "e", "お": "o",
    "か": "ka", "き": "ki", "く": "ku", "け": "ke", "こ": "ko",
    "さ": "sa", "し": "shi", "す": "su", "せ": "se", "そ": "so",
    "た": "ta", "ち": "chi", "つ": "tsu", "て": "te", "と": "to",
    "な": "na", "に": "ni", "ぬ": "nu", "ね": "ne", "の": "no",
    "は": "ha", "ひ": "hi", "ふ": "fu", "へ": "he", "ほ": "ho",
    "ま": "ma", "み": "mi", "む": "mu", "め": "me", "も": "mo",
    "や": "ya", "ゆ": "yu", "よ": "yo",
    "ら": "ra", "り": "ri", "る": "ru", "れ": "re", "ろ": "ro",
    "わ": "wa", "を": "wo", "ん": "n",
}

KATAKANA = {
    "ア": "a", "イ": "i", "ウ": "u", "エ": "e", "オ": "o",
    "カ": "ka", "キ": "ki", "ク": "ku", "ケ": "ke", "コ": "ko",
    "サ": "sa", "シ": "shi", "ス": "su", "セ": "se", "ソ": "so",
    "タ": "ta", "チ": "chi", "ツ": "tsu", "テ": "te", "ト": "to",
    "ナ": "na", "ニ": "ni", "ヌ": "nu", "ネ": "ne", "ノ": "no",
    "ハ": "ha", "ヒ": "hi", "フ": "fu", "ヘ": "he", "ホ": "ho",
    "マ": "ma", "ミ": "mi", "ム": "mu", "メ": "me", "モ": "mo",
    "ヤ": "ya", "ユ": "yu", "ヨ": "yo",
    "ラ": "ra", "リ": "ri", "ル": "ru", "レ": "re", "ロ": "ro",
    "ワ": "wa", "ヲ": "wo", "ン": "n",
}

CIRILICO = {
    "А": "a", "Б": "b", "В": "v", "Г": "g", "Д": "d",
    "Е": "ye", "Ж": "zh", "З": "z", "И": "i", "К": "k",
    "Л": "l", "М": "m", "Н": "n", "О": "o", "П": "p",
    "Р": "r", "С": "s", "Т": "t", "У": "u", "Ф": "f",
    "Х": "kh", "Ц": "ts", "Ч": "ch", "Ш": "sh",
    "Э": "e", "Ю": "yu", "Я": "ya",
}

ALFABETOS = {
    "Hiragana": HIRAGANA,
    "Katakana": KATAKANA,
    "Cirílico": CIRILICO,
}

QUIZ_PERGUNTAS = [
    {
        "pergunta": "Qual é o maior estado do Brasil em área?",
        "alternativas": ["Minas Gerais", "Amazonas", "Mato Grosso", "Pará"],
        "correta": "Amazonas",
    },
    {
        "pergunta": "Quem proclamou a independência do Brasil?",
        "alternativas": ["Tiradentes", "Dom Pedro I", "Getúlio Vargas", "Princesa Isabel"],
        "correta": "Dom Pedro I",
    },
    {
        "pergunta": "Qual planeta é conhecido como 'Planeta Vermelho'?",
        "alternativas": ["Júpiter", "Saturno", "Vênus", "Marte"],
        "correta": "Marte",
    },
    {
        "pergunta": "Quem pintou a 'Mona Lisa'?",
        "alternativas": ["Michelangelo", "Leonardo da Vinci", "Rafael", "Van Gogh"],
        "correta": "Leonardo da Vinci",
    },
    {
        "pergunta": "Qual é o maior oceano da Terra?",
        "alternativas": ["Atlântico", "Índico", "Pacífico", "Ártico"],
        "correta": "Pacífico",
    },
    {
        "pergunta": "Qual vitamina é produzida pela exposição ao sol?",
        "alternativas": ["Vitamina A", "Vitamina C", "Vitamina D", "Vitamina B12"],
        "correta": "Vitamina D",
    },
    {
        "pergunta": "Quantos ossos tem o corpo humano adulto?",
        "alternativas": ["106", "206", "306", "156"],
        "correta": "206",
    },
]

SUDOKU_TABULEIROS = [
    {
        "tabuleiro": [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9],
        ],
        "solucao": [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9],
        ],
    },
    {
        "tabuleiro": [
            [0, 0, 0, 2, 6, 0, 7, 0, 1],
            [6, 8, 0, 0, 7, 0, 0, 9, 0],
            [1, 9, 0, 0, 0, 4, 5, 0, 0],
            [8, 2, 0, 1, 0, 0, 0, 4, 0],
            [0, 0, 4, 6, 0, 2, 9, 0, 0],
            [0, 5, 0, 0, 0, 3, 0, 2, 8],
            [0, 0, 9, 3, 0, 0, 0, 7, 4],
            [0, 4, 0, 0, 5, 0, 0, 3, 6],
            [7, 0, 3, 0, 1, 8, 0, 0, 0],
        ],
        "solucao": [
            [4, 3, 5, 2, 6, 9, 7, 8, 1],
            [6, 8, 2, 5, 7, 1, 4, 9, 3],
            [1, 9, 7, 8, 3, 4, 5, 6, 2],
            [8, 2, 6, 1, 9, 5, 3, 4, 7],
            [3, 7, 4, 6, 8, 2, 9, 1, 5],
            [9, 5, 1, 7, 4, 3, 6, 2, 8],
            [5, 1, 9, 3, 2, 6, 8, 7, 4],
            [2, 4, 8, 9, 5, 7, 1, 3, 6],
            [7, 6, 3, 4, 1, 8, 2, 5, 9],
        ],
    },
    {
        "tabuleiro": [
            [0, 2, 0, 6, 0, 8, 0, 0, 0],
            [5, 8, 0, 0, 0, 9, 7, 0, 0],
            [0, 0, 0, 0, 4, 0, 0, 0, 0],
            [3, 7, 0, 0, 0, 0, 5, 0, 0],
            [6, 0, 0, 0, 0, 0, 0, 0, 4],
            [0, 0, 8, 0, 0, 0, 0, 1, 3],
            [0, 0, 0, 0, 2, 0, 0, 0, 0],
            [0, 0, 9, 8, 0, 0, 0, 3, 6],
            [0, 0, 0, 3, 0, 6, 0, 9, 0],
        ],
        "solucao": [
            [1, 2, 3, 6, 7, 8, 9, 4, 5],
            [5, 8, 4, 2, 3, 9, 7, 6, 1],
            [9, 6, 7, 1, 4, 5, 3, 2, 8],
            [3, 7, 2, 4, 6, 1, 5, 8, 9],
            [6, 9, 1, 5, 8, 3, 2, 7, 4],
            [4, 5, 8, 7, 9, 2, 6, 1, 3],
            [8, 3, 6, 9, 2, 4, 1, 5, 7],
            [2, 1, 9, 8, 5, 7, 4, 3, 6],
            [7, 4, 5, 3, 1, 6, 8, 9, 2],
        ],
    },
]

MEMORIA_EMOJIS = ["🍎", "🌻", "🐱", "🎵", "🌙", "🐠", "🎨", "🦋"]

# Palavras sem acento (apenas A-Z) para combinar com os botões do alfabeto.
FORCA_PALAVRAS = [
    {"palavra": "JARDIM", "dica": "Lugar cheio de flores e plantas"},
    {"palavra": "VIOLAO", "dica": "Instrumento musical de cordas"},
    {"palavra": "CAFE", "dica": "Bebida quente da manha"},
    {"palavra": "FAMILIA", "dica": "Pessoas que amamos e moramos junto"},
    {"palavra": "NETOS", "dica": "Os filhos dos seus filhos"},
    {"palavra": "PRAIA", "dica": "Lugar com areia e mar"},
    {"palavra": "BOLO", "dica": "Doce que nao falta no aniversario"},
    {"palavra": "MUSICA", "dica": "Som agradavel aos ouvidos"},
    {"palavra": "CACHORRO", "dica": "O melhor amigo do homem"},
    {"palavra": "FUTEBOL", "dica": "Esporte com bola e gols"},
    {"palavra": "NOVELA", "dica": "Programa de TV da noite"},
    {"palavra": "RECEITA", "dica": "O modo de preparar um prato"},
    {"palavra": "JORNAL", "dica": "Onde lemos as noticias do dia"},
    {"palavra": "DOMINGO", "dica": "Dia de descanso e de familia"},
    {"palavra": "CARNAVAL", "dica": "Festa de fevereiro no Brasil"},
]

# Temas de caca-palavras. Palavras curtas, sem acento, em maiusculas.
CACA_TEMAS = {
    "Natureza": ["SOL", "LUA", "FLOR", "RIO", "MAR", "CEU"],
    "Em Casa": ["MESA", "CAMA", "SOFA", "PORTA", "SALA", "COPO"],
    "Comida": ["PAO", "ARROZ", "FEIJAO", "BOLO", "CAFE", "SUCO"],
    "Familia": ["NETO", "FILHO", "VOVO", "MAE", "PAI", "IRMA"],
}
