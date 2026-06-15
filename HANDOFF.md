# Handoff — FlowNC — 2026-06-15

Status: Fase 1 (Renomear programa) CONCLUÍDA e arquivada. 203 testes verdes, ruff+mypy limpos, smoke GUI aprovado.

Feito nesta sessão:
- **Renomear programa** implementado de ponta a ponta (change `renomear-programa-lote`, 20/20 tasks):
  - Core `flownc/core/rename_file.py`: `renomear_arquivo` + `renomear_em_duas_fases` (tudo-ou-nada: valida o lote inteiro antes de mover; suporta troca circular; nunca deixa `.tmp` órfão).
  - `Edicao` ganhou `tipo="rename"` + `novo_nome`; 3ª aba "✎ Renomear programa" no compositor (prefixo, "começar em Nº", auto-incremento, auto-desmarcar, valida 1 marcado + nome).
  - LoteScreen: cartão "atual → novo.ext" (sem duplicar/escopo), conflito de nome repetido (âmbar + chip). `marcar_apenas()` no ProgramListV4.
  - Varredura ignora rename no texto + tracking (duplicado/colisão); Conferência mostra "N serão renomeados" e bloqueia com conflito; Publicação renomeia em 2 fases e conta no resumo+Histórico.
- Change arquivada como `2026-06-15-renomear-programa-lote`.

Onde parou: Fase 1 fechada.

Próximo passo: **Fase 2 — padronizar cartões/ações no app** (ver `PLAN.md`). Depois Fase 3 (logo/rail), Fase 4 (verificação), Fase 5 (docs).

Blockers: nenhum.

Arquivos tocados: core/rename_file.py, ui/components/compositor_v4.py, ui/components/program_list_v4.py, ui/screens/lote_screen.py, ui/screens/historico_screen.py, ui/lote_scan.py, ui/modals/{conferencia,publicacao}_modal.py, tests/{test_rename_file,test_lote_scan,test_ui_smoke}.py.

Retomar com: "continuar"
