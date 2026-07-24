# Guia Rápido de Comandos — FlowNC

## Fluxo principal: algo novo para implementar

```
/opsx:propor  →  /opsx:aplicar  →  /opsx:arquivar
```

| Comando | Quando usar |
|---|---|
| `/opsx:propor` | Tem mockup aprovado, ideia ou feature nova? Use aqui primeiro. Gera proposta + design + lista de tarefas. |
| `/opsx:aplicar` | Já tem uma mudança proposta? Executa as tarefas uma por uma. |
| `/opsx:arquivar` | Terminou tudo? Fecha e arquiva a mudança. |
| `/opsx:explorar` | Quer pensar antes de decidir? Explora sem implementar nada. |

---

## Refinamento do PLAN.md (rodar em ordem)

> Use quando o `PLAN.md` precisa ser melhorado antes de mandar um agente executar.

```
/plan-disambiguate  →  /plan-atomize  →  /plan-resilience  →  /plan-validate
```

| Etapa | Comando | O que faz |
|---|---|---|
| 2/5 | `/plan-disambiguate` | Remove passos vagos e dependências implícitas |
| 3/5 | `/plan-atomize` | Quebra cada passo em uma ação só |
| 4/5 | `/plan-resilience` | Adiciona "o que fazer se falhar" |
| 5/5 | `/plan-validate` | Revisão final — plano pronto para execução |

---

## Comandos de sessão

| Comando | O que faz |
|---|---|
| `continuar` | Retoma de onde parou (lê CLAUDE.md + HANDOFF.md) |
| `encerrar sessão` | Salva HANDOFF.md + commit git |

---

## Arquivos importantes do projeto

| Arquivo | Para que serve |
|---|---|
| `PLAN.md` | Plano de execução atual |
| `HANDOFF.md` | Estado entre sessões — onde parou e próximo passo |
| `docs/CONTEXTO-IA.md` | Contexto central do produto (para qualquer IA) |
| `mockups/painel-final.v4.html` | Mockup aprovado (contrato visual) |
