# NOTAS-DS-ENTREGA — Componentes do Painel de Entrega Interativa v2

Registro dos componentes **novos** criados no canônico `docs/_canonico/11-ENTREGA-INTERATIVA.html` (v2, 2026-07-19) que **ainda não existem** no Design System (`03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md`). Mesmo fluxo do `docs/experimento-explorer/NOTAS-DS.md`: nada entra no DS antes da aprovação do Mestre (mockup/uso primeiro). Todos usam somente tokens existentes do DS.

## 🔶 Componentes candidatos ao DS

| # | Componente | Classe(s) | Base reaproveitada | Uso no painel |
|---|---|---|---|---|
| 1 | Slider (range) com valor ao vivo | `.rng-wrap`, `.rng`, `.rng-min/-max`, `.rng-val` | thumb em `--accent` (laranja = ação), pill `--accent-bg`/`--accent-bd` p/ o valor, foco `--ring` | decisões `controle:"grau"` (escala de opções, ex.: 32–48px) |
| 2 | Stat tile (indicador numérico) | `.stats`, `.stat`, `.stat-val`, `.stat-lbl`, `.stat-delta` (`.ok/.err/.neutro`) | cartão padrão + IBM Plex Mono no número; delta ▲▼ nas cores semânticas `--ok/--err` | bloco `metricas` |
| 3 | Gauge (anel de progresso) | `.gauge` | `conic-gradient` com `--ok/--warn/--err` por faixa (≥85 / ≥50 / <50 — mesma régua do validador de páginas); miolo `--surface` | bloco `metricas` com campo `gauge` |
| 4 | Comparador antes/depois | `.cmp` (+`.single`), `.cmp-cell`, `.cmp-tag` (`.antes/.depois`), `.cmp-miss`, `.cmp-cap`, `.lightbox` | tags nas cores semânticas (`--err-bg` antes / `--ok-bg` depois), lightbox com `--scrim` (igual `.fx-lightbox` do experimento Explorer) | bloco `comparacao` (entregas visuais/design) |
| 5 | Cartão de decisão | `.dec` (+`.answered`), `.dec-id`, `.dec-q`, `.dec-ctx`, `.dec-rec`, `.dec-obs`, `.dec-state` | reúsa `.toggle`/`.seg`/`.chk` do DS; borda vira `--ok-bd` quando respondida; recomendação em `--warn-bg` | bloco `decisoes` |
| 6 | Toggle tri-estado (neutro → sim/não) | `.toggle.neutral` (extensão do `.toggle` existente) | knob centralizado + opacidade = "sem resposta"; evita o falso "não" de um toggle desligado por padrão | decisões `controle:"sim_nao"` |
| 7 | Barra fixa de respostas | `.decbar`, `.decbar__count` | rodapé fixo `--surface` + `--border-strong` (anatomia da barra inferior do painel); CTA laranja `.btn--cta` | "Copiar respostas" / progresso "N de M" |
| 8 | Lista de plano com progresso | `.plan-list`, `.plan-it` (`.done/.now`), `.plan-n`, `.plan-model` | numeração em círculo `--zone`; feita = ✓ `--ok-bg` + riscado; atual = `--accent-bg` | bloco `plano` (regra global de acompanhamento) |

## Regras deste artefato

- O painel de entrega é **ferramenta interna** (Mestre + agentes), não UI do app — mas segue o DS por decisão do Mestre (2026-07-19) para manter uma linguagem visual única.
- Tema padrão **escuro** com alternador pro claro (tokens oficiais dos 2 temas do DS, decisão do Mestre 2026-07-19).
- Quando o Mestre aprovar o painel v2 em uso contínuo, os itens acima entram no `03`/`04-DESIGN-SYSTEM` numa sessão própria de catalogação (com gate).
