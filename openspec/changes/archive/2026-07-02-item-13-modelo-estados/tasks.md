## 1. Core — enum das 5 situações

- [x] 1.1 Criar `StatusAlteracao(str, Enum)` em `flownc/core/models.py` com `pendente/aplicada/nao_encontrada/conflito/orfa` (docstring PT-BR, ao lado de `Severity`).
- [x] 1.2 Adicionar teste em `flownc/tests/` cobrindo os 5 valores e o mapeamento com a tabela de `07-ARQUITETURA.md` (`Válida→pendente`, `Órfã→orfa`, `Conflito→conflito`).

## 2. Ponte — status por alteração

- [x] 2.1 Em `_rebuild_chips` (`web_bridge.py:765`), calcular `status` por chip: `orfa` (sem programa), `nao_encontrada` (`n==0`), `conflito` (`duplicado`/`colide_disco`), senão `pendente`/`aplicada`.
- [x] 2.2 Derivar `conflict = status in {nao_encontrada,conflito,orfa}` (retrocompat) e manter `conflictMsg`; adicionar `status` ao dict do chip sem remover campos existentes.
- [x] 2.3 Teste de serialização da ponte: o JSON do estado inclui `status` e o `conflict` derivado bate com o comportamento atual (sem regressão do âmbar).

## 3. Ponte — resultado de execução por programa

- [x] 3.1 Em `publish`/`runCheck`, gravar `p["execucao"] = {"aplicadas", "total", "quando"}` e marcar alterações efetivadas como `status = aplicada`.
- [x] 3.2 Bloquear execução quando houver `status` `conflito` ou `orfa`; permitir com `nao_encontrada` (0 ocorrência).
- [x] 3.3 Teste de execução parcial: contadores por programa corretos, `execucao` preenchido, alterações aplicadas viram `aplicada`; `execucao=null` antes de executar.

## 4. Documentação canônica

- [x] 4.1 Atualizar `07-ARQUITETURA.md`: tabela do estado JSON (campos `status` e `execucao`) e a tabela "Estados da alteração" unificada nas 5 situações.
- [x] 4.2 Confirmar que o componente `aviso` no contrato `01` e no DS `03/04` está coerente com o enum (nomes e cores).

## 5. Verificação

- [x] 5.1 Rodar `flownc/.venv/Scripts/python.exe -m pytest` (verde, zero regressão), `mypy` no core e `ruff`.
- [x] 5.2 Smoke manual: montar alterações que produzam cada uma das 5 situações e conferir o estado JSON (não o render, que é dos itens 1/3/5).
