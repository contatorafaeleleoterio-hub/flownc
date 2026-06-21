# ARQUITETURA — FlowNC (detalhes técnicos)

> Detalhe técnico de estrutura/pastas/módulos. Não é contexto de produto — o agente abre isto só quando a tarefa for sobre código/estrutura. Contexto do produto: `docs/_canonico/CONTEXTO-FLOWNC.md`.

## Estrutura de pastas
- `flownc/core/` — lógica estável:
  - `inplace_save.py` — gravação atômica + conferência dupla SHA-256, sem backup.
  - `matcher.py` — borda CNC (`M8` ≠ `M80`, `T1` ≠ `T1.0`).
  - `rename_file.py` — renomeação segura de arquivo (duas fases, p/ troca circular).
  - `library_store.py`, `settings_store.py`, `file_handler.py`.
  - `verifier.py` — motor de verificação (`MUST_NOT_EXIST` + scan).
- `flownc/ui/` — interface:
  - `main_window.py` — maestro: topo + rail + `QStackedWidget`.
  - `theme.py` + `style.qss` — paleta.
  - `icons.py` — ícones desenhados via QPainter.
  - `editor_panel.py` — motor de edição.
  - `lote_scan.py` — varredura em cadeia.
  - `components/`: `rail.py`, `top_bar.py`, `compositor_v4.py`, `program_list_v4.py`, `code_combo.py`.
  - `screens/`: `lote_screen.py`, `editor_screen.py`, `codigos_screen.py`, `historico_screen.py`.
  - `modals/`: `conferencia_modal.py`, `publicacao_modal.py`.
- `mockups/` — contratos visuais: `painel_final_aprovado.html` (contrato v4), `painel_redesign_lote.html`, `design-system.html`.
- `docs/` — documentação (contexto, guias, propostas).
- `openspec/` — fluxo spec-driven (propose → apply → archive).

## Stack
- Python 3.11+, PySide6 (Qt), desktop Windows + CLI auxiliar.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe` (onedir, portátil, offline).
- Fontes IBM Plex Sans/Mono embutidas localmente.
- Verificação: venv `flownc/.venv` (PySide6 6.11.1).
