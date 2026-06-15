# Handoff — FlowNC — 2026-06-15

Status: Fase 1 (Renomear programa) concluída e aprovada + ajustes de UI + documentação sincronizada. 203 testes verdes, ruff+mypy limpos.

Feito nesta sessão:
- **Renomear programa** implementado de ponta a ponta (change `renomear-programa-lote` arquivada): core `rename_file.py` (2 fases, tudo-ou-nada), 3ª aba no compositor (auto-incremento/desmarcar), cartão + conflito de nome, varredura/conferência/publicação.
- **Botão "+ Adicionar programa"** em azul da marca (#2563EB) — exceção #13 (theme/qss/DECISOES).
- **Fix:** Editor ficava "preto" (CodeEditor sem fundo) → fundo branco explícito.
- **Documentação sincronizada ao sistema real** (sem backup, in-place, 3 abas, renomear, path `painel_final_aprovado.html`): GUIA-DE-USO (reescrito), README, CONTEXTO-IA, DECISOES, PRD, PRODUTO, CHANGELOG, PALETA, flownc-estado, docs/README, PLAN, RESPONSIVIDADE.

Onde parou: doc-sync técnico completo; tudo commitado.

Próximo passo: **Fase 2 — padronizar cartões e ações** (PLAN.md). E decidir o posicionamento comercial de MONETIZACAO/PAGINA-DE-VENDAS (ainda citam "backup/restaurar", que o app não faz).

Blockers: nenhum.

Arquivos tocados (código): theme.py, style.qss, program_list_v4.py, editor_panel.py (+ os do rename já commitados antes). Docs: ver acima.

Retomar com: "continuar"
