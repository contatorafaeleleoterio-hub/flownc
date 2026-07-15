## Why

Hoje a falha de uma alteração é renderizada como um **chip estilizado** (`.chip.warn`): chip e aviso são o mesmo elemento, sem exclusão mútua real. O ITEM-13 já modela as 5 situações (`pendente/aplicada/nao_encontrada/conflito/orfa`), mas o front-end ainda decide pelo booleano `conflict`. O usuário não distingue "o que vai acontecer" (alteração válida) de "algo precisa de atenção" (falha).

## What Changes

- Render dirigido por **tabela única** `status → chip | aviso`: `pendente`/`aplicada` renderizam **chip**; `nao_encontrada`/`orfa`/`conflito` renderizam **aviso ⚠** no lugar do chip.
- **Exclusão mútua**: chip e aviso nunca coexistem para a mesma alteração.
- Dois tons de aviso: `.aviso.warn` (âmbar — não encontrada/órfã, dá pra seguir) e `.aviso.err` (vermelho — conflito, bloqueia executar).
- O **aviso herda a anatomia do chip**: resumo truncado, ✎ (corrigir) / ✕ (remover) on-hover/foco, tooltip 500ms com a mensagem da falha, gaveta de detalhe no clique. Garante o ✕ ao virar aviso.
- Adicionado `.rmchip.err` (detalhe inline do conflito em vermelho).
- **Sem backend novo**: o `web_bridge` já entrega `chip.status` (ITEM-13) + `conflict` legado; o front deriva via `alterStatus/isAviso/avisoCls`.

## Capabilities

### New Capabilities
- `chip-vs-aviso`: exclusão mútua entre chip (alteração válida) e aviso (falha) por situação, com dois tons e anatomia compartilhada.

### Modified Capabilities
<!-- Nenhuma capability existente tem seus REQUISITOS alterados. -->

## Impact

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — helpers `alterStatus/isAviso/avisoCls/chipCls/chipIcon/chipText`, ramo chip×aviso em `renderFiles`, CSS `.aviso` (anatomia) + `.rmchip.err`.
- `docs/_canonico/03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` (v2.7.0) — espelho do componente e legenda.
- Backend (`flownc/`): **intocado** — `chip.status` já emitido desde o ITEM-13.
