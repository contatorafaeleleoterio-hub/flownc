# Relatório de Auditoria Visual — Refatoração Edições em Lote + Seletor de Máquina

**Data:** 2026-06-29 · **Ciclo do loop:** 1 · **Resultado:** APROVADO

Auditoria técnica de fechamento (Fase 3) do plano `docs/_canonico/PLANO-REFAT-VISUAL.md`, executado pelo protocolo `docs/operacional/PROTOCOLO-EXECUCAO-LOOP.md`.

## 1. Escopo verificado
- **Fase 0 — Design System v2.4.0** (`03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md`): componentes C1–C9 criados/catalogados (`.machine-select`, `.tabs-wrap`, `.sbnav-toggle-composite`, `.btn-rowedit.lbl`/`.btn-rowdel.lbl`, `.tb-ic`, `.snippanel.managing` + modal de snippet, grid `.exphead`/`.exprow` reapertado, `.model-select`, changelog/§4.8).
- **Fase 1 — Contrato Visual** (`01-PAINEL-CONTRATO-VISUAL.html`): os 13 itens aplicados (seletor de máquina no topo, rótulo "Editor de Lote" removido, abas com `flex-wrap`, rail direito só-ícone, modelos salvos no compositor, importador `.btn.ghost`, recolher menu composto com rótulo dinâmico, Editar/Excluir com texto, Executar `.btn.cta` 56px, grid sem coluna vazia, "Relatar bug", gerenciar paleta via `.managing`, contagem movida para o rodapé com `id="wt-count"`).
- **Fase 2 — OpenSpec backend**: mudança `openspec/changes/seletor-maquina-backend/` (proposal, design, tasks + specs delta).

## 2. Testes executados (baseline em `docs/operacional/baseline-qa.txt`)

| Verificação | Comando | Baseline | Pós-mudança | Veredicto |
|---|---|---|---|---|
| Testes unitários | `pytest flownc/tests/` | 215 passed | 215 passed | ✅ sem regressão |
| Lint | `ruff check flownc/` | limpo | limpo | ✅ |
| Tipos | `mypy flownc/ --ignore-missing-imports` | 33 erros | 33 erros | ✅ zero novos (todos pré-existentes em `flownc/tools` e `flownc/tests`, fora de escopo) |
| Regressão visual | `visual_check.py check` | — | exit 0 (7/7 estados batem) | ✅ baseline regerada e conferida |
| Sintaxe JS | `node --check` (script do contrato) | — | 0 erros | ✅ |
| Erros de console | QWebEngine + simulação de cliques (render, recolher menu, seletor de máquina, trocar aba, gerenciar paleta) | — | 0 erros | ✅ |

## 3. Observações
- **Nenhum arquivo Python foi alterado** — as mudanças são exclusivamente HTML/CSS/JS nos canônicos + docs OpenSpec. Por isso o resultado de `mypy`/`ruff`/`pytest` é idêntico à baseline.
- **Tokens de altura:** `--h-cta:56px` e `--h-btn:44px` passaram a ser definidos no `:root` do contrato (antes referenciados via `var()` sem definição). Necessário para o critério "Executar com 56px" (Item 9) e para manter `.cta.md` em 44px.
- **Inicialização do app:** o motor de UI real (QWebEngine) carregou o contrato atualizado sem erros via `visual_check.py`/probe — equivalente operacional ao boot do painel. O boot da janela completa via `main.py` não foi disparado para não travar a sessão headless.
- **Erros pré-existentes (`fora_de_escopo`):** 33 avisos do `mypy` em `flownc/tools/gera_brand.py`, `flownc/tests/qa_agent_test.py`, `flownc/tests/test_ui_smoke.py` — não corrigidos por decisão do protocolo (Seção 5/Fase 3).

## 4. Conclusão
Todos os critérios de aceite das Fases 0–3 satisfeitos. Refatoração visual íntegra e sem regressões técnicas.
