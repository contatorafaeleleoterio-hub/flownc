# Estado FlowNC

## Atual

- Produto: FlowNC.
- Pasta de codigo: `flownc/`.
- Documentacao ativa: `docs/README.md` como entrada unica; **fonte de verdade: `docs/CONTEXTO-FLOWNC.md`**.
- Mockup v4 `mockups/painel_final_aprovado.html`: **aprovado** (contrato visual de telas e lógica).
- **Interface v4 portada e aprovada pelo Mestre** (rail + 4 telas, compositor com **3 abas**, conferência com números reais, publicação in-place com progresso).
- Editor integrado por arquivo: **implementado** (`core/inplace_save.py` + `ui/editor_panel.py`).
- **Renomear programa: implementado e aprovado (2026-06-15)** — `core/rename_file.py`; change OpenSpec `renomear-programa-lote` arquivada.
- Segurança: gravação **in-place, sem backup**, atômica + dupla SHA-256. Histórico é só registro.
- EXE portátil: gerado em `flownc/dist/FlowNC/FlowNC.exe`.
- Testes: `203 passed` (venv `flownc/.venv`, PySide6 6.11.1); mypy/ruff limpos.
- **Plano de execução vigente: `PLAN.md` (raiz).**
- **Design antigo: descartado.** Única referência válida para o app é o mockup v4.

## Proximo passo

Conforme `PLAN.md`: **Fase 2 — padronizar cartões e ações** (componente único de botão de ação,
cartões read-only, lista de Programas estilo Explorer), depois Fase 3 (logo/rail) e Fase 4
(verificação). A landing page (`site/`) segue o plano em `docs/PLANO-LANDING-PAGE.md`.

