## Why

O operador se perde na tela de Lote: ela nao comunica o que fazer nem em que ordem, e o app grava sem backup. Um erro de escopo ou selecao e caro. Esta change entrega o mockup-contrato da FASE 1, com 5 telas e o Lote em alta fidelidade, para aprovacao do Mestre no GATE antes de qualquer linha de codigo. O artefato novo nasce em `mockups/painel_nova_proposta.html` e substitui a base antiga de prototipagem. A fonte de verdade do conteudo continua sendo `docs/PROPOSTA-REDESIGN-LOTE.md` (refinado em 2026-06-16, secao 11).

## What Changes

- Reconstruir o mockup das 5 telas dentro do shell de `mockups/painel_nova_proposta.html` (mantendo o design system; descartando 100% do visual de `mockups/novo_lote_UX.html`, aproveitando so o fluxo).
- Menu vira gaveta estilo chat: oculta por padrao, seta no topo abre/fecha, mostra as 5 telas quando aberta; atalho Ctrl+B; abre expandida na 1a execucao. Isso quebra o principio do rail com 4 lugares fixos.
- 5a tela "Verificar" no menu com esqueleto: escopo = marcados, chips de codigos, relatorio codigo x programa.
- Topo apenas com a logo FlowNC; "Abrir/Salvar configuracao" ficam no cabecalho da secao "Editar Lote".
- Stepper cinza de 3 passos dentro do Lote: Configurar alteracoes -> Selecionar programas -> Revisar e executar (read-only, nunca laranja).
- Layout em 2 colunas com divisoria movel: esquerda Compositor+Receita maior/em foco; direita Programas dinamica; largura minima + duplo-clique reseta; posicao lembrada.
- Compositor com 4 abas: Substituir codigo, Inserir bloco, Renomear programa, Remover codigo (aba nova, remove so o codigo informado e preserva o resto da linha); botao "Adicionar alteracao"; campos de codigo aceitam valor digitado fora da biblioteca (autocomplete so sugere).
- Receita: cartoes read-only (Editar/Duplicar/Excluir) + acordeao (nome/data/tamanho/lixeira/divisoria 1px); alteracao orfa em ambar com icone de alerta + 2 botoes inline (Atribuir marcados / Remover alteracao) que bloqueiam Executar.
- Painel de Programas = espelho ao vivo da pasta configurada (simulado no mockup): abre direto, atualiza sozinho; selecao por caixinha; busca no cabecalho, navegacao por digitacao, destaque do painel em foco, Voltar ao topo, estados (nao configurada / vazia / sem acesso). Remove o botao "+ Adicionar" e o "Aplicar aos marcados". Isso quebra o fluxo abrir pasta + adicionar.
- Rodape: contador de escopo (N marcados / N alteracoes) + botao "Executar alteracao" em laranja que abre a janela de revisao com barreira consciente (botao de gravar separado/destacado + clique deliberado); quando desabilitado, mostra o motivo ao lado.
- Vocabulario unico "alteracao" em toda a UI visivel.
- Esqueletar as outras 4 telas (Editor com barra de busca unica; Codigos em 2 secoes + editar por linha; Historico; Verificar) o suficiente para travar menu, navegacao, tokens e os componentes compartilhados.

## Capabilities

### New Capabilities
- `mockup-redesign-lote`: contrato visual do redesign - o conjunto de requisitos que o mockup das 5 telas (Lote em alta fidelidade) precisa satisfazer para ser aprovado no GATE. E o criterio de aceitacao da FASE 1.

### Modified Capabilities
<!-- Nenhuma. Esta change produz apenas o mockup-contrato (HTML); nao altera o comportamento do app.
     As specs de comportamento serao atualizadas nas changes C1-C8 (FASE 2), quando o codigo nascer. -->

## Impact

- Entregavel: `mockups/painel_nova_proposta.html` - reconstruido/estendido para as 5 telas com o redesign do Lote. E o contrato que governa a FASE 2.
- Sem alteracao de codigo Python nesta change (FASE 1). O smoke `flownc/tests/test_ui_smoke.py` (hoje exige 4 telas) sera atualizado na FASE 2 para exigir 5.
- Funcoes novas alem de C1-C8 (a acrescentar ao `PLAN.md` depois do GATE): gaveta retratil, espelho ao vivo + busca/digitacao/foco/voltar-ao-topo, divisoria movel. Nucleo provavel na FASE 2: `settings_store` (pasta configurada) + `QFileSystemWatcher`.
- Specs de comportamento a atualizar na FASE 2 (C1-C8), nao aqui: `rail-navegacao-4-telas` (-> 5 telas), `tela-lote-layout`, `compositor-v4-abas`, `lote-programas-por-edicao`, `tela-codigos-biblioteca`, `tela-historico-restauracao`, `editor-de-arquivo`, `topo-global-configuracao`.
- Docs sincronizados: `docs/PROPOSTA-REDESIGN-LOTE.md` (canonico, ja refinado), `docs/CONTEXTO-FLOWNC.md`, `HANDOFF.md`, `PLAN.md` (FASE 1/2 apos o GATE).
- GATE obrigatorio: ao fim desta change, pausa para aprovacao do mockup pelo Mestre antes de iniciar a FASE 2.
