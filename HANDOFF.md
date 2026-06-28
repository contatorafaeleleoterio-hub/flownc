# Handoff — FlowNC — 28/06/2026

Status: Sincronização docs↔app (HTML-como-UI) — Fases 1 e 2 concluídas; Fase 3 pendente

Feito nesta sessão:
- Limpeza: `RELATORIO_QA.md` + 4 changes OpenSpec abertas → `_descarte/` (nada apagado; `git mv`).
- Plano aprovado em `.claude/plans/agora-agora-o-glistening-rainbow.md` (docs + interações + estrutura).
- FASE 1 (docs espelham o app real): `07-ARQUITETURA` ganhou a seção **"Contrato da ponte"** (estado JSON + 17 métodos `@Slot`); `AGENTS/CLAUDE/06-PRD/08-DECISOES(#A1–A3)/09-GUIA/02-CONTEXTO/00-LEIA-ME/05-MAPA/README` agora dizem que a UI real é o HTML no QWebEngine (Qt = fallback `FLOWNC_WEB_UI=0`).
- FASE 2 (app): atalhos no HTML (Ctrl+B, Ctrl+1/2/3/0, Ctrl+F/S, Esc); bug fontes corrigido (`../flownc`→`../../flownc`, IBM Plex carrega); bug empacotamento corrigido (`web_shell.py` usa `sys._MEIPASS` + `FlowNC.spec` embala HTML/fontes/logo). 211 testes verdes, ruff+mypy limpos; removida linha morta em `qa_agent_test.py`.

Onde parou: app aberto para o Mestre validar a tela (fonte IBM Plex + atalhos) em desenvolvimento.
Próximo passo: colher a validação visual; depois FASE 3 (reorganizar docs — mover `docs/Protocolos/`→`docs/operacional/`, apagar `docs/assets/` vazia, reescrever `docs/README`; + propostas a confirmar). Gerar/testar o EXE fica para depois.
Blockers: nenhum.
Arquivos tocados: `docs/_canonico/{00,01,02,05,06,07,08,09}`, `docs/README.md`, `AGENTS.md`, `CLAUDE.md`, `flownc/ui/web_shell.py`, `flownc/FlowNC.spec`, `flownc/tests/qa_agent_test.py`; `_descarte/` (movidos).
Retomar com: "continuar"
