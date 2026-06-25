## Context

A tela de Lote do app (`flownc/ui/screens/lote_screen.py` + `compositor_v4.py` + `program_list_v4.py`) ainda usa o layout v4 (2 colunas, compositor central) e a paleta v4 antiga em `theme.py`. O mockup refinado `docs/operacional/refino-painel/mockup-refinado.html` (1546 linhas, tema claro operacional, todos os tokens do DS) é o contrato visual aprovado, detalhado no `HANDOFF-PAINEL-REFINADO.md`. O design system (`docs/_canonico/design-system.html`) prevalece sobre o mockup em qualquer conflito visual; o HANDOFF prevalece sobre o mockup em qualquer conflito de regra.

O app renderiza estilo via `theme.py` (constantes Python) → `render_qss()` → `style.qss` (1592 linhas, QSS do Qt). O mockup é HTML/CSS: a portabilidade é uma **tradução de CSS para QSS** (Qt não suporta todo CSS — sem `box-shadow` real em widgets arbitrários, sem `transition`, sem flex/grid puro; usar `QGraphicsDropShadowEffect`, layouts Qt, `setProperty` para variantes de estado).

## Goals / Non-Goals

**Goals:**
- Portar tokens, zonas, componentes, tabela, editor central, editor lateral, estados de feedback e zona de perigo do mockup refinado para o app, fiel pixel-a-pixel dentro do que o Qt permite.
- Manter o core 100% intocado (motor, gravação atômica, SHA-256, cadeia de edições, remover=vazio).
- Implementar **uma seção por vez, com gate de confirmação do Mestre** (regra do prompt), na ordem das 8 seções.

**Non-Goals:**
- Não alterar o core nem a lógica de domínio CNC.
- Não atualizar `design-system.html` nem `PAINEL-LOTE-WSD-v2.md` (pendências de espelho do HANDOFF §5 = follow-up separado).
- Não redesenhar as telas Editor completo, Códigos e Histórico (só o que o painel de Lote toca).
- Não recriar a logomarca (apontar para o ativo oficial).
- Não tocar `_descarte/` nem changes arquivadas.

## Decisions

**1. Ordem de implementação = as 8 seções do prompt, com gate por seção.** (1) Tokens → (2) Layout/zonas → (3) Componentes base → (4) Tabela de arquivos → (5) Editor central com abas → (6) Editor lateral → (7) Estados de feedback → (8) Zona de perigo. Cada seção termina com relatório + espera "pode seguir" (override do Mestre: pausar a cada finalização). *Alternativa rejeitada:* implementar tudo de uma vez — viola a regra de gate e dificulta revisão visual.

**2. Tradução CSS→QSS, não reimplementação livre.** Cada token CSS do `:root`/`[data-theme="claro"]` do mockup vira constante em `theme.py`; cada classe relevante vira regra QSS ou `setProperty`+seletor de atributo. Variantes de estado (`disabled`, `await-import`, `warn`, `applied`) usam `widget.setProperty("state", ...)` + `[state="..."]` no QSS, repolido com `unpolish/polish`. *Alternativa rejeitada:* QSS inline por widget — espalha estilo e quebra o contrato único.

**3. Sombras só via efeito neutro.** O HANDOFF removeu todas as sombras laranja; QSS não tem `box-shadow`. Usar `QGraphicsDropShadowEffect` neutro (equivalente a `--shadow`/`--shadow-2`) só em cartão flutuante, modal e painel deslizante. *Alternativa rejeitada:* bordas falsas — não reproduz elevação.

**4. Painel direito deslizante = overlay animado sobre o conteúdo.** `QWidget` posicionado absoluto sobre a área de Lote, largura `clamp(560px,50vw,980px)`, animação `QPropertyAnimation` (~150–200ms ease-out) + scrim semitransparente. Dois modos mutuamente exclusivos (Editar G-code / Importar) trocados por `QStackedWidget`. Reusa `editor_panel.py` para o modo G-code (realce de sintaxe por família). *Alternativa rejeitada:* `QDockWidget` — visual não bate com o mockup.

**5. Chips = widgets com colapso `+N`.** Cada chip é um `QFrame` com classe de operação (`sub/ins/ren/rem/warn`). Até 2 visíveis; ≥3 colapsa no primeiro + `+N`; **todo chip de conflito é sempre promovido a visível** com glifo ⚠ (HANDOFF §2.5, regra 7). Clique abre a gaveta inline (`exprow-expand`).

**6. Executar = única gravação, com progresso obrigatório.** Fluxo: `btn-exec` → `openConfirm()` (preview N·N·N) → modal de progresso (`#modal-progress`, "Gravando N de N", barra `--accent`) → relatório por programa → chips viram "aplicado". Conferir ≠ Publicar; conflitos âmbar não bloqueiam; só colisão de Renomear (`blocker-banner`) bloqueia. Reusa o motor do core para a gravação real.

**7. `btn-add` desabilitado sem seleção (inegociável).** Habilita só com ≥1 checkbox marcado; disabled mostra tooltip "Selecione ao menos um programa". Estado dirigido pelo modelo de seleção da tabela.

## Risks / Trade-offs

- **Qt não reproduz todo o CSS do mockup** (transitions, flex gap, alguns pseudo) → traduzir para layouts/animações Qt equivalentes; aceitar pequenas diferenças onde o DS permite, registrando como nota.
- **Regressão visual nas outras telas** ao mexer em `theme.py`/`style.qss` (tokens compartilhados) → portar tokens de forma aditiva/compatível e rodar smoke nas 4 telas antes de fechar cada seção.
- **Paleta antiga ainda referenciada em pontos do app** → mapear usos antes de trocar; manter nomes de constantes onde possível para não quebrar imports.
- **Animação do painel pesar em máquina fraca** → respeitar `prefers-reduced-motion` equivalente (animação curta, desligável) e manter duração ≤200ms.
- **Divergência mockup × DS** → em conflito visual o `design-system.html` vence; em conflito de regra o HANDOFF vence (ordem do prompt).

## Migration Plan

1. Implementar seção a seção (8 gates). Após cada seção: relatar + aguardar "pode seguir".
2. A cada seção, rodar smoke manual no venv `flownc/.venv` (PySide6 6.11.1) e `pytest` (core verde).
3. Rollback: cada seção é um commit isolado; reverter o commit da seção restaura o estado anterior sem afetar core.
4. Ao fechar todas as seções: registrar follow-up de espelho mockup↔DS (HANDOFF §5) e atualizar `HANDOFF.md`/`PLAN.md`.

## Open Questions

- O painel direito deslizante deve substituir o `editor_panel.py` atual no fluxo de Lote ou conviver com a tela Editor completa? (Decisão WSD: são lugares diferentes — Editar rápido no painel × Editor completo na tela; manter ambos.)
- Quanto da paleta antiga em `theme.py` é compartilhado com Códigos/Histórico/Editor — confirmar no início da Seção 1 para evitar regressão.
