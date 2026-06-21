# CONTRIBUTING — FlowNC (como rodar e testar)

> Comandos de desenvolvimento/teste. Contexto do produto: `docs/CONTEXTO-FLOWNC.md`. Detalhe técnico de estrutura: `docs/ARQUITETURA.md`.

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

## Protocolo de sessão
- Início ("continuar"): ler `docs/CONTEXTO-FLOWNC.md` + `HANDOFF.md`, resumir em ≤3 linhas (onde parou + próximo passo), executar.
- Fim ("encerrar sessão"): atualizar `HANDOFF.md`, consolidar o duradouro em `docs/CONTEXTO-FLOWNC.md`, registrar lição em `LESSONS.md` se houver, `git add` + `commit` (sem push salvo pedido).
