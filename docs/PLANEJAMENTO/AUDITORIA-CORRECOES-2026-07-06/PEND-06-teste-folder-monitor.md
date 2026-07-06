> **DECIDIDO (entrevista 06/07)** — especificação vigente e tarefa correspondente em `02-BACKLOG-REFINADO.md`. Este PEND é o registro do achado da auditoria, não a spec.

# PEND-06 — Teste dedicado do monitor de pasta ausente

**Severidade:** 🟢 · **Origem:** §5 do plano UX Explorer · **Status:** pendente

## Estado verificado
O plano exige os novos testes `test_folder_monitor.py`, `test_web_bridge_explorer_actions.py` e teste de migração de máquinas. Existem: cobertura de folder monitor e ações do explorer **dentro de** `flownc/tests/test_web_bridge.py`, migração em `test_machine_store.py`, e `test_file_type_formatting.py` dedicado. Não existem os arquivos dedicados `test_folder_monitor.py` e `test_web_bridge_explorer_actions.py`.

## Avaliação
Cobertura funcional existe; a divergência é de **organização** (arquivo dedicado vs. embutido). Risco baixo.

## Decisão necessária (Mestre)
- **(a)** Aceitar como está (registrar exceção no plano-base) — recomendado.
- **(b)** Extrair os testes para arquivos dedicados conforme o plano.

## Critério de conclusão
Decisão registrada; se (b), arquivos criados com pytest verde.
