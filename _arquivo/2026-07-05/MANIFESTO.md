# Arquivo morto — 2026-07-05

Material movido (não apagado) durante a Fase 3 (ITEM-02) do plano de auditoria/refatoração
(`docs/PLANEJAMENTO/PLANO-EXECUCAO-AUDITORIA-REFATORACAO.md`).

## visual_check.py
Script de trava visual automatizada (screenshot + diff de pixels) do painel HTML.
**Arquivado, não restaurado**, pelos motivos:
- Os caminhos internos (`BASELINE_DIR`, destino do screenshot) apontavam para
  `openspec/changes/usar-html-contrato-como-ui-real/`, pasta que não existe mais
  (change já arquivada) — o script já estava quebrado antes desta decisão.
- A documentação canônica já tinha duas afirmações contraditórias sobre ele:
  `docs/_canonico/02-CONTEXTO-FLOWNC.md` linha 206 dizia "trava visual automatizada:
  `python tools/visual_check.py check`" enquanto a linha 300 (mais recente, sessão 9)
  já registrava "removida ferramenta inexistente `visual_check.py`". A linha 206 foi
  corrigida nesta mesma mudança para apontar ao processo vigente.
- O processo real e vigente de verificação visual é manual:
  `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` (+ porteiro/pytest/`qa_agent_test.py`).
  Uma lição já registrada em `LESSONS.md` (2026-06-27) documenta que a captura de tela
  via `QWebEngineView.grab()` é inerentemente instável para gate pixel-exato ("trava
  visual = indicativa, não bloqueante") — reforça que restaurar reintroduziria uma
  abordagem já sabida como frágil, em vez do processo manual já em uso.

Não consultar nem reimplementar sem decisão nova do Mestre.
