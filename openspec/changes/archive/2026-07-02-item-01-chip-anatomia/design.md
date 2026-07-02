## Contexto

A UI real é o HTML `01-PAINEL-CONTRATO-VISUAL.html` no QWebEngine; o chip é renderizado em `renderFiles`. O bridge (`web_bridge.py::_rebuild_derived`) já monta cada chip com `type`, `status`, `editId` e os campos de dados por tipo (`from/to`, `block/pos/anchor`, `prefix/newName`, `code`). Portanto a anatomia nova é **puramente de front-end** (CSS + markup + helpers JS).

## Decisões

### ✎ corrige dados reusando o compositor
`editChip` chama `switchTab(tipo)`, pré-preenche os campos do compositor com os dados do chip e remove o chip atual (`removeChip` → `removeProgramEdit` no bridge). O usuário ajusta e confirma, recriando a alteração corrigida. Evita um método de bridge novo e mantém uma única porta de criação (`createEdit`). Distinto do Editor 2D (ITEM-08), que edita o código-fonte do programa.

### Tooltip por CSS com atraso
`.chip[data-tip]::after` com `transition-delay:.5s` no hover/foco — sem JS de timer, sem dependência. Suprimido sob `prefers-reduced-motion`.

### Ações não disparam a gaveta
`✎`/`✕` chamam `event.stopPropagation()`; o clique no corpo mantém `expandChip`. `tabindex="-1"` nos botões evita capturar o Tab (o foco vai ao chip; Delete no chip remove).

### Truncagem
`chipTrunc` corta o resumo em 19 chars + “…”; o texto completo vive no `data-tip`/`aria-label`.

## Alternativas descartadas
- Método de bridge `editEdit` para correção in-place preservando id/ordem: adiado — a correção via compositor atende a decisão do Mestre; correção in-place pode virar refino futuro se desejado.

## Riscos
Baixo (só front-end). Verificação = revisão visual lado a lado app↔contrato + suíte pytest (backend inalterado, zero regressão).
