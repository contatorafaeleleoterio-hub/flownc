# Handoff — FlowNC — 2026-06-14

Status: Fase 2 (port v4) — ajustes da tela Lote; 1 change implementada (falta arquivar) + 1 proposta.

Feito nesta sessão:
- Change `lote-compositor-edicoes-inline` IMPLEMENTADA (4 ajustes): aba "Trocar código" compacta;
  lista de programas da edição vira acordeão inline no cartão (sem popup); configurações salvas
  redesenhadas (config = 1 troca, carrega nos campos do compositor; QMenu legível, fim do fundo
  preto); balanceamento dos painéis. 186 testes verdes, ruff/mypy ok.
- Follow-up do balanceamento: o `stretch` não pegava porque os painéis eram `Preferred`; forcei
  `Expanding` nos dois e proporção 12/13 (≈48/52, divisor mais ao centro). Ver LESSONS 2026-06-14.
- Change `abrir-programas-filtro-todos` PROPOSTA (proposal+design+specs+tasks validados): diálogo
  "+ Adicionar programa(s)" deve abrir com "Todos os arquivos" como filtro padrão. NÃO implementada.

Onde parou: `lote-compositor-edicoes-inline` com 18/19 tarefas (falta smoke manual 6.3 + arquivar).

Próximo passo: (1) `openspec archive lote-compositor-edicoes-inline`; (2) `/opsx:apply abrir-programas-filtro-todos`.

Blockers: nenhum.

Arquivos tocados: flownc/ui/screens/lote_screen.py, components/{compositor_v4,program_list_v4}.py,
ui/style.qss, core/config_store.py, tests/test_ui_smoke.py; openspec/changes/{lote-compositor-edicoes-inline,
abrir-programas-filtro-todos}/*; LESSONS.md.

Retomar com: "continuar"
