# ITEM 02 — Layout para múltiplas alterações (Overflow +N) (P2)

## 1. Problema / objetivo
Uma linha fixa; chips que não cabem viram `+N`; clique no `+N` abre **popover** com a lista completa (cada um com ✎/✕); hover = tooltip. Medir quantos cabem via **ResizeObserver** (não corte parcial). Sem scroll horizontal. Ordem = cadastro.

## 2. Comportamento atual (arquivo:linha)
- Container 1 linha: `.chips-cell{flex-wrap:nowrap;overflow:hidden}` (`01-…html:424`). **CONFIRMADA.**
- Overflow: mostra **fixos 2 primeiros** + promove conflitos; `+N` via `.chip-more` (`renderFiles` 2213-2218). **CONFIRMADA — usa contagem fixa (2), não medição.**
- `+N` **não abre popover**: `onclick="expandChip(fi,firstHidden)"` (2218) só expande **um** chip oculto na gaveta inline. **CONFIRMADA — diverge da spec (deveria listar todos os ocultos).**
- Sem ResizeObserver; corte é por contagem fixa. **CONFIRMADA.**

## 3. Componentes envolvidos
`.chips-cell` (424), `.chip-more` (469), `renderFiles` overflow (2213), gaveta `.exprow-expand` (2232).

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html`, DS (componente popover de chips ocultos).

## 5. Estados envolvidos
`chips[]` (ordem de cadastro). Nenhum estado novo persistente; medição é efêmera (ResizeObserver).

## 6. Impactos
- **Área de Trabalho:** ✅ `+N` abre popover com todos os ocultos + ✎/✕.
- **Editor:** ❌.
- **Execução:** ❌.

## 7. Dependências
Depende de **1** (anatomia do chip com ✎/✕) e **3** (avisos sempre visíveis — já promovidos, 2215).

## 8. Riscos / regressão
ResizeObserver dentro de QWebEngine: ok (Chromium), mas cuidado com re-render em loop (observer → render → resize). Debounce. Manter a regra "conflito sempre visível" (2215) mesmo com medição dinâmica.

## 9. Migração / alteração arquitetural
Trocar contagem fixa (2) por medição; trocar `expandChip(firstHidden)` por popover de lista. Justificada (spec: hover-only viola WCAG 2.2 1.4.13; clique abre popover).

## 10. Melhorias adicionais
Reusar a gaveta `.exprow-expand` como fonte do conteúdo do popover, evitando duplicar markup.

## 11. Validar com o Mestre
- Popover flutuante (novo componente) vs. manter a gaveta inline atual expandindo todos os ocultos? (popover é o pedido da spec).
