## Why

A direção anterior do painel de Lote (change `mockup-redesign-lote`: gaveta + stepper + 2 colunas Compositor/Receita + espelho ao vivo da pasta) foi **substituída** pela WSD v2.0, aprovada pelo Mestre em 23/06/2026 zona por zona. A virada de modelo é o foco **no programa, não na alteração**: cada edição vira **chip anexado à linha do próprio programa**, eliminando a "lista de alterações" separada. Falta o artefato executável — o mockup-contrato de alta fidelidade que materializa essa direção para aprovação no GATE antes de qualquer código de app.

## What Changes

- Construir o mockup-contrato em **`docs/_canonico/FlowNC_painel_final_aprovado.html`** (tema claro operacional), consumindo exclusivamente tokens/componentes de `docs/_canonico/design-system.html`.
- **BREAKING (vs. `mockup-redesign-lote`)**: abandona Compositor+Receita em 2 colunas, stepper de 3 passos e espelho ao vivo da pasta. Novo layout: **Editor de Lote no topo** (4 abas segmented: Substituir/Inserir/Renomear/Remover) + **Área de Trabalho** (fila de programas, cada linha = checkbox + nome + chips + lápis) + **Barra de resumo** no rodapé.
- **Edições = chips na linha do programa**, planejadas (pending) até **Executar**; chip clicável expande detalhe inline (de→para + ✕ por alteração); colapso `+N` a partir de 3 chips; conflito = chip âmbar + alerta.
- **Fila estática importada** via seletor nativo do Windows (`[+ Importar]`); sem espelho ao vivo. Alvo da edição = seleção por checkbox + "selecionar tudo"; botão "Adicionar edição aos arquivos" desabilitado sem seleção.
- **Painel direito = editor individual do G-code** (Editar rápido): desliza ao clicar no lápis, mostra estado real, busca/substituir ocorrência, **Salvar grava imediato**, fecha sem perder contexto. Realce de sintaxe por família de código.
- **Executar** = confirmação (N programas · N alterações · N avisos) → grava (sobrescreve original) → relatório por programa; chips viram "aplicado".
- **Verificação = tela própria** no menu (relatório código × programa), não embutida no Executar. Menu lateral = gaveta `sbnav__*` do DS, funções futuras "em breve".
- Estados obrigatórios demonstrados: vazio, fila importada (`O2500`–`O2503`), sem seleção, com seleção, chip planejado, chip expandido, conflito âmbar, erro bloqueante, confirmação, relatório final.

## Capabilities

### New Capabilities
- `mockup-painel-wsd-v2`: contrato visual do painel de Lote na direção WSD v2.0 — o conjunto de requisitos (layout de zonas, chips na linha, fila estática, painel direito de G-code, executar/verificação, estados obrigatórios) que o mockup `FlowNC_painel_final_aprovado.html` precisa satisfazer para ser aprovado no GATE.

### Modified Capabilities
<!-- Nenhuma. Esta change produz apenas o mockup-contrato (HTML); não altera comportamento do app.
     As specs de comportamento serão atualizadas nas changes da FASE 2, quando o código nascer. -->

## Impact

- Entregável: **`docs/_canonico/FlowNC_painel_final_aprovado.html`** — contrato visual oficial da tela de Lote; substitui qualquer mockup anterior como base.
- Sem alteração de código Python nesta change (FASE 1).
- A change `mockup-redesign-lote` fica **obsoleta** (direção antiga); deve ser arquivada/descartada após o GATE da v2.
- Docs sincronizados (espelho mockup ↔ doc): `docs/_canonico/PAINEL-LOTE-WSD-v2.md` (canônico descritivo, fonte de verdade) e o derivado `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md`; ao fim, atualizar `HANDOFF.md` e `PLAN.md`.
- DS como fonte de verdade visual: `docs/_canonico/design-system.html` + `DESIGN-SYSTEM.md` + `MAPA-ELEMENTOS.md`. App (`flownc/theme.py`) ainda na paleta antiga = dívida de sincronia da FASE 2.
- GATE obrigatório: ao fim, pausa para aprovação do mockup pelo Mestre antes da FASE 2.
