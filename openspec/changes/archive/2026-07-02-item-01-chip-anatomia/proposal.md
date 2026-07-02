## Why

O chip de alteração hoje mostra só um rótulo genérico ("Substituir") e não tem ações inline — para remover é preciso abrir a gaveta de detalhe, e não há como **corrigir os dados** de uma alteração (só remover e refazer). Falta padrão: sem resumo dos dados, sem tooltip, acessibilidade parcial. O ITEM-01 padroniza a anatomia do chip (ícone + resumo ≤20 chars + ✎/✕ on-hover + tooltip 500ms + teclado), base visual para os itens 2, 3 e 12.

## What Changes

- **Anatomia do chip** (DS `03`/`04` v2.6.0 → contrato `01`, aprovado pelo Mestre 02/07/2026):
  - Ícone + **resumo dos dados** (ex.: `G54 → G55`) truncado em ≤20 chars com ellipsis; 1 alteração = 1 chip; altura fixa 24px.
  - **✎ (corrigir dados)** e **✕ (remover)** revelados on-hover/foco, com `stopPropagation`; clique no corpo continua abrindo a gaveta de detalhe.
  - **✎ corrige os dados da alteração** (traz de volta ao compositor pré-preenchido) — **não** é o Editor 2D (ITEM-08).
  - **Tooltip** com o texto completo após 500ms de hover/foco.
  - **Acessibilidade:** chip focável (Tab), Enter/Espaço abre detalhe, Delete remove; `role="listitem"` em lista com `aria-label`; contraste ≥4.5:1; respeita `prefers-reduced-motion`.
- **Sem mudança de backend:** o bridge já expõe os campos usados (`from/to/block/pos/prefix/code`, `editId`); o ✎ reusa `switchTab` + `removeProgramEdit` (existentes). Nenhuma alteração em `web_bridge.py`/core.

## Capabilities

### New Capabilities
- `chip-alteracao`: anatomia e comportamento padronizados do chip de alteração (ícone + resumo truncado + ✎/✕ + tooltip + teclado), incluindo a distinção entre corrigir dados (✎) e o editor de código (ITEM-08).

## Impact

- `docs/_canonico/03-DESIGN-SYSTEM.html` — CSS `.chip`/`.chip-tx`/`.chip-acts`/`.chip-btn`/tooltip + `.chip.applied`; demo atualizada.
- `docs/_canonico/04-DESIGN-SYSTEM.md` — changelog v2.6.0.
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — CSS + markup do chip no `renderFiles` + helpers `chipTrunc/chipKey/delChip/editChip`; `chips-cell` vira `role="list"`.
- Sem impacto em `flownc/core`, `flownc/ui/web_bridge.py` (comportamento inalterado).
