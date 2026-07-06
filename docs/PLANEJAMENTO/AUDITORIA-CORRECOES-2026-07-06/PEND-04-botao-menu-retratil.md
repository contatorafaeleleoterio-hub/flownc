> **DECIDIDO (entrevista 06/07)** — especificação vigente e tarefa correspondente em `02-BACKLOG-REFINADO.md`. Este PEND é o registro do achado da auditoria, não a spec.

# PEND-04 — Botão do menu retrátil sem as alterações solicitadas

**Severidade:** 🟡 · **Origem:** bloco E do plano UX Explorer / gaveta retrátil do DS · **Status:** pendente de especificação + correção

## O que o Mestre reportou (06/07)
O botão do menu retrátil (recolher/expandir a sidebar) não recebeu as alterações solicitadas.

## Estado verificado
- Contrato `01`: botão `#sbnav-toggle` existe (linha 1513), posicionado no meio da divisão (`left:218px`, colapsado `left:46px`), com rotação do ícone e persistência em `localStorage` (`flownc.sidebarCollapsed`, linha 2148).
- Recolhimento automático ao abrir o importador implementado (`collapseSidebarForImporter`, linha 3106).
- DS `03`: gaveta retrátil canônica com handle ◄ no meio da divisão (linhas 682/1848/2914).

## Lacuna
A auditoria **não localizou nos planos vigentes** qual alteração específica do botão ficou de fora — o pedido pode ter sido verbal ou estar num plano não registrado. **Bloqueado até o Mestre descrever a alteração esperada** (aparência? posição? comportamento? o handle ◄ do DS não corresponde ao botão do app?).

## Próximo passo
1. Mestre descreve o comportamento/visual esperado do botão.
2. Comparar contra DS `03` (gaveta canônica) e contrato `01`; registrar a divergência exata aqui.
3. Corrigir via DS → contrato → app.

## Critério de conclusão
Botão idêntico à especificação do Mestre e ao DS, validado no app real.
