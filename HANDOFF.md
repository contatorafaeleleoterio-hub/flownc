# Handoff — FlowNC — 2026-06-27
Status: **Migração HTML-como-UI-real — Gates 0–4 e 6 completos; 5 entregue (indicativo); 7 falta só o corte do legado.** App roda por PADRÃO na Web UI real ligada ao backend.

Feito nesta sessão:
- Gate 1/2: prova técnica (contrato renderiza no `QWebEngineView`) + captura visual corrigida (janela visível + `loadFinished`).
- Gate 3: bridge completa `flownc/ui/web_bridge.py` (pickFolder/addPrograms/selectProgram/createEdit/removeEdit/removeProgramEdit/openEditor/saveEditor/runCheck/publish/undoLastSave/runVerify) — reusa backend testado; grava/renomeia de verdade.
- Gate 4: tela Lote inteira ligada no contrato HTML (abas, chips, seleção, conferir/publicar, editor lateral). Flag `FLOWNC_WEB_UI`.
- Gate 6: Verificador data-driven (`runVerify` + `renderVerify`). Editor 2D/Painel = stubs; Biblioteca/Histórico não existem no contrato.
- Gate 5: `flownc/tools/visual_check.py` (baseline/check, animações off). Pixel-exato instável (ver LESSONS) → ferramenta indicativa.
- Gate 7 (seguro): `main.py` agora abre Web UI por padrão (Qt só com `FLOWNC_WEB_UI=0`); docs canônicas atualizadas. Remoção do legado NÃO feita (aguarda conferência).
- 206 testes verdes; ruff/mypy verdes nos arquivos novos.

Onde parou: tudo implementado e verde; app abre na Web UI real.
Próximo passo: **conferência geral do Mestre** → depois (a) cortar legado Qt (Gate 7.7) e (b) trocar método de captura visual por determinístico.
Blockers: captura `view.grab()` do WebEngine é flaky (não trava pixel-a-pixel ainda).
Arquivos tocados: flownc/ui/web_bridge.py, web_shell.py, flownc/main.py, flownc/tools/visual_check.py, docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html, docs/_canonico/02-CONTEXTO-FLOWNC.md, openspec/changes/usar-html-contrato-como-ui-real/* (+ baseline/ e evidências).
Retomar com: "continuar"
