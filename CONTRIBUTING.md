# CONTRIBUTING — FlowNC (como rodar e testar)

> Comandos de desenvolvimento/teste. Contexto do produto: `docs/_canonico/02-CONTEXTO-FLOWNC.md`. Detalhe técnico de estrutura: `docs/_canonico/07-ARQUITETURA.md`.

## Ambiente
- venv do projeto: `flownc/.venv` (PySide6 6.11.1).

## Comandos de teste (PowerShell, a partir da raiz)
```powershell
flownc\.venv\Scripts\python.exe -m pytest flownc/tests/
flownc\.venv\Scripts\python.exe -m mypy flownc/ --ignore-missing-imports
flownc\.venv\Scripts\python.exe -m ruff check flownc/
```
Regra: testes **verdes**, zero regressões, mypy e ruff limpos antes de fechar uma tarefa.

## Build do EXE
- PyInstaller via `flownc/FlowNC.spec` → `flownc/dist/FlowNC/FlowNC.exe` (onedir, portátil, offline).

## Mudança de UI — ciclo obrigatório (fonte única)
Toda alteração de interface segue a ordem **mockup → design-system → doc canônico → app**. O contrato é `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (refinado aprovado 24/06/2026); os tokens vêm de `docs/_canonico/03-DESIGN-SYSTEM.html`, alinhado a ele. Checklist antes de fechar:
1. O arquivo certo foi tocado? (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — não outro HTML).
2. O token/componente novo está no design system?
3. O contexto canônico (`02-CONTEXTO-FLOWNC.md`) reflete a mudança?
4. Não sobrou referência a mockup antigo (sem banner de histórico)?
5. O bloco de fonte única continua presente nos contratos?

## Protocolo de sessão
- Início ("continuar"): ler `docs/_canonico/02-CONTEXTO-FLOWNC.md` + `HANDOFF.md`, resumir em ≤3 linhas (onde parou + próximo passo), executar.
- Fim ("encerrar sessão"): atualizar `HANDOFF.md`, consolidar o duradouro em `docs/_canonico/02-CONTEXTO-FLOWNC.md`, registrar lição em `LESSONS.md` se houver, `git add` + `commit` (sem push salvo pedido).
