# Arquivo — MVP Painel Explorer Otimizado (plano abortado)

Status: **ABORTADO até segunda ordem** (decisão do Mestre, 2026-07-28). Fora da `docs/planos/FILA.md` e de qualquer sequência ativa — não mencionar em documentos de leitura inicial (`CLAUDE.md`, `PLAN.md`, `HANDOFF.md`, `FILA.md`) enquanto não houver nova ordem para retomar.

Plano original: `docs/experimento-explorer/Painel_interativo_explorer/05-PLANO-DE-EXECUCAO-MVP.md` (15 etapas, refinado disambiguate→atomize→resilience→validate em 25/07/2026).

## Execução registrada
- **Etapa 1** (2026-07-26) — cópia isolada criada em `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html`. Original `01-MOCKUP-EXPLORER.html` intocado.
- **Etapa 2** (2026-07-26) — poda de escopo concluída (6.678 → ~5.400 linhas): removidos seletor de máquina, calculadora, Tabelas & Parâmetros, carrinho multi-pasta/popover, favoritos, recentes, importador "Trocar pasta…", `side-panel` legado, compositor "Por código" e modais órfãos. `.fx-context` e hint do Setup preservados (2.1); trilho com 2 gavetas e contador simples (2.2).
- **Fila de especialistas** — 5 agentes gravados em `.claude/agents/` (`arquiteto-docs`, `po-mvp`, `designer-fluxo`, `arquiteto-software` dormente, `auditor-cetico`) para uma frente de "redesenhar do zero" que **não chegou a rodar** (abortada por falta de tempo do Mestre antes mesmo de iniciar).
- Etapas 3–15 **não executadas**. Funções auxiliares (`fxScanCodesHTML`, `fxCheckWCS`, `fxCheckTools`, `countPlanned`, `setReportMode`, `fxEditorUndo`) já existiam no mockup-base e sobreviveram à poda — se este plano for retomado no futuro, conferir se ainda cobrem as etapas 3, 4, 4.1, 5, 6, 6.1 e 8 antes de assumir que faltam construir.

## Arquivos deixados como estão (não revertidos)
- `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html` — mockup podado, etapas 1–2 aplicadas.
- `.claude/agents/arquiteto-docs.md`, `po-mvp.md`, `designer-fluxo.md`, `arquiteto-software.md`, `auditor-cetico.md`.
- `docs/experimento-explorer/Painel_interativo_explorer/05-PLANO-DE-EXECUCAO-MVP.md` — plano refinado, `status: pronto`, intacto para retomar.

## Retomar
Sem prazo definido. Quando o Mestre der nova ordem: reativar em `FILA.md`, remover este arquivo de `abortados/` (mover de volta) e continuar da etapa 3.
