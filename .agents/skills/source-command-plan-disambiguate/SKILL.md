---
name: "source-command-plan-disambiguate"
description: "Refinamento do PLAN.md — Etapa 2/5: remove ambiguidades e deixa cada passo claro o suficiente para qualquer agente executar."
---

# source-command-plan-disambiguate

Use this skill when the user asks to run the migrated source command `plan-disambiguate`.

## Command Template

# /plan-disambiguate

Você está na etapa 2 de 5 do refinamento de plano.

> Os arquivos `PLAN.md` e `HANDOFF.md` ficam na **raiz do projeto** (mesma pasta onde este projeto é aberto). Sempre leia e salve a partir de lá.

## Sua tarefa

1. Leia o `PLAN.md` atual (na raiz do projeto)
2. Identifique e corrija:
   - Passos vagos ou com mais de uma interpretação possível
   - Dependências implícitas não documentadas
   - Termos técnicos sem definição clara
   - Etapas que assumem contexto que um agente externo não teria
3. Reescreva os trechos problemáticos com linguagem explícita e direta
4. Salve o `PLAN.md` atualizado (na raiz do projeto)

## Ao finalizar

Atualize o `HANDOFF.md` (na raiz do projeto) com o seguinte conteúdo:

```
# Handoff

etapa_concluida: 2-disambiguate
proximo_comando: /plan-atomize
status: em_andamento

## Resumo da sessão
[descreva em 2-3 linhas o que foi alterado]
```

Salve ambos os arquivos e informe ao usuário que a sessão pode ser encerrada.
