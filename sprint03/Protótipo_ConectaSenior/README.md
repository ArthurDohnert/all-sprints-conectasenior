# ConectaSênior — Protótipo de Alta Fidelidade

Protótipo clicável da plataforma **ConectaSênior**, voltada a adultos 65+ (e seus tutores),
desenvolvido para a apresentação do **Sprint 3**.

> _"Conectando pessoas, fortalecendo comunidades."_

## Como executar

**Não precisa instalar nada.** Basta abrir o arquivo [`index.html`](index.html) em um navegador
(duplo clique, ou arraste para o Chrome/Edge/Firefox).

O protótipo é um único arquivo HTML autossuficiente:
- **React** + **ReactDOM** (via CDN)
- **Babel Standalone** (compila o JSX direto no navegador)
- **Tailwind CSS** (via Play CDN)

> ⚠️ É necessária **conexão com a internet** na primeira abertura, pois React, Babel e Tailwind
> são carregados por CDN. Para uso 100% offline, baixe esses scripts e referencie-os localmente.

## Como navegar na demonstração

- **Login:** qualquer e-mail/senha entra. Um e-mail contendo **"tutor"** abre o fluxo do **Tutor**;
  qualquer outro abre o fluxo do **Sênior**. Há também botões de acesso rápido (Sênior / Tutor).
- **🧭 Demo:** botão flutuante no canto superior esquerdo abre um menu para pular direto
  para qualquer tela — útil durante a apresentação.
- **Barra inferior:** navegação principal (Início, Atividades/Agenda, Mensagens/Membros, Sair).

## Telas implementadas

**Sênior:** Início, Atividades (calendário), Detalhe da Atividade, Mensagens (+ conversa),
Jogos, Aulas (+ player), Central de Ajuda, Notificações.

**Tutor:** Painel, Criar Atividade, Membros (+ cadastro), Gerenciar Participantes/Presença.

## Acessibilidade

Construído seguindo as diretrizes para o público 65+: corpo de texto a partir de 18px,
botões com no mínimo 56px de altura, ícones sempre acompanhados de rótulo em texto,
foco visível em todos os elementos interativos, mensagens de erro em vermelho com ícone,
e contraste de cores compatível com WCAG 2.1 AA.

## Stack

React + Tailwind CSS, sem dependências externas, sem TypeScript e sem etapa de build.
Português do Brasil.
