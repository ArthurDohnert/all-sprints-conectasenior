import datetime
import random
import time

import streamlit as st

from conectasenior import componentes as ui, dados
from conectasenior.dados_jogos import (
    ALFABETOS,
    CACA_TEMAS,
    FORCA_PALAVRAS,
    MEMORIA_EMOJIS,
    QUIZ_PERGUNTAS,
    SUDOKU_TABULEIROS,
)

BINGO_DATA_HORA = datetime.datetime(2026, 7, 5, 18, 0)
BINGO_DURACAO = 90


def _voltar_jogos():
    for chave in list(st.session_state.keys()):
        if chave.startswith(("jogo_", "alfa_", "mem_", "sudo_", "quiz_", "forca_", "caca_")):
            del st.session_state[chave]
    st.rerun()


def _pagina_principal():
    ui.barra_topo("Jogos e Passatempos")

    agora = datetime.datetime.now()
    fim_bingo = BINGO_DATA_HORA + datetime.timedelta(minutes=BINGO_DURACAO)
    if agora < BINGO_DATA_HORA:
        status = "Agendado para 05/07 às 18h"
        gradiente = "linear-gradient(135deg,#1A3A6B,#22508F)"
    elif agora <= fim_bingo:
        status = "Acontecendo agora!"
        gradiente = "linear-gradient(135deg,#E87722,#F39C4A)"
    else:
        status = "Encerrado"
        gradiente = "linear-gradient(135deg,#6B7280,#9CA3AF)"

    st.markdown(
        f'<div style="background:{gradiente};border-radius:14px;'
        'padding:18px;margin-bottom:14px;">'
        '<div style="color:#fff;font-weight:800;font-size:20px;">🎱 Bingo ao Vivo</div>'
        f'<div style="color:rgba(255,255,255,.92);font-weight:600;">{status}</div></div>',
        unsafe_allow_html=True,
    )

    if agora <= fim_bingo:
        if st.button("Entrar no Bingo", type="primary", width="stretch"):
            st.session_state["jogo_atual"] = "bingo"
            st.rerun()

    st.write("")
    colunas = st.columns(4)
    for coluna, jogo in zip(colunas, dados.JOGOS):
        with coluna:
            st.markdown(
                f'<div class="cs-card" style="text-align:center;">'
                f'<div style="font-size:46px;">{jogo["emoji"]}</div>'
                f'<div style="font-weight:800;font-size:17px;color:#1A1A2E;">{jogo["nome"]}</div>'
                "</div>",
                unsafe_allow_html=True,
            )
            if st.button("Jogar", key=f"jogar_{jogo['key']}", type="primary", width="stretch"):
                st.session_state["jogo_atual"] = jogo["key"]
                st.rerun()


def _tela_bingo():
    ui.barra_topo("Bingo ao Vivo")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_bingo", width="stretch"):
            _voltar_jogos()

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        agora = datetime.datetime.now()
        fim_bingo = BINGO_DATA_HORA + datetime.timedelta(minutes=BINGO_DURACAO)

        st.markdown(ui.badge("Jogo ao Vivo", "#8E44AD"), unsafe_allow_html=True)
        st.markdown(
            '<div class="cs-card" style="display:flex;justify-content:space-around;text-align:center;">'
            '<div><div style="font-size:24px;">📅</div><div style="font-weight:700;">05/07</div></div>'
            '<div><div style="font-size:24px;">⏰</div><div style="font-weight:700;">18h00</div></div>'
            '<div><div style="font-size:24px;">⏱</div><div style="font-weight:700;">1h30</div></div>'
            "</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<p style="font-size:18px;line-height:1.6;color:#1A1A2E;">'
            "Nosso famoso bingo ao vivo com prêmios e muita diversão. "
            "Chame os amigos e participe!</p>",
            unsafe_allow_html=True,
        )

        if agora < BINGO_DATA_HORA:
            delta = BINGO_DATA_HORA - agora
            total_min = int(delta.total_seconds() // 60)
            h, m = divmod(total_min, 60)
            if h > 24:
                dias = h // 24
                tempo_str = f"{dias} dia{'s' if dias > 1 else ''}"
            elif h > 0 and m > 0:
                tempo_str = f"{h}h {m}min"
            elif h > 0:
                tempo_str = f"{h}h"
            else:
                tempo_str = f"{m}min"
            ui.aviso(
                f'<strong style="font-size:18px;">⏳ Começa em {tempo_str}</strong><br>'
                '<span style="opacity:.9;">Prepare-se para participar!</span>',
                "#FEF0E6", "#E87722",
            )
        elif agora <= fim_bingo:
            ui.aviso('<strong style="font-size:18px;">▶ Acontecendo agora!</strong>', "#E8F8EF", "#27AE60")
        else:
            ui.aviso('<strong style="font-size:18px;">Bingo encerrado.</strong>', "#F0F0F0", "#6B7280")


def _jogo_alfabetos():
    ui.barra_topo("SêniorLingo")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_alfa", width="stretch"):
            _voltar_jogos()

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        if "alfa_alfabeto" not in st.session_state:
            st.markdown(
                '<p style="font-size:20px;font-weight:700;color:#1A1A2E;text-align:center;">'
                "Escolha um alfabeto para aprender:</p>",
                unsafe_allow_html=True,
            )
            for nome_alfa in ALFABETOS:
                if st.button(nome_alfa, key=f"alfa_escolher_{nome_alfa}", type="primary", width="stretch"):
                    alfabeto = ALFABETOS[nome_alfa]
                    itens = list(alfabeto.items())
                    random.shuffle(itens)
                    selecionados = itens[:10]
                    niveis = []
                    todas_romanizacoes = list(alfabeto.values())
                    for caractere, correto in selecionados:
                        distratores = [r for r in todas_romanizacoes if r != correto]
                        random.shuffle(distratores)
                        opcoes = [correto] + distratores[:3]
                        random.shuffle(opcoes)
                        niveis.append({"caractere": caractere, "correto": correto, "opcoes": opcoes})
                    st.session_state["alfa_alfabeto"] = nome_alfa
                    st.session_state["alfa_niveis"] = niveis
                    st.session_state["alfa_atual"] = 0
                    st.session_state["alfa_acertos"] = 0
                    st.session_state["alfa_respondido"] = False
                    st.rerun()
            return

        niveis = st.session_state["alfa_niveis"]
        nivel_atual = st.session_state["alfa_atual"]
        acertos = st.session_state["alfa_acertos"]
        nome_alfa = st.session_state["alfa_alfabeto"]

        if nivel_atual >= 10:
            st.markdown(
                '<div class="cs-card" style="text-align:center;padding:30px;">'
                '<div style="font-size:60px;">🎉</div>'
                f'<div style="font-size:24px;font-weight:900;color:#1A1A2E;margin:12px 0;">'
                f"Você completou o {nome_alfa}!</div>"
                f'<div style="font-size:20px;color:#1A3A6B;font-weight:700;">'
                f"Acertos: {acertos}/10</div></div>",
                unsafe_allow_html=True,
            )
            col_rec, col_tro = st.columns(2)
            with col_rec:
                if st.button("Jogar Novamente", type="primary", key="verde_recomecar_alfa", width="stretch"):
                    st.session_state.pop("alfa_alfabeto")
                    st.rerun()
            with col_tro:
                if st.button("Trocar Alfabeto", width="stretch"):
                    for k in list(st.session_state.keys()):
                        if k.startswith("alfa_"):
                            del st.session_state[k]
                    st.rerun()
            return

        nivel = niveis[nivel_atual]
        st.markdown(
            f'<div style="text-align:center;margin-bottom:8px;">'
            f'<span style="font-size:15px;font-weight:700;color:#6B7280;">'
            f"SêniorLingo — Nível {nivel_atual + 1}/10</span></div>",
            unsafe_allow_html=True,
        )
        st.progress(nivel_atual / 10)
        st.markdown(
            f'<div style="text-align:center;background:#fff;border-radius:18px;'
            f'padding:30px;margin:16px 0;box-shadow:0 2px 8px rgba(0,0,0,.08);">'
            f'<div style="font-size:80px;line-height:1.2;">{nivel["caractere"]}</div>'
            f'<div style="font-size:16px;color:#6B7280;margin-top:8px;">Qual a romanização?</div></div>',
            unsafe_allow_html=True,
        )

        respondido = st.session_state.get("alfa_respondido", False)
        if not respondido:
            cols_opt = [st.columns(2), st.columns(2)]
            for idx, opcao in enumerate(nivel["opcoes"]):
                with cols_opt[idx // 2][idx % 2]:
                    if st.button(opcao, key=f"alfa_opt_{nivel_atual}_{idx}", type="primary", width="stretch"):
                        correto = opcao == nivel["correto"]
                        if correto:
                            st.session_state["alfa_acertos"] = acertos + 1
                        st.session_state["alfa_respondido"] = True
                        st.session_state["alfa_ultimo_correto"] = correto
                        st.session_state["alfa_ultimo_resposta"] = opcao
                        st.rerun()
        else:
            foi_correto = st.session_state.get("alfa_ultimo_correto", False)
            resposta = st.session_state.get("alfa_ultimo_resposta", "")
            if foi_correto:
                ui.aviso(
                    f'<strong style="font-size:20px;">✅ Correto!</strong><br>'
                    f'<span>{nivel["caractere"]} = {nivel["correto"]}</span>',
                    "#E8F8EF", "#27AE60",
                )
            else:
                ui.aviso(
                    f'<strong style="font-size:20px;">❌ Incorreto</strong><br>'
                    f'<span>Você respondeu "{resposta}". '
                    f'A resposta certa é: <strong>{nivel["correto"]}</strong></span>',
                    "#FDE8E8", "#C0392B",
                )
            if st.button("Próximo", type="primary", key="verde_proximo_alfa", width="stretch"):
                st.session_state["alfa_atual"] = nivel_atual + 1
                st.session_state["alfa_respondido"] = False
                st.rerun()


def _carta_div(emoji, cor_fundo):
    return (
        f'<div style="text-align:center;font-size:38px;padding:18px 0;'
        f'background:{cor_fundo};border-radius:12px;margin-bottom:8px;'
        f'min-height:70px;display:flex;align-items:center;justify-content:center;">'
        f'{emoji}</div>'
    )


def _jogo_memoria():
    ui.barra_topo("Jogo da Memória")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_mem", width="stretch"):
            _voltar_jogos()

    if "mem_tabuleiro" not in st.session_state:
        cartas = MEMORIA_EMOJIS * 2
        random.shuffle(cartas)
        st.session_state["mem_tabuleiro"] = cartas
        st.session_state["mem_picks"] = []
        st.session_state["mem_found"] = set()
        st.session_state["mem_jogadas"] = 0
        st.session_state["mem_auto_flip"] = False

    tabuleiro = st.session_state["mem_tabuleiro"]
    picks = list(st.session_state["mem_picks"])
    found = st.session_state["mem_found"]
    jogadas = st.session_state["mem_jogadas"]
    auto_flip = st.session_state.get("mem_auto_flip", False)

    if len(found) == 16:
        _, centro, _ = st.columns([1, 2, 1])
        with centro:
            st.markdown(
                '<div class="cs-card" style="text-align:center;padding:30px;">'
                '<div style="font-size:60px;">🏆</div>'
                '<div style="font-size:24px;font-weight:900;color:#1A1A2E;margin:12px 0;">'
                "Parabéns! Você encontrou todos os pares!</div>"
                f'<div style="font-size:20px;color:#1A3A6B;font-weight:700;">'
                f"Total de jogadas: {jogadas}</div></div>",
                unsafe_allow_html=True,
            )
            if st.button("Jogar Novamente", type="primary", key="verde_recomecar_mem", width="stretch"):
                for k in list(st.session_state.keys()):
                    if k.startswith("mem_"):
                        del st.session_state[k]
                st.rerun()
        return

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        st.markdown(
            f'<p style="text-align:center;font-size:18px;font-weight:700;color:#1A3A6B;">'
            f"Jogadas: {jogadas} | Pares encontrados: {len(found) // 2}/8</p>",
            unsafe_allow_html=True,
        )

    _, grid, _ = st.columns([1, 3, 1])
    with grid:
        for linha in range(4):
            colunas = st.columns(4)
            for col_idx in range(4):
                idx = linha * 4 + col_idx
                with colunas[col_idx]:
                    if idx in found:
                        st.markdown(_carta_div(tabuleiro[idx], "#E8F8EF"), unsafe_allow_html=True)
                    elif idx in picks:
                        st.markdown(_carta_div(tabuleiro[idx], "#E8EDF5"), unsafe_allow_html=True)
                    elif auto_flip:
                        st.markdown(_carta_div("❓", "#F0F0F0"), unsafe_allow_html=True)
                    else:
                        if st.button("❓", key=f"carta_{idx}", use_container_width=True):
                            if len(picks) == 0:
                                st.session_state["mem_picks"] = [idx]
                                st.rerun()
                            elif len(picks) == 1 and idx != picks[0]:
                                novo_picks = [picks[0], idx]
                                st.session_state["mem_jogadas"] = jogadas + 1
                                if tabuleiro[novo_picks[0]] == tabuleiro[novo_picks[1]]:
                                    found.add(novo_picks[0])
                                    found.add(novo_picks[1])
                                    st.session_state["mem_found"] = found
                                    st.session_state["mem_picks"] = []
                                else:
                                    st.session_state["mem_picks"] = novo_picks
                                    st.session_state["mem_auto_flip"] = True
                                st.rerun()

    if auto_flip:
        time.sleep(1)
        st.session_state["mem_picks"] = []
        st.session_state["mem_auto_flip"] = False
        st.rerun()


def _jogo_sudoku():
    ui.barra_topo("Sudoku")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_sudo", width="stretch"):
            _voltar_jogos()

    if "sudo_tabuleiro" not in st.session_state:
        idx = random.randint(0, len(SUDOKU_TABULEIROS) - 1)
        dados_tab = SUDOKU_TABULEIROS[idx]
        st.session_state["sudo_original"] = [linha[:] for linha in dados_tab["tabuleiro"]]
        st.session_state["sudo_tabuleiro"] = [linha[:] for linha in dados_tab["tabuleiro"]]
        st.session_state["sudo_solucao"] = dados_tab["solucao"]
        st.session_state["sudo_completo"] = False
        st.session_state["sudo_selecionado"] = None

    original = st.session_state["sudo_original"]
    tabuleiro = st.session_state["sudo_tabuleiro"]
    solucao = st.session_state["sudo_solucao"]
    selecionado = st.session_state.get("sudo_selecionado")

    if st.session_state.get("sudo_completo"):
        _, centro, _ = st.columns([1, 2, 1])
        with centro:
            st.markdown(
                '<div class="cs-card" style="text-align:center;padding:30px;">'
                '<div style="font-size:60px;">🎉</div>'
                '<div style="font-size:24px;font-weight:900;color:#1A1A2E;margin:12px 0;">'
                "Parabéns! Sudoku resolvido!</div></div>",
                unsafe_allow_html=True,
            )
            if st.button("Novo Jogo", type="primary", key="verde_novo_sudo", width="stretch"):
                for k in list(st.session_state.keys()):
                    if k.startswith("sudo_"):
                        del st.session_state[k]
                st.rerun()
        return

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        sel_label = str(selecionado) if selecionado and selecionado > 0 else ("LIMPA" if selecionado == 0 else "nenhum")
        st.markdown(
            f'<p style="text-align:center;font-size:16px;font-weight:700;color:#6B7280;">'
            f"Selecionado: <strong style='color:#1A3A6B;font-size:20px;'>{sel_label}</strong></p>",
            unsafe_allow_html=True,
        )

        nums_row1 = [1, 2, 3, 4, 5]
        nums_row2 = [6, 7, 8, 9, 0]
        labels_row2 = ["6", "7", "8", "9", "LIMPA"]

        r1 = st.columns(5)
        for i, col in enumerate(r1):
            with col:
                n = nums_row1[i]
                tipo = "primary" if selecionado == n else "secondary"
                if st.button(str(n), key=f"sudo_sel_{n}", type=tipo, use_container_width=True):
                    st.session_state["sudo_selecionado"] = n
                    st.rerun()

        r2 = st.columns(5)
        for i, col in enumerate(r2):
            with col:
                n = nums_row2[i]
                label = labels_row2[i]
                tipo = "primary" if selecionado == n else "secondary"
                if st.button(label, key=f"sudo_sel_{label}", type=tipo, use_container_width=True):
                    st.session_state["sudo_selecionado"] = n
                    st.rerun()

        st.write("")

        for i in range(9):
            if i > 0 and i % 3 == 0:
                st.markdown(
                    '<div style="height:6px;"></div>',
                    unsafe_allow_html=True,
                )
            bloco_esq, sep1, bloco_meio, sep2, bloco_dir = st.columns(
                [3, 0.2, 3, 0.2, 3]
            )
            blocos = [bloco_esq, bloco_meio, bloco_dir]
            for bloco_idx, bloco_col in enumerate(blocos):
                with bloco_col:
                    celulas = st.columns(3)
                    for c in range(3):
                        j = bloco_idx * 3 + c
                        val = tabuleiro[i][j]
                        is_orig = original[i][j] != 0
                        display = str(val) if val != 0 else " "
                        with celulas[c]:
                            key_prefix = "sudo_fix_" if is_orig else "sudo_edit_"
                            if st.button(display, key=f"{key_prefix}{i}_{j}", use_container_width=True):
                                if not is_orig and selecionado is not None:
                                    tabuleiro[i][j] = selecionado
                                    st.session_state["sudo_tabuleiro"] = tabuleiro
                                    st.rerun()

        st.write("")
        if st.button("Verificar Solução", type="primary", width="stretch"):
            if tabuleiro == solucao:
                st.session_state["sudo_completo"] = True
                st.balloons()
                st.rerun()
            else:
                vazias = sum(1 for r in range(9) for c in range(9) if tabuleiro[r][c] == 0)
                erros = sum(
                    1 for r in range(9) for c in range(9)
                    if tabuleiro[r][c] != 0 and tabuleiro[r][c] != solucao[r][c]
                )
                if vazias > 0:
                    st.warning(f"Ainda há {vazias} células vazias.")
                elif erros > 0:
                    st.error(f"Existem {erros} valores incorretos. Revise sua solução.")

        if st.button("Novo Jogo", width="stretch"):
            for k in list(st.session_state.keys()):
                if k.startswith("sudo_"):
                    del st.session_state[k]
            st.rerun()


def _jogo_quiz():
    ui.barra_topo("Quiz do Dia")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_quiz", width="stretch"):
            _voltar_jogos()

    dia_semana = datetime.date.today().weekday()
    pergunta = QUIZ_PERGUNTAS[dia_semana]
    dias_nome = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        st.markdown(
            f'<p style="text-align:center;font-size:15px;font-weight:700;color:#6B7280;">'
            f"Pergunta de {dias_nome[dia_semana]}-feira</p>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="cs-card" style="text-align:center;padding:24px;">'
            f'<div style="font-size:40px;margin-bottom:12px;">❓</div>'
            f'<div style="font-size:22px;font-weight:800;color:#1A1A2E;">'
            f'{pergunta["pergunta"]}</div></div>',
            unsafe_allow_html=True,
        )

        respondido = st.session_state.get("quiz_respondido", False)
        if not respondido:
            for idx, alt in enumerate(pergunta["alternativas"]):
                if st.button(alt, key=f"quiz_alt_{idx}", type="primary", width="stretch"):
                    correto = alt == pergunta["correta"]
                    st.session_state["quiz_respondido"] = True
                    st.session_state["quiz_correto"] = correto
                    st.session_state["quiz_resposta"] = alt
                    st.rerun()
        else:
            foi_correto = st.session_state.get("quiz_correto", False)
            resposta = st.session_state.get("quiz_resposta", "")
            if foi_correto:
                ui.aviso(
                    '<strong style="font-size:20px;">✅ Resposta correta!</strong><br>'
                    f'<span>A resposta é: <strong>{pergunta["correta"]}</strong></span>',
                    "#E8F8EF", "#27AE60",
                )
            else:
                ui.aviso(
                    f'<strong style="font-size:20px;">❌ Resposta incorreta</strong><br>'
                    f'<span>Você respondeu "{resposta}". '
                    f'A resposta certa é: <strong>{pergunta["correta"]}</strong></span>',
                    "#FDE8E8", "#C0392B",
                )
            st.markdown(
                '<p style="text-align:center;font-size:16px;color:#6B7280;">'
                "Volte amanhã para uma nova pergunta!</p>",
                unsafe_allow_html=True,
            )


_FORCA_BONECOS = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  😟  |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  😟  |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  😟  |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  😟  |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  😟  |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  😵  |\n /|\\  |\n / \\  |\n      |\n=========",
]
_FORCA_MAX_ERROS = 6
_LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _jogo_forca():
    ui.barra_topo("Jogo da Forca")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_forca", width="stretch"):
            _voltar_jogos()

    if "forca_palavra" not in st.session_state:
        escolhida = random.choice(FORCA_PALAVRAS)
        st.session_state["forca_palavra"] = escolhida["palavra"]
        st.session_state["forca_dica"] = escolhida["dica"]
        st.session_state["forca_letras"] = set()
        st.session_state["forca_erros"] = 0

    palavra = st.session_state["forca_palavra"]
    dica = st.session_state["forca_dica"]
    letras = st.session_state["forca_letras"]
    erros = st.session_state["forca_erros"]

    venceu = all(c in letras for c in palavra)
    perdeu = erros >= _FORCA_MAX_ERROS

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        st.markdown(
            f'<div class="cs-card" style="text-align:center;padding:16px;">'
            f'<div style="font-size:15px;color:#6B7280;font-weight:700;">DICA</div>'
            f'<div style="font-size:20px;font-weight:800;color:#1A1A2E;">💡 {dica}</div></div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            f'<pre style="font-family:monospace;font-size:20px;line-height:1.25;'
            f'text-align:center;color:#1A3A6B;background:#fff;border-radius:12px;'
            f'padding:14px;box-shadow:0 2px 8px rgba(0,0,0,.08);">'
            f"{_FORCA_BONECOS[erros]}</pre>",
            unsafe_allow_html=True,
        )

        exibicao = " ".join(c if c in letras or perdeu else "_" for c in palavra)
        cor_palavra = "#27AE60" if venceu else ("#C0392B" if perdeu else "#1A1A2E")
        st.markdown(
            f'<div style="text-align:center;font-size:42px;font-weight:900;'
            f'letter-spacing:8px;color:{cor_palavra};margin:14px 0;">{exibicao}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<p style="text-align:center;font-size:16px;color:#6B7280;font-weight:700;">'
            f"Erros: {erros}/{_FORCA_MAX_ERROS}</p>",
            unsafe_allow_html=True,
        )

        if venceu:
            ui.aviso(
                f'<strong style="font-size:20px;">🎉 Você acertou!</strong><br>'
                f'<span>A palavra era <strong>{palavra}</strong>.</span>',
                "#E8F8EF", "#27AE60",
            )
        elif perdeu:
            ui.aviso(
                f'<strong style="font-size:20px;">😵 Não foi dessa vez!</strong><br>'
                f'<span>A palavra era <strong>{palavra}</strong>.</span>',
                "#FDE8E8", "#C0392B",
            )

        if venceu or perdeu:
            if st.button("Jogar Novamente", type="primary", key="verde_recomecar_forca", width="stretch"):
                for k in list(st.session_state.keys()):
                    if k.startswith("forca_"):
                        del st.session_state[k]
                st.rerun()
            return

        for inicio in range(0, 26, 7):
            cols = st.columns(7)
            for offset, col in enumerate(cols):
                pos = inicio + offset
                if pos >= 26:
                    continue
                letra = _LETRAS[pos]
                with col:
                    if st.button(
                        letra,
                        key=f"forca_letra_{letra}",
                        disabled=letra in letras,
                        use_container_width=True,
                    ):
                        letras.add(letra)
                        if letra not in palavra:
                            st.session_state["forca_erros"] = erros + 1
                        st.session_state["forca_letras"] = letras
                        st.rerun()


def _gerar_caca(palavras, tamanho=9):
    direcoes = [(0, 1), (1, 0)]  # horizontal e vertical (sem inversão)
    for _ in range(50):  # tenta o tabuleiro inteiro algumas vezes
        grid = [[None] * tamanho for _ in range(tamanho)]
        posicoes = {}
        ok = True
        for palavra in palavras:
            colocada = False
            for _ in range(200):
                dr, dc = random.choice(direcoes)
                comprimento = len(palavra)
                if dr == 0:
                    r = random.randint(0, tamanho - 1)
                    c = random.randint(0, tamanho - comprimento)
                else:
                    r = random.randint(0, tamanho - comprimento)
                    c = random.randint(0, tamanho - 1)
                celulas = [(r + dr * i, c + dc * i) for i in range(comprimento)]
                if all(grid[rr][cc] is None for rr, cc in celulas):
                    for (rr, cc), ch in zip(celulas, palavra):
                        grid[rr][cc] = ch
                    posicoes[palavra] = frozenset(celulas)
                    colocada = True
                    break
            if not colocada:
                ok = False
                break
        if ok:
            for r in range(tamanho):
                for c in range(tamanho):
                    if grid[r][c] is None:
                        grid[r][c] = random.choice(_LETRAS)
            return grid, posicoes
    return grid, posicoes  # fallback (raro): retorna o melhor que conseguiu


def _jogo_caca():
    ui.barra_topo("Caça-Palavras")

    col_voltar, _ = st.columns([1, 3])
    with col_voltar:
        if st.button("← Voltar para Jogos", key="voltar_caca", width="stretch"):
            _voltar_jogos()

    _, centro, _ = st.columns([1, 2, 1])
    with centro:
        if "caca_grid" not in st.session_state:
            st.markdown(
                '<p style="font-size:20px;font-weight:700;color:#1A1A2E;text-align:center;">'
                "Escolha um tema:</p>",
                unsafe_allow_html=True,
            )
            for tema in CACA_TEMAS:
                if st.button(tema, key=f"caca_tema_{tema}", type="primary", width="stretch"):
                    palavras = CACA_TEMAS[tema]
                    grid, posicoes = _gerar_caca(palavras)
                    st.session_state["caca_tema"] = tema
                    st.session_state["caca_grid"] = grid
                    st.session_state["caca_palavras"] = list(posicoes.keys())
                    st.session_state["caca_posicoes"] = posicoes
                    st.session_state["caca_encontradas"] = set()
                    st.session_state["caca_sel"] = None
                    st.rerun()
            return

        grid = st.session_state["caca_grid"]
        palavras = st.session_state["caca_palavras"]
        posicoes = st.session_state["caca_posicoes"]
        encontradas = st.session_state["caca_encontradas"]
        sel = st.session_state.get("caca_sel")
        tamanho = len(grid)
        celulas_achadas = set().union(*[posicoes[p] for p in encontradas]) if encontradas else set()

        completo = len(encontradas) == len(palavras)

        st.markdown(
            f'<p style="text-align:center;font-size:17px;font-weight:700;color:#1A3A6B;">'
            f"Encontradas: {len(encontradas)}/{len(palavras)}</p>",
            unsafe_allow_html=True,
        )

        # Lista de palavras a procurar
        chips = []
        for p in palavras:
            if p in encontradas:
                chips.append(
                    f'<span style="display:inline-block;margin:4px;padding:6px 12px;'
                    f'border-radius:20px;background:#E8F8EF;color:#27AE60;font-weight:800;'
                    f'text-decoration:line-through;">{p}</span>'
                )
            else:
                chips.append(
                    f'<span style="display:inline-block;margin:4px;padding:6px 12px;'
                    f'border-radius:20px;background:#E8EDF5;color:#1A3A6B;font-weight:800;">{p}</span>'
                )
        st.markdown(
            f'<div style="text-align:center;margin-bottom:10px;">{"".join(chips)}</div>',
            unsafe_allow_html=True,
        )

        if completo:
            st.markdown(
                '<div class="cs-card" style="text-align:center;padding:30px;">'
                '<div style="font-size:60px;">🏆</div>'
                '<div style="font-size:24px;font-weight:900;color:#1A1A2E;margin:12px 0;">'
                "Parabéns! Você achou todas as palavras!</div></div>",
                unsafe_allow_html=True,
            )
            if st.button("Jogar Novamente", type="primary", key="verde_recomecar_caca", width="stretch"):
                for k in list(st.session_state.keys()):
                    if k.startswith("caca_"):
                        del st.session_state[k]
                st.rerun()
            return

        st.markdown(
            '<p style="text-align:center;font-size:15px;color:#6B7280;">'
            "Toque na <strong>primeira</strong> e depois na <strong>última</strong> letra de uma palavra.</p>",
            unsafe_allow_html=True,
        )

        for r in range(tamanho):
            cols = st.columns(tamanho)
            for c in range(tamanho):
                with cols[c]:
                    letra = grid[r][c]
                    if (r, c) in celulas_achadas:
                        st.markdown(
                            f'<div style="text-align:center;font-weight:800;font-size:18px;'
                            f'background:#E8F8EF;color:#27AE60;border-radius:8px;'
                            f'padding:8px 0;">{letra}</div>',
                            unsafe_allow_html=True,
                        )
                    else:
                        tipo = "primary" if sel == (r, c) else "secondary"
                        if st.button(letra, key=f"caca_{r}_{c}", type=tipo, use_container_width=True):
                            if sel is None:
                                st.session_state["caca_sel"] = (r, c)
                                st.rerun()
                            elif sel == (r, c):
                                st.session_state["caca_sel"] = None
                                st.rerun()
                            else:
                                linha = _linha_caca(sel, (r, c))
                                achou = None
                                if linha:
                                    for p in palavras:
                                        if p not in encontradas and posicoes[p] == frozenset(linha):
                                            achou = p
                                            break
                                if achou:
                                    encontradas.add(achou)
                                    st.session_state["caca_encontradas"] = encontradas
                                st.session_state["caca_sel"] = None
                                st.rerun()


def _linha_caca(a, b):
    (r1, c1), (r2, c2) = a, b
    if r1 == r2:
        passo = 1 if c2 >= c1 else -1
        return [(r1, c) for c in range(c1, c2 + passo, passo)]
    if c1 == c2:
        passo = 1 if r2 >= r1 else -1
        return [(r, c1) for r in range(r1, r2 + passo, passo)]
    return None  # diagonal não vale


ui.voltar_inicio()

jogo = st.session_state.get("jogo_atual")
if jogo == "bingo":
    _tela_bingo()
elif jogo == "alfabetos":
    _jogo_alfabetos()
elif jogo == "memoria":
    _jogo_memoria()
elif jogo == "sudoku":
    _jogo_sudoku()
elif jogo == "quiz":
    _jogo_quiz()
elif jogo == "forca":
    _jogo_forca()
elif jogo == "caca":
    _jogo_caca()
else:
    _pagina_principal()
