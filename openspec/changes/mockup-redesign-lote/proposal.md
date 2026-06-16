## Why

O operador se perde na tela de Lote: ela não comunica **o que fazer nem em que ordem**, e o app grava **sem backup** — então um erro de escopo/seleção é caro. Esta change entrega o **mockup-contrato** do redesign (FASE 1; regra inegociável **MOCKUP PRIMEIRO**) das 5 telas, com o Lote em alta fidelidade, para aprovação do Mestre no **GATE** antes de qualquer linha de código. Fonte de verdade do conteúdo: `docs/PROPOSTA-REDESIGN-LOTE.md` (refinado em 2026-06-16, seção 11).

## What Changes

- Reconstruir o mockup das **5 telas** dentro do shell de `mockups/painel_final_aprovado.html` (mantendo o design system; **descartando 100%** do visual de `mockups/novo_lote_UX.html` — só o fluxo é aproveitado).
- **Menu vira gaveta estilo chat**: oculta por padrão (some por completo), uma seta no topo abre/fecha, mostra as 5 telas (ícone + nome) quando aberta; atalho Ctrl+B; abre expandida na 1ª execução. **BREAKING** do princípio "rail com 4 lugares fixos".
- **5ª tela "Verificar"** no menu (esqueleto: escopo = marcados, chips de códigos, relatório código×programa).
- **Topo apenas com a logo FlowNC** (remove o botão "i"); "Abrir/Salvar configuração" ficam no cabeçalho da seção "Editar Lote".
- **Stepper** cinza de 3 passos dentro do Lote: Configurar alterações → Selecionar programas → Revisar e executar (read-only, nunca laranja).
- **Layout em 2 colunas com divisória móvel** (esquerda Compositor+Receita maior/em foco; direita Programas dinâmica; largura mínima + duplo-clique reseta; posição lembrada). **Substitui** a proporção fixa 40/60.
- **Compositor com 4 abas**: Substituir código · Inserir bloco · Renomear programa · **Remover código** (aba nova — remove só o código informado, preserva o resto da linha); botão **"Adicionar alteração"**; campos de código **aceitam valor digitado fora da biblioteca** (autocomplete só sugere).
- **Receita**: cartões read-only (Editar/Duplicar/Excluir) + acordeão (nome/data/tamanho/lixeira/divisória 1px); **alteração órfã** em âmbar com **ícone ⚠ + 2 botões inline** (Atribuir marcados / Remover alteração) que **bloqueia** o Executar.
- **Painel de Programas = espelho ao vivo** da pasta configurada (simulado no mockup): abre direto, atualiza sozinho; **seleção por caixinha**; busca no cabeçalho, navegação por digitação, destaque do painel em foco, "Voltar ao topo", estados (não configurada / vazia / sem acesso). **Remove** o botão "+ Adicionar" e o "Aplicar aos marcados". **BREAKING** do fluxo "abrir pasta + adicionar".
- **Rodapé**: contador de escopo (N marcados · N alterações) + botão **"Executar alteração"** (laranja) que abre a **janela de revisão com barreira consciente** (botão de gravar separado/destacado + clique deliberado); quando desabilitado, mostra o **motivo** ao lado.
- **Vocabulário único "alteração"** em toda a UI visível.
- Esqueletar as outras 4 telas (Editor com barra de busca única; Códigos em 2 seções + editar por linha; Histórico; Verificar) o suficiente para travar menu, navegação, tokens e os componentes compartilhados.

## Capabilities

### New Capabilities
- `mockup-redesign-lote`: contrato visual do redesign — o conjunto de requisitos que o mockup das 5 telas (Lote em alta fidelidade) precisa satisfazer para ser aprovado no GATE. É o critério de aceitação da FASE 1.

### Modified Capabilities
<!-- Nenhuma. Esta change produz apenas o mockup-contrato (HTML); não altera o comportamento do app.
     As specs de comportamento serão atualizadas nas changes C1–C8 (FASE 2), quando o código nascer. -->

## Impact

- **Entregável:** `mockups/painel_final_aprovado.html` — reconstruído/estendido para as 5 telas com o redesign do Lote. É o **contrato** que governa a FASE 2.
- **Sem alteração de código Python** nesta change (FASE 1). O smoke `flownc/tests/test_ui_smoke.py` (hoje exige 4 telas) será atualizado na FASE 2 para exigir 5.
- **Funções novas além de C1–C8** (a acrescentar ao `PLAN.md` depois do GATE): gaveta retrátil, espelho ao vivo + busca/digitação/foco/voltar-ao-topo, divisória móvel. Núcleo provável na FASE 2: `settings_store` (pasta configurada) + `QFileSystemWatcher`.
- **Specs de comportamento a atualizar na FASE 2 (C1–C8), não aqui:** `rail-navegacao-4-telas` (→ 5 telas), `tela-lote-layout`, `compositor-v4-abas`, `lote-programas-por-edicao`, `tela-codigos-biblioteca`, `tela-historico-restauracao`, `editor-de-arquivo`, `topo-global-configuracao`.
- **Docs sincronizados:** `docs/PROPOSTA-REDESIGN-LOTE.md` (canônico, já refinado), `docs/CONTEXTO-FLOWNC.md`, `HANDOFF.md`, `PLAN.md` (FASE 1/2 após o GATE).
- **GATE obrigatório:** ao fim desta change, **pausa** para aprovação do mockup pelo Mestre antes de iniciar a FASE 2.
