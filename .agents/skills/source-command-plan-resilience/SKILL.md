---
name: "source-command-plan-resilience"
description: "Refinamento do PLAN.md — Etapa 4/5: adiciona 'o que fazer se falhar' e como verificar o sucesso de cada passo."
---

# source-command-plan-resilience

Use this skill when the user asks to run the migrated source command `plan-resilience`.

## Command Template

# /plan-resilience

Você está na etapa 4 de 5 do refinamento de plano.

> Os arquivos `PLAN.md` e `HANDOFF.md` ficam na **raiz do projeto** (mesma pasta onde este projeto é aberto). Sempre leia e salve a partir de lá.

## Sua tarefa

1. Leia o `PLAN.md` atual (na raiz do projeto)
2. Para cada etapa, adicione:
   - O que fazer se falhar (fallback ou instrução de parada segura)
   - Como verificar que teve sucesso antes de avançar para a próxima etapa
3. Identifique etapas críticas e sinalize com `[CRÍTICO]`
4. Salve o `PLAN.md` atualizado (na raiz do projeto)

## Ao finalizar

Atualize o `HANDOFF.md` (na raiz do projeto) com o seguinte conteúdo:

```
# Handoff

etapa_concluida: 4-resilience
proximo_comando: /plan-validate
status: em_andamento

## Resumo da sessão
[descreva em 2-3 linhas o que foi adicionado]
```

Salve ambos os arquivos e informe ao usuário que a sessão pode ser encerrada.
