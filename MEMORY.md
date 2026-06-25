# Memória do Projeto

## Índice

- **Plano único e canônico: `PLAN.md` (raiz)** — segue apenas ele. Laudo `docs/AUDITORIA-EDITOR-LOTE-2026-06-15.md` = apenas referência detalhada de auditoria.
- Estado atual e próximos passos: `HANDOFF.md` + `docs/_canonico/02-CONTEXTO-FLOWNC.md`
- **Contrato visual (fonte única — 2026-06-24):** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — o mockup refinado e aprovado.
- **Design System e Tokens:** `docs/_canonico/03-DESIGN-SYSTEM.html` (verdade dos tokens) + `docs/_canonico/04-DESIGN-SYSTEM.md` (+ `docs/_canonico/05-MAPA-ELEMENTOS.md`).
- **Logomarca = ativo oficial (2026-06-21):** `docs/logo/` (`logo_flownc.png` 1200×186 · `.svg` · `.b64.txt` · `marca_velocidade.png` 3 barras · `flownc.ico` · `tokens.json` · `README.md`), derivado da arte `docs/logo/logo FlowNC.jpeg` por `flownc/tools/gera_brand.py`. Proibido recriar/redesenhar — copiar o ativo.
- **Documentação organizada por ciclo de vida (2026-06-25):** contratos protegidos na pasta numerada `docs/_canonico/`; vivos em `docs/operacional/` (HISTORICO-VERSOES) e na raiz (`PLAN.md`, `HANDOFF.md`, `CONTRIBUTING.md`); índice em `docs/README.md`.
- **Fase 2 de Padronização (2026-06-25):**
  - **C1 (`limpeza-rodape-lote`)**: Concluída e arquivada (botões inline no aviso órfão, removido CTA antigo).
  - **C2 (`biblioteca-codigos-e-blocos`)**: Concluída e arquivada (divisão simples/bloco na biblioteca, autocomplete QCompleter e salvamento rápido inline validado).
  - **C3 (`config-edicao-multitipo`)**: Concluída e arquivada (serialização dos 3 tipos de edições na config, migração leve do formato antigo/lista e integração no compositor/lote).

## Nota

O produto se chama FlowNC. A pasta de código é `flownc/`, rodando no venv recriado a partir de `requirements.lock`.
