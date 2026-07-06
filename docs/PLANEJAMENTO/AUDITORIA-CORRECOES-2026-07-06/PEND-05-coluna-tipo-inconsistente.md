> **DECIDIDO (entrevista 06/07)** — especificação vigente e tarefa correspondente em `02-BACKLOG-REFINADO.md`. Este PEND é o registro do achado da auditoria, não a spec.

# PEND-05 — Coluna Tipo: backend sem UI — decidir completar ou remover

**Severidade:** 🟡 · **Origem:** etapa B1 do plano UX Explorer · **Status:** pendente de decisão

## Estado verificado
- Backend implementado: campo `"type"` em `_program_from_path` (`flownc/ui/web_bridge.py:147`) + teste `flownc/tests/test_file_type_formatting.py` verde.
- **UI ausente:** o contrato `01` não tem coluna Tipo — a grade (linhas 475/484) vai de Programa direto para Editar/Avisos/chips/Modificado/Tamanho; nenhum `.col-tp` no HTML, apesar de o commit `3e64f7c` declarar "renderizar coluna".
- Resultado: a etapa B1 está **incompleta/incorreta** — dado calculado que nunca aparece na interface.

## Decisão necessária (Mestre)
- **(a)** Completar: adicionar a coluna Tipo no contrato conforme DS (atenção: conflita com PEND-02 se a decisão for reverter a lista ao layout anterior).
- **(b)** Descartar: remover o campo `"type"` do backend + teste, eliminando código morto.

Recomendação: decidir **junto com a PEND-02** (o layout final da lista define se a coluna entra).

## Arquivos
`flownc/ui/web_bridge.py:147` · `flownc/tests/test_file_type_formatting.py` · `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` · DS `03/04`.

## Critério de conclusão
Backend e UI coerentes entre si (coluna existe e exibe o tipo, OU campo removido por completo), testes verdes.
