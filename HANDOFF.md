# Handoff — FlowNC — 2026-06-13

Status: Fase 2 (port v4) — evolução da tela Lote concluída; 1 change aguardando arquivamento.

Feito nesta sessão:
- Pipeline de refino do PLAN.md finalizado (status: pronto).
- Implementadas e ARQUIVADAS 4 changes: `lote-edicoes-por-programa` (programas por edição,
  cartão com dropdowns inline + "N programas" com desfazer, conferência por escopo),
  `lote-configuracoes-salvas` (config_store, salvar/abrir na tela Lote, "Aplicar aos marcados",
  topo sem seletor), `backup-antes-de-executar` (backup saiu do topo → controle na tela Lote)
  e `marca-flow-no-rail` (ícone `flowmark` azul no topo do rail).
- Implementada a change `remover-backup` (reversão a pedido do Mestre): backup removido de ponta a
  ponta (Lote, Conferência, Publicação, Histórico) e do main_window; `PublicacaoEntrada` sem campo
  `backup`; gravação segue atômica + SHA-256. 186 testes verdes, ruff/mypy ok (6 erros pré-existentes).

Onde parou: `remover-backup` com 12/13 tarefas; falta só o smoke manual (6.3) e o arquivamento.

Próximo passo: confirmar o smoke da `remover-backup` e rodar `openspec archive remover-backup`.

Blockers: nenhum.

Arquivos tocados: flownc/ui/screens/lote_screen.py, main_window.py, components/{top_bar,rail,
program_list_v4,compositor_v4}.py, modals/{conferencia,publicacao}_modal.py, screens/historico_screen.py,
icons.py, theme.py, style.qss, app_paths.py, core/config_store.py, tests/test_ui_smoke.py.

Retomar com: "continuar"
