# ITEM 07 — Reposicionamento do botão Limpar Painel (P2)

## 1. Problema / objetivo
Mover "Limpar" para o topo do painel, junto às ações principais. Estilo secundário/ghost (nunca igual ao Executar); espaçamento ≥16px; confirmação só se houver alteração pendente não executada; ícone + label.

## 2. Comportamento atual (arquivo:linha)
- O botão vive no **rodapé** (`footer.resumo-bar`), rotulado **"Limpar edições"**, `.btn.ghost`, `onclick="clearEdits()"` (`01-…html:1398-1401`). Fica ao lado esquerdo de "Executar" (`.btn.cta` 1407), separados por `exec-gap` (1406) e comentário de afastamento (504). **CONFIRMADA.**
- Já é **ghost** (secundário) e já há gap contra o Executar — parcialmente atende os requisitos de estilo/separação. **CONFIRMADA.**
- `clearEdits()` em 3219; desabilita quando `totalEdits===0` (2358). **CONFIRMADA.**
- Não há confirmação antes de limpar. **CONFIRMADA (falta o diálogo condicional).**

## 3. Componentes envolvidos
`resumo-bar` footer (1387-1411), `clearEdits` (3219), modais DS.

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html`, DS (posição das ações; modal de confirmação).

## 5. Estados envolvidos
Deriva de `chips.length`/execução (para decidir se confirma). Nenhum novo.

## 6. Impactos
- **Área de Trabalho:** ✅ reposicionar + confirmação condicional.
- **Editor:** ❌.
- **Execução:** ❌.

## 7. Dependências
Leve. Relaciona com **12** (organização das ações do painel) e **11** (saber se há pendência não executada).

## 8. Riscos / regressão
Mover para o topo aproxima de outras ações primárias — manter ghost + ≥16px para evitar misclick perto de Executar/Adicionar. Confirmação nativa é proibida (usar modal DS, `02-CONTEXTO §17.2`).

## 9. Migração / alteração arquitetural
Nenhuma. Reposicionamento + reaproveitar modal DS existente (`.modal-overlay`).

## 10. Melhorias adicionais
Revisar rótulo: spec diz "Limpar painel"; hoje é "Limpar edições". Alinhar vocabulário (§10 "nome do botão = efeito").

## 11. Validar com o Mestre
- "Topo do painel" = junto ao compositor de edições (topo-central) ou junto ao seletor de máquina? Confirmar destino exato.
- Rótulo: "Limpar edições" (atual, mais preciso) vs "Limpar painel" (spec)?
