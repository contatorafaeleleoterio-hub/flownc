## Context

O ciclo atual do FlowNC (auditoria revisada, `PLAN.md`) roda sob a regra MOCKUP PRIMEIRO: nenhuma UI nasce no app sem antes estar no mockup-contrato `mockups/painel_nova_proposta.html`. Esta change e a FASE 1 desse ciclo para o redesign da tela Lote - produzir o mockup das 5 telas (Lote em alta fidelidade) e parar num GATE de aprovacao do Mestre. As decisoes de produto ja foram fechadas em `docs/PROPOSTA-REDESIGN-LOTE.md` (secao 11, refino UX 2026-06-16): vocabulario "alteracao", painel de Programas sem "+ Adicionar", barreira consciente por clique destacado, "Remover codigo" preserva a linha. O entregavel e HTML/CSS/JS estatico; nao ha mudanca de Python nesta fase.

## Goals / Non-Goals

**Goals:**
- Reconstruir as 5 telas no shell do contrato preservando 100% do design system "Precisao Laranja".
- Levar o Lote a alta fidelidade com todos os elementos do redesign clicaveis (gaveta, stepper, divisoria movel, compositor de 4 abas, receita com orfa, painel espelho ao vivo simulado, rodape com barreira).
- Esqueletar Editor, Codigos, Historico e Verificar o suficiente para travar menu, navegacao, tokens e os componentes compartilhados.
- Servir de criterio de aceitacao verificavel no GATE (a spec `mockup-redesign-lote`).

**Non-Goals:**
- Nenhum codigo Python, file watcher real, persistencia ou gravacao (e mockup).
- Nao atualizar as specs de comportamento do app (`rail-navegacao-4-telas`, `tela-lote-layout`, etc.) - isso e FASE 2 (C1-C8).
- Nao atualizar `flownc/tests/test_ui_smoke.py` (FASE 2).
- Export da tela Verificar fica adiado.

## Decisions

- **Estender o shell existente, nao recriar.** Trabalhar sobre `mockups/painel_nova_proposta.html` preserva tokens, fontes e o modal de conferencia ja aprovados. Alternativa descartada: comecar do `novo_lote_UX.html` - tem o fluxo certo mas o visual errado (tema escuro, fontes via CDN, laranja `#FF6B00`), seria divida de design.
- **Telas = secoes com toggle (espelha o QStackedWidget).** O menu troca a secao visivel; so uma tela por vez. Simples e fiel ao que o app fara com `QStackedWidget`.
- **Gaveta = sidebar colapsavel por classe no body + transicao CSS.** Estado alternado por clique na seta e por Ctrl+B (JS). Abre expandida na 1a visita (sem estado salvo) e "lembra" o ultimo estado via `localStorage` (no app, `QSettings`). Resolve a tensao "oculta total x descoberta".
- **Divisoria = splitter arrastavel em JS** ajustando o `flex-basis`/largura das colunas, com `min-width` em cada uma e duplo-clique para resetar a proporcao padrao (esquerda maior). Espelha `QSplitter` + `saveState/restoreState` do app.
- **Espelho ao vivo = lista guiada por um array JS + gatilho de demonstracao.** Como HTML nao tem `QFileSystemWatcher`, um pequeno controle de demonstracao ("simular arquivo entrando/saindo") mostra a lista se atualizando e o efeito sobre a selecao (um item marcado que sai e desmarcado, o contador cai, surge o aviso discreto). Demonstra o comportamento-contrato sem backend.
- **Selecao = checkbox por linha, estado unico em JS.** Contador de escopo derivado da selecao; barra verde por classe. A tela Verificar le a mesma estrutura de selecao (estado compartilhado).
- **Janela de revisao = modal reusando o de conferencia**, com a contagem real e o botao de gravar separado e destacado (barreira por clique deliberado, sem digitacao/checkbox).
- **Vocabulario "alteracao"** aplicado em todos os rotulos da UI; "edicao" so na tela Editor.
- **Responsividade por media query em 1280 px**: stepper em faixa fina, densidade compacta, rodape fixo.

## Risks / Trade-offs

- **Mockup pode divergir do que vira app** -> a spec `mockup-redesign-lote` e o contrato e o checklist de aceitacao do GATE; divergencia depois e divida de sincronia explicita.
- **"Espelho ao vivo" e dificil de transmitir em HTML estatico** -> gatilho de demonstracao que mostra item entrando/saindo e o efeito na selecao, em vez de so texto.
- **Escopo de 5 telas e grande** -> Lote em alta fidelidade; as outras 4 em esqueleto suficiente (menu/tokens/componentes compartilhados), sem detalhar o que pertence as changes C2/C3/C6/C7.
- **Gaveta totalmente oculta reduz descoberta** -> 1a execucao expandida + seta com icone reconhecivel e tooltip + atalho Ctrl+B.
- **Splitter + min-width em 1280 px pode espremer a leitura** -> densidade compacta e posicao padrao favorecendo a esquerda.
- **Cor como unico sinal exclui daltonicos** -> caixinha (selecao) e icone de alerta + texto (orfa) como sinais nao-cromaticos.

## Migration Plan

1. Construir o mockup no shell do contrato, apresentando parte a parte ao Mestre (de cima para baixo, como na secao 8 da proposta).
2. GATE - pausa obrigatoria para aprovacao do mockup pelo Mestre. Nenhum codigo antes disto.
3. Apos aprovacao: atualizar `PLAN.md` (marcar FASE 1 do redesign concluida e acrescentar as funcoes novas alem de C1-C8: gaveta, espelho ao vivo + busca/nav, divisoria movel, empilhar multi-aba), `docs/CONTEXTO-FLOWNC.md` e `HANDOFF.md`.
4. Iniciar a FASE 2 pela change C1, na ordem C1->C8, cada uma propondo seus deltas nas specs de comportamento.
- **Rollback:** o mockup e um arquivo versionado em git; reverter e um checkout. Sem qualquer impacto em producao (nenhum codigo de app muda nesta fase).

## Open Questions

- Densidade exata e profundidade de cada uma das 4 telas-esqueleto - resolver durante a construcao, com aprovacao parte a parte.
- Como o app implementara o espelho ao vivo na FASE 2 (`QFileSystemWatcher` + `settings_store`) e o comportamento fino sobre a selecao - decisao da FASE 2.
- Possivel colisao do atalho Ctrl+B no app Qt - verificar na FASE 2.
