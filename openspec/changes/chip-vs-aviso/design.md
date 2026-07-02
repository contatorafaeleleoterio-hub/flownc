## Context

A UI real do FlowNC é o HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` carregado no QWebEngine (`web_shell.py`). O ITEM-13 introduziu o campo `chip.status` (`pendente/aplicada/nao_encontrada/conflito/orfa`) emitido pelo `web_bridge._rebuild_derived`, mantendo `conflict` legado por retrocompatibilidade. O render, porém, ainda decide chip×falha pelo booleano `conflict` (`chipCls` binário), tratando falha como `.chip.warn` — mesmo elemento do chip, sem exclusão mútua real.

## Goals / Non-Goals

**Goals:**
- Separar visual e semanticamente **chip** (alteração válida) de **aviso** (falha) por meio de fonte única de decisão.
- Exclusão mútua: uma alteração é chip **ou** aviso, nunca ambos.
- Preservar rastreabilidade: aviso mantém ✕ (remover) e ganha ✎ (corrigir).

**Non-Goals:**
- Alterar o core ou o `web_bridge` (o `status` já é emitido).
- Mudar as regras de bloqueio de "Executar" (conflito/órfã já bloqueiam via `_mensagem_bloqueio`).
- Reescrever a gaveta de detalhe.

## Decisions

- **Tabela única `status → chip | aviso`** via helpers `alterStatus(c)` (usa `c.status`, com fallback derivado de `conflict`/`executed`), `isAviso(c)`, `avisoCls(c)`. Substitui o `chipCls` binário. *Alternativa descartada:* manter dois caminhos paralelos (chip warn + aviso) — reintroduz a ambiguidade que o item resolve.
- **Aviso herda a anatomia do chip** (mesmas classes `.chip-tx`/`.chip-acts`/`.chip-btn` e tooltip), com CSS `.aviso` espelhando `.chip`. *Por quê:* consistência de interação e reuso do markup de ações (`editChip`/`delChip`), sem componente novo de ação.
- **Dois tons semânticos:** `.aviso.warn` (âmbar) para `nao_encontrada`/`orfa`; `.aviso.err` (vermelho) para `conflito`. Segue os tokens `--warn-*`/`--err-*` já existentes.
- **DS = fonte da verdade:** componente e legenda no `03`/`04` (v2.7.0); contrato `01` sincronizado idêntico.

## Risks / Trade-offs

- [Perder o ✕ ao trocar chip→aviso (risco §8 do plano)] → o ramo do aviso em `renderFiles` reusa exatamente o bloco `.chip-acts` (✎+✕); demo no DS comprova.
- [Dados-demo sem `status` no contrato] → helper `alterStatus` deriva de `conflict`/`executed`, então cenários antigos continuam válidos; dois chips-demo receberam `status` para ilustrar os dois tons.
- [Regra de overflow que promove conflitos a visíveis (§8)] → mantida; o aviso continua sendo promovido como o chip de conflito era.
