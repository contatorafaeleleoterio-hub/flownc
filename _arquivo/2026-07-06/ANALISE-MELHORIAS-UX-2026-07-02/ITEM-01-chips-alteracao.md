# ITEM 01 — Indicadores inteligentes das alterações (Chips) (P1)

## 1. Problema / objetivo
Padronizar o chip de alteração (ícone + resumo ≤20 chars + ✎/✕ on-hover + tooltip 500ms), 1 alteração = 1 chip, sempre com texto, acessível (Tab/Enter/Space, `role`, contraste 4.5:1).

## 2. Comportamento atual (arquivo:linha)
- Chip existe: CSS `.chip` e variantes por tipo (`01-…html:457-467`); ícone `.ci` (461). **CONFIRMADA.**
- Render: `chipIcon/chipText/chipCls` (`01-…html:2174-2176`); montagem `renderFiles` (2216). **CONFIRMADA.**
- Ações: hoje o chip **não** tem ✎/✕ inline; clicar expande uma gaveta de detalhe (`expandChip` 2342) onde há ✕ "Desfazer" (`removeChip` 2344). **CONFIRMADA — diverge: falta ✎/✕ on-hover no próprio chip.**
- Acessibilidade parcial: `role="button"`/`tabindex="0"` (2216); falta `role="listitem"`, `aria-label` com resumo, foco tem `:focus-visible` ring (703-704). **CONFIRMADA.**
- Sem tooltip com delay 500ms (só a gaveta de detalhe). **CONFIRMADA.**

## 3. Componentes envolvidos
Componente chip (CSS `.chip*` 457-473), render em `renderFiles`, gaveta de detalhe `.exprow-expand` (2232).

## 4. Arquivos envolvidos
DS `03-DESIGN-SYSTEM.html` (catalogar o chip com ✎/✕), `04-DESIGN-SYSTEM.md`, `01-PAINEL-CONTRATO-VISUAL.html`.

## 5. Estados envolvidos
`chips[].type/status/detail` (item 13). Sem estado interno no componente (props puras) — recomendação da spec.

## 6. Impactos
- **Área de Trabalho:** ✅ redesenho do chip + tooltip + ✎/✕ on-hover.
- **Editor:** ❌.
- **Execução:** ✅ estilo "aplicado" (já existe `chipCls→applied` 2174).

## 7. Dependências
Depende de **13/11** (status do chip). Base para **2, 3, 12**.

## 8. Riscos / regressão
Adicionar ✎/✕ no chip pode colidir com o clique que expande a gaveta (2216). Definir: ✎ abre editor da alteração, ✕ remove, clique no corpo expande — com `stopPropagation` (ver item 4/12).

## 9. Migração / alteração arquitetural
Nenhuma. Primeiro no DS (novo anatomia do chip), depois contrato.

## 10. Melhorias adicionais
Truncar resumo a 20 chars com ellipsis + tooltip completo. Altura fixa 24px reforça a linha compacta do item 2.

## 11. Decidido com o Mestre (02/07/2026)
- **Gaveta de detalhe: MANTER.** Clicar no corpo do chip expande os detalhes completos (`.exprow-expand`). Boa prática UI/UX: chip mostra resumo essencial na hora; detalhe completo a um clique (resumo→detalhe sob demanda). ✕ e ✎ vivem no próprio chip com `stopPropagation`; corpo abre a gaveta.
- **✎ (lápis) no chip: APROVADO.** Serve para **corrigir os dados daquela alteração** (ex.: "M03→M04" ⇒ "M03→M05"). **Não** é o Editor 2D (ITEM-08) nem abre o editor de código — são coisas distintas. É fluxo novo (hoje só remove); implementar junto ao padrão do chip.
- **Ordem:** este item é **P1**, entra depois da fundação (ITEM-13→11→10). Ver `00-ORDEM-DE-EXECUCAO.md`.
