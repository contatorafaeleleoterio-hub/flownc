## Context

O ciclo atual do FlowNC (auditoria revisada, `PLAN.md`) roda sob a regra **MOCKUP PRIMEIRO**: nenhuma UI nasce no app sem antes estar no mockup-contrato `mockups/painel_final_aprovado.html`. Esta change é a **FASE 1** desse ciclo para o redesign da tela Lote — produzir o mockup das 5 telas (Lote em alta fidelidade) e parar num **GATE** de aprovação do Mestre. As decisões de produto já foram fechadas em `docs/PROPOSTA-REDESIGN-LOTE.md` (seção 11, refino UX 2026-06-16): vocabulário "alteração", painel de Programas sem "+ Adicionar", barreira consciente por clique destacado, "Remover código" preserva a linha. O entregável é HTML/CSS/JS estático; não há mudança de Python nesta fase.

## Goals / Non-Goals

**Goals:**
- Reconstruir as 5 telas no shell do contrato preservando 100% do design system "Precisão Laranja".
- Levar o Lote à alta fidelidade com todos os elementos do redesign clicáveis (gaveta, stepper, divisória móvel, compositor de 4 abas, receita com órfã, painel espelho ao vivo simulado, rodapé com barreira).
- Esqueletar Editor, Códigos, Histórico e Verificar o suficiente para travar menu, navegação, tokens e os componentes compartilhados.
- Servir de **critério de aceitação** verificável no GATE (a spec `mockup-redesign-lote`).

**Non-Goals:**
- Nenhum código Python, file watcher real, persistência ou gravação (é mockup).
- Não atualizar as specs de comportamento do app (`rail-navegacao-4-telas`, `tela-lote-layout`, etc.) — isso é FASE 2 (C1–C8).
- Não atualizar `flownc/tests/test_ui_smoke.py` (FASE 2).
- Export da tela Verificar fica adiado.

## Decisions

- **Estender o shell existente, não recriar.** Trabalhar sobre `mockups/painel_final_aprovado.html` preserva tokens, fontes e o modal de conferência já aprovados. Alternativa descartada: começar do `novo_lote_UX.html` — tem o fluxo certo mas o visual errado (tema escuro, fontes via CDN, laranja `#FF6B00`), seria dívida de design.
- **Telas = seções com toggle (espelha o QStackedWidget).** O menu troca a seção visível; só uma tela por vez. Simples e fiel ao que o app fará com `QStackedWidget`.
- **Gaveta = sidebar colapsável por classe no `body` + transição CSS.** Estado alternado por clique na seta e por **Ctrl+B** (JS). Abre expandida na 1ª visita (sem estado salvo) e "lembra" o último estado via `localStorage` (no app, `QSettings`). Resolve a tensão "oculta total × descoberta".
- **Divisória = splitter arrastável em JS** ajustando o `flex-basis`/largura das colunas, com `min-width` em cada uma e **duplo-clique** para resetar à proporção padrão (esquerda maior). Espelha `QSplitter` + `saveState/restoreState` do app.
- **Espelho ao vivo = lista guiada por um array JS + gatilho de demonstração.** Como HTML não tem `QFileSystemWatcher`, um pequeno controle de demonstração ("simular arquivo entrando/saindo") mostra a lista se atualizando e o efeito sobre a seleção (um item marcado que sai é desmarcado, o contador cai, surge o aviso discreto). Demonstra o comportamento-contrato sem backend.
- **Seleção = checkbox por linha, estado único em JS.** Contador de escopo derivado da seleção; barra verde por classe. A tela Verificar lê a **mesma** estrutura de seleção (estado compartilhado).
- **Janela de revisão = modal reusando o de conferência**, com a contagem real e o **botão de gravar separado e destacado** (barreira por clique deliberado, sem digitação/checkbox).
- **Vocabulário "alteração"** aplicado em todos os rótulos da UI; "edição" só na tela Editor.
- **Responsividade por media query em 1280 px**: stepper em faixa fina, densidade compacta, rodapé fixo.

## Risks / Trade-offs

- **Mockup pode divergir do que vira app** → a spec `mockup-redesign-lote` é o contrato e o checklist de aceitação do GATE; divergência depois é dívida de sincronia explícita.
- **"Espelho ao vivo" é difícil de transmitir em HTML estático** → gatilho de demonstração que mostra item entrando/saindo e o efeito na seleção, em vez de só texto.
- **Escopo de 5 telas é grande** → Lote em alta fidelidade; as outras 4 em esqueleto suficiente (menu/tokens/componentes compartilhados), sem detalhar o que pertence às changes C2/C3/C6/C7.
- **Gaveta totalmente oculta reduz descoberta** → 1ª execução expandida + seta com ícone reconhecível e tooltip + atalho Ctrl+B.
- **Splitter + `min-width` em 1280 px pode espremer a leitura** → densidade compacta e posição padrão favorecendo a esquerda.
- **Cor como único sinal exclui daltônicos** → caixinha (seleção) e ícone ⚠ + texto (órfã) como sinais não-cromáticos.

## Migration Plan

1. Construir o mockup no shell do contrato, **apresentando parte a parte** ao Mestre (de cima para baixo, como na seção 8 da proposta).
2. **GATE** — pausa obrigatória para aprovação do mockup pelo Mestre. Nenhum código antes disto.
3. Após aprovação: atualizar `PLAN.md` (marcar FASE 1 do redesign concluída e **acrescentar as funções novas além de C1–C8**: gaveta, espelho ao vivo + busca/nav, divisória móvel), `docs/CONTEXTO-FLOWNC.md` e `HANDOFF.md`.
4. Iniciar a FASE 2 pela change C1, na ordem C1→C8, cada uma propondo seus deltas nas specs de comportamento.
- **Rollback:** o mockup é um arquivo versionado em git; reverter é um checkout. Sem qualquer impacto em produção (nenhum código de app muda nesta fase).

## Open Questions

- Densidade exata e profundidade de cada uma das 4 telas-esqueleto — resolver durante a construção, com aprovação parte a parte.
- Como o app implementará o espelho ao vivo na FASE 2 (`QFileSystemWatcher` + `settings_store`) e o comportamento fino sobre a seleção — decisão da FASE 2.
- Possível colisão do atalho Ctrl+B no app Qt — verificar na FASE 2.
