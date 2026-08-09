# ITEM 03 — Exclusão mútua: chip válido × aviso de falha (P1)

## 1. Problema / objetivo
Máquina de estados por alteração; renderizar **chip** para PENDENTE/VALIDA/EXECUTADA e **aviso ⚠** (substituindo o chip) para NAO_ENCONTRADA/NAO_APLICAVEL/CONFLITO. Aviso carrega resumo da alteração falha + ✕ para removê-la. Chip e aviso nunca coexistem para a mesma alteração.

## 2. Comportamento atual (arquivo:linha)
- Hoje não há substituição: a falha é renderizada como **um chip estilizado de aviso** (`.chip.warn`, `chipCls` retorna `'warn'` quando `c.conflict` `01-…html:2174`; texto `⚠ + label` 2176). **CONFIRMADA — chip e aviso são o mesmo elemento, não há exclusão mútua real conforme a spec.**
- Só existe o booleano `conflict` + `conflictMsg` (`01-…html:2323,2335`); não há os 3 status de falha distintos. **CONFIRMADA.**
- Remoção da alteração falha: possível via gaveta `removeChip` (2344) e chip warn é sempre promovido a visível no overflow (2215). **CONFIRMADA (rastreabilidade parcial ok).**

## 3. Componentes envolvidos
`chipCls/chipText` (2174), `renderFiles` (2216), gaveta de detalhe (2232-2244), CSS `.chip.warn`/`.detail-warn` (466, 2243).

## 4. Arquivos envolvidos
DS (definir o componente "aviso de alteração" distinto do chip), `01-PAINEL-CONTRATO-VISUAL.html`, `web_bridge.py` (status de falha).

## 5. Estados envolvidos
`chips[].status` (item 13): decidir render via **única fonte** (tabela status→render). Avisos de alterações distintas coexistem com chips de outras (por alteração, não por programa).

## 6. Impactos
- **Área de Trabalho:** ✅ novo componente "aviso" separado do chip.
- **Editor:** ❌.
- **Execução:** ✅ status vira NAO_ENCONTRADA/NAO_APLICAVEL após `runCheck`/`publish`.

## 7. Dependências
Depende de **13** (3 status de falha) e **1** (anatomia). Alimenta **2** (overflow promove avisos) e **12** (badge `⚠ n`).

## 8. Riscos / regressão
A regra de overflow que promove conflitos a visíveis (2215) já pressupõe que aviso ≠ oculto — manter. Risco: perder o ✕ ao trocar chip→aviso; garantir ✕ no aviso.

## 9. Migração / alteração arquitetural
Introduzir função única de decisão de render (`renderAlteracao(status)`) substituindo o `chipCls` binário. Justificada: elimina a ambiguidade chip-que-é-aviso.

## 10. Melhorias adicionais
Tooltip do aviso com resumo: `⚠ M8→M08 — não encontrado` (spec) — hoje `conflictMsg` já traz o texto (2243), reaproveitar.

## 11. Validar com o Mestre
- Confirmar os 3 status de falha (NAO_ENCONTRADA vs NAO_APLICAVEL vs CONFLITO) — hoje só existe "conflito/não encontrado" como um só. Precisa dos 3 separados?
