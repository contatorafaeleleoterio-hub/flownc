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

## Mudança de UI — ciclo obrigatório (fonte única)
Toda alteração de interface segue a ordem **mockup → design-system → doc canônico → app**. O contrato é `mockups/FlowNC_painel_final_aprovado.html` (refinado aprovado 24/06/2026); os tokens vêm de `docs/_canonico/design-system.html`, alinhado a ele. Checklist antes de fechar:
1. O arquivo certo foi tocado? (`mockups/FlowNC_painel_final_aprovado.html` — não outro HTML).
2. O token/componente novo está no design system?
3. O doc canônico (`PAINEL-LOTE-WSD-v2.md`) espelha a mudança?
4. Não sobrou referência a mockup antigo (sem banner de histórico)?
5. O bloco de fonte única continua presente nos contratos?

## Protocolo de sessão
- Início ("continuar"): ler `docs/CONTEXTO-FLOWNC.md` + `HANDOFF.md`, resumir em ≤3 linhas (onde parou + próximo passo), executar.
- Fim ("encerrar sessão"): atualizar `HANDOFF.md`, consolidar o duradouro em `docs/CONTEXTO-FLOWNC.md`, registrar lição em `LESSONS.md` se houver, `git add` + `commit` (sem push salvo pedido).
