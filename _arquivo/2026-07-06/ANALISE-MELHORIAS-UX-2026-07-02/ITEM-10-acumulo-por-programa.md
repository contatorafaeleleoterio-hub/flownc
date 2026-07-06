# ITEM 10 — Acúmulo de configurações por programa (P0 · crítico)

## 1. Problema / objetivo
Garantir, como invariante do produto, que cada programa mantenha uma coleção ordenada de alterações independente da seleção, e que trocar a seleção **nunca** altere `alteracoes[]`. Requisitos EARS [REQ-ACC-01..05].

## 2. Comportamento atual (arquivo:linha)
- Seleção **já** separada do domínio: `selectedProgramIds` no estado (`web_bridge.py:78`), alterada só por `selectProgram` (`web_bridge.py:228-237`). **CONFIRMADA — a regressão que a spec teme não existe hoje.**
- Edições em `self._edits` com `targets`; `createEdit` usa `targets or selectedProgramIds` (`web_bridge.py:462`) e **anexa** ao fim (`self._edits.append`, `web_bridge.py:470`). **CONFIRMADA (REQ-ACC-03 já atendido).**
- Ordem de aplicação = ordem do lote, em cadeia (`lote_scan.py`; `07-ARQUITETURA.md:230`). **CONFIRMADA (REQ-ACC-04).**
- `selectProgram` também poda `self._edits` órfãos (`web_bridge.py:241-248`) — **verificar** se ao desmarcar um programa alguma edição associada é removida (risco de violar REQ-ACC-02). **HIPÓTESE — ler 240-250 na Fase 2.**

## 3. Componentes envolvidos
Ponte (`selectProgram`, `createEdit`, `removeEdit`), projeção de chips por programa, resumo.

## 4. Arquivos envolvidos
`flownc/ui/web_bridge.py`, `flownc/ui/lote_scan.py`, testes em `flownc/tests/`.

## 5. Estados envolvidos
- `selectedProgramIds` — UI, escreve `selectProgram`.
- `self._edits` / `programs[].chips` — domínio, escreve `createEdit`/`removeEdit`; **não** deve ser tocado por `selectProgram`.

## 6. Impactos
- **Área de Trabalho:** ✅ invariante travado por teste.
- **Editor:** ❌ não se aplica.
- **Execução:** ✅ ordem de cadastro respeitada (já é).

## 7. Dependências
Depende de **13** (modelo). Base para **6** (undo remove exatamente a leva anexada por id) e **11**.

## 8. Riscos / regressão
Risco central está no acoplamento de `selectProgram` com `self._edits` (poda de órfãos, `web_bridge.py:241-248`): confirmar que desmarcar não apaga edição já anexada. Se apagar, é a regressão exata do item — corrigir.

## 9. Migração / alteração arquitetural
Provável nenhuma estrutural. Ação principal = **testes de regressão**: (a) trocar seleção não altera `chips[]`/`_edits`; (b) 2ª leva preserva a 1ª; (c) execução respeita ordem de cadastro.

## 10. Melhorias adicionais
Elevar [REQ-ACC-01..05] a "constituição do produto" em `02-CONTEXTO-FLOWNC.md §10` (princípios de design).

## 11. Validar com o Mestre
- Ao **desmarcar** um programa que já tem edições anexadas, as edições devem **permanecer** (spec diz sim). Confirmar — hoje a poda de órfãos em `web_bridge.py:241` pode conflitar.
