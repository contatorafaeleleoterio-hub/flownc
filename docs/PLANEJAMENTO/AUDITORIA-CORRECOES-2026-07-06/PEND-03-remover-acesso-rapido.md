> **DECIDIDO (entrevista 06/07)** — especificação vigente e tarefa correspondente em `02-BACKLOG-REFINADO.md`. Este PEND é o registro do achado da auditoria, não a spec.

# PEND-03 — Remover "Acesso rápido" (não solicitado)

**Severidade:** 🔴 · **Origem:** etapa C3a/C3b do plano UX Explorer · **Status:** pendente de remoção

## O que o Mestre reportou (06/07)
O "Acesso rápido" não foi solicitado e deve ser removido.

> Nota de auditoria: o Acesso rápido consta no plano unificado aprovado (Bloco C3) e no DS. A decisão de 06/07 prevalece — ao remover, atualizar plano-base e DS para não ser reimplementado depois.

## Estado verificado
- Contrato `01`: botão `#explorer-quick-btn` + menu `#explorer-quick-menu` (linhas 1671-1681), handlers `toggleQuickAccessMenu` e fallback stub "Acesso rápido ainda não está disponível neste fluxo" (linha 2793) — ou seja, além de não solicitado, está **parcialmente funcional**.
- Bridge: slot `getQuickAccessFolders()` em `flownc/ui/web_bridge.py`.
- DS `03-DESIGN-SYSTEM.html`: componente catalogado (~linhas 2043-2092, estados da barra de ações).

## Escopo da remoção (não executar sem "pode seguir")
1. Contrato: remover botão, menu, JS (`toggleQuickAccessMenu` etc.) e CSS `explorer-actions-bar__quick`/`explorer-quick-menu`.
2. Bridge: remover `getQuickAccessFolders()` + testes correspondentes em `test_web_bridge.py`.
3. DS: atualizar o card da barra de ações (barra continua com Copiar/Renomear/Duplicar/Apagar — confirmar com o Mestre se a barra inteira permanece).
4. Plano-base: anotar C3 revisado (Acesso rápido removido por decisão de 06/07).

## Pergunta aberta ao Mestre
A **barra de ações** (Copiar/Renomear/Duplicar/Apagar) permanece, removendo só o Acesso rápido? Ou remover a barra inteira (isso também ajuda a PEND-01)?

## Critério de conclusão
Nenhuma referência a quick access no contrato, bridge, DS e testes; pytest/ruff/mypy verdes; revisão visual aprovada.
