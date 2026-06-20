# MAPA DE ELEMENTOS — FlowNC

**Versão: 2.0.0** · Atualizado: 2026-06-20
> **Fonte única da verdade = `mockups/design-system.html`.** Este mapa é o **espelho** do HTML: a Parte 1 lista, na ordem em que aparecem no HTML, todos os elementos que **já existem** no contrato, descritos exatamente como estão (classe + estados reais do CSS). A Parte 2 lista os elementos que **faltam adicionar** ao HTML (registrados como referência, ainda não construídos no contrato).
>
> Regra: **o HTML não é alterado a não ser por ordem do Mestre.** Quando o HTML mudar, este mapa é reconciliado de novo a partir dele.

Legenda: ✅ **no HTML** (existe no contrato) · ⛔ **falta adicionar** (no mapa, ainda não no HTML).

---

# PARTE 1 — ITENS PRESENTES NO HTML (✅ fonte da verdade)
Ordem = a mesma do `design-system.html`.

## Área "App" (claro/escuro, via `data-theme`)

### 1. Cores — `.swatch` (seção "Cores")
✅ Amostra de cor clicável: bloco `.chip` (56px) + `.meta` (nome `.name` + hex `.hex` em mono). Estados: **hover** (`border-strong` + sobe 1px), **copiado** (`.copied` → selo "copiado ✓" laranja), **falha ao copiar** (`.copyfail` → selo "copie manual" vermelho). HEX lido do valor computado, atualiza ao trocar de tema.

### 2. Feedback rápido — `.pill` (dentro da seção Cores)
✅ Pílula de status: variantes `.ok` (✓ Sucesso), `.warn` (⚠ Atenção), `.err` (✕ Perigo), `.acc` (● Ação). Borda + fundo + cor do trio semântico.

### 3. Fundações — espaçamento (`.scaleitem`)
✅ Escala de espaçamento em quadrados: `4 · 8 · 12 · 16 · 24 · 32 · 48 · 64` (caixa laranja `.box` + rótulo).

### 4. Fundações — raio de canto (`.raditem`)
✅ Amostras de raio: `2·xs · 4·sm · 8·md · 14·lg · pill`.

### 5. Fundações — elevação (`.elevitem`)
✅ Três níveis: `0·plano` (só borda) · `1·cartão flutuante` (`--shadow`) · `2·modal/menu` (`--shadow-2`).

### 6. Tipografia — `.typerow`
✅ Linhas de amostra: display (mono 24) · heading (700/16) · body (400/14) · ui (600/13) · caption (600/12) · label (700/10 uppercase) · mono (600/14 em `--code-bg`).

### 7. Botões — seção "Botões · formas e estados"
✅ `.btn.cta` — ação principal (laranja, `--on-accent`, 56px); estados **hover** (`--accent-hv`), **active** (`--accent-ac`).
✅ `.btn.sec` — secundário sólido (slate); **hover** (`--sec-hv`).
✅ `.btn.ghost` — fantasma/contorno (transparente, borda `border-strong`, 34px); **hover** (`--sec-tint`).
✅ `.btn.danger` — destrutivo (sólido `--err`, `--on-err`).
✅ `.btn.disabled` — desabilitado (`--sec-tint`, `--tx-3`, cursor bloqueado).
✅ `.btn.focusring` — estado **foco de teclado** (anel azul `--ring`).
> No contrato, só **CTA** (▶) e **Fantasma** (+) levam ícone (`.ic`); secundário/destrutivo/desabilitado/foco usam a altura padrão 44px (`--h-btn`), CTA = 56px (`--h-cta`), fantasma = 34px (`--h-ghost`). Raio 8px, peso único.

### 7B. Botões — variantes adicionais
✅ `.btn.danger-text` — perigo leve (transparente, texto/borda `--err`); **hover** preenche `--err-bg`.
✅ `.btn.iconly` — botão-ícone isolado (quadrado 44px, só `.ic`, sem rótulo); **hover** `--sec-tint`, **foco** `.foc` (anel `--ring` + borda `--sec`).
✅ `.btn.tgl` — alternável (toggle button): repouso (superfície) / **ligado** `.on` (laranja + `--on-accent`).
✅ `.split` — botão dividido: ação `.btn.sec` + caret `.btn.sec` (com `.ic` ⌄); divisória `--sec-hv`, cantos só nas pontas.
✅ `.fab` — botão flutuante circular (56px, `--accent`, `--shadow-2`); **hover** `--accent-hv`.
✅ `.cta.two` — CTA de 2 linhas: ícone + `.col` (`.t1` título 15 / `.t2` subtítulo 12), altura automática.

### 8. Menu (rail) — `.rail` / `.navitem`
✅ Trilho lateral: grupo `.grp` (rótulo uppercase), item `.navitem` com `.dot`; estados **repouso**, **hover** (`--sec-tint`), **ativo** `.active` (preenchido laranja + `--on-accent`), **"em breve"** `.soon` (opacidade .5). Rodapé `.railfoot` (avatar `.avatar` + `.l1`/`.l2`).

### 9. Indicadores — `.tile`
✅ Cartão-indicador: rótulo `.lbl` (uppercase) + valor `.val` (mono 22).

### 10. Lista — `.list` / `.lrow`
✅ Cabeçalho `.lhead` + linhas `.lrow` em grid (22px / 1fr / 70px / 80px). Estados: **hover** (`--sec-tint`). Caixinha `.chk` (desmarcada) / `.chk.on` (marcada, laranja + ✓). Id em mono `.id`; métrica `.m` (mono, à direita).

### 11. Seção recolhível — `.acc`
✅ Acordeão: cabeçalho `.acc-h` com seta `.chev` (⌄). Campo "de → para" `.field`: input `.inp` → seta `.arrow` (→) → input `.inp`. **Campos com largura padrão 190px, não esticam.**

### 12. Campos de formulário — `.fld` / `.fin`
✅ Campo (altura 40px). Estados: **padrão**, **foco** `.foc` (borda `--sec` + anel), **erro** `.err` (borda `--err` + nota `.fnote.err`), **sucesso** `.ok` (borda `--ok` + nota `.fnote.ok`), **desabilitado** `.dis`, **com unidade** (sufixo `.unit`).

### 12B. Campos — busca, número e seleção pesquisável
✅ `.search` — campo de busca (lupa `.mag` + `.ph` placeholder / `.val` valor + `.clr` ✕); **foco** `.foc` (anel `--ring`).
✅ `.findbar` — barra de busca/substituição do Editor: `.search` + contador `.count` (n/N mono) + setas `.btn.iconly` (‹ ›) + `.findsep` + "Substituir"/"Substituir todos".
✅ `.spin` — campo numérico: valor `.num` (mono) + `.steps` (▲/▼ empilhados).
✅ `.combo` — dropdown pesquisável/combo editável (aberto): `.combo-search` + `.combo-list` (`.combo-opt`, selecionado `.on` em `--accent-bg`) + `.combo-empty` ("nada encontrado" + salvar na biblioteca).

### 13. Controles — seção "Controles"
✅ `.toggle` — liga/desliga: **desligado** / **ligado** `.on` (laranja, knob desliza). Knob `.knob` com contorno.
✅ `.seg` — segmentado: botões `.segb`, um **ativo** `.on` (laranja); **hover** nos inativos (`--sec-tint`).
✅ `.select` — seletor: caixa com rótulo + seta `.chev` (⌄).

### 13B. Seleção — radio, checkbox, chip removível
✅ `.radio` — escolha única: `.rdot` (círculo); **selecionado** `.on` (ponto `--accent`), **hover** (borda `--sec`), **foco** `.foc`, **desabilitado** `.dis`.
✅ `.cbox` — checkbox de formulário (com rótulo): `.cmk` (caixa); **marcado** `.on` (laranja + ✓ `--on-accent`), **foco** `.foc`, **desabilitado** `.dis`. Distinto da caixinha `.chk` de linha pelo rótulo ao lado.
✅ `.rmchip` — chip removível (tag): código em mono + `.rx` (✕, fica `--err` no hover). Usado p/ códigos a verificar (C5).
> **Divergência app↔DS (dívida):** no app o radio marcado é slate (`COLOR_INTERACTIVE`) e o checkbox marcado é verde (`COLOR_SUCCESS`); no DS ambos foram unificados em laranja (regra "laranja = seleção/ação"). **Decisão (2026-06-20):** DS mantém laranja; app = dívida de sincronia a quitar futuramente.

### 13C. Navegação (bloco 4)
✅ `.drw` — gaveta retrátil: estado **aberto** (`.open`, 192px, itens com rótulo, toggle ‹) e **fechado** (`.closed`, 52px, ícones centrados com `title` tooltip, toggle ›). `.drw-item` (repouso / **hover** `--sec-tint` / **ativo** `.active` laranja / **em breve** `.soon` opac.5). `.drw-grp` (rótulo uppercase, oculto no fechado). `.dlbl` (texto do item, oculto no fechado). `.drw-foot` (avatar + nome/subtítulo; só avatar no fechado).
✅ `.topbar` — barra superior do produto: marca `.tbrand` (`<b>Flow</b><i>NC</i>`, azul+laranja, itálico) + caminho de arquivo `.tfile` com separador `.tsep` + ações `.tactions` (flush à direita). Altura 48px, fundo `--surface`.
✅ `.tabs` + `.tab` — abas com sublinhado: **ativa** `.on` (`border-bottom:2px --accent`, `margin-bottom:-2px` cobre trilho do container) / **hover** (`--sec-tint`) / **desabilitada** `.dis` (cor `--tx-3`, cursor bloqueado). Painel `.tabpanel` (fundo `--surface-2`, sem borda superior).
✅ `.ctx` + `.ctx-item` — menu de contexto flutuante: ícone `.ctx-ic` + rótulo + atalho `.ctx-short` (flush à direita, mono); **hover** (`--sec-tint`); **destrutivo** `.danger` (texto + ícone `--err`, hover `--err-bg`); **desabilitado** `.dis`. Separador `.ctx-sep` (linha 1px `--border`). Sombra nível 2 (`--shadow-2`).

### 14. Etiquetas / progresso / avisos
✅ `.badge` — etiqueta-pílula: neutro + `.ok` / `.warn` / `.err`.
✅ `.prog` — barra de progresso (trilho `--sec-tint` + preenchimento `--accent`, largura %).
✅ `.toast` — notificação: ícone `.ic` (círculo) + `.tt1` (título) + `.tt2` (apoio), borda-esquerda colorida (sucesso). Usa `--shadow`.

### 15. O que NÃO usar — `.dont`
✅ Grade de proibições `.x` (borda/fundo de erro + destaque `<b>` vermelho): sem roxo/múltiplas cores de ação, sem gradiente/glow, sem sombra pesada/neon, sem emoji decorativo, sem raio inconsistente, sem brilho 3D no app.

## Área "Vendas & Criativos"
✅ `.vkicker` — kicker (rótulo uppercase laranja-claro).
✅ `.vh1` — título display gigante (clamp 40–76px), com trecho `.or` em laranja.
✅ `.vsub` — subtítulo de apoio.
✅ `.vcta` — botão de campanha (laranja, sombra forte, seta →).
✅ `.vfeat` — cartão de benefício: ícone `.fi` (em caixa) + `h3` + `p`; fundo translúcido.
✅ `.vscale` — escala tipográfica display (64 / 40 / 22).
✅ `.vrules` — regras (grid 2 colunas): cartão `.vrule.allow` (permitido só em criativos) e `.vrule.deny` (evitar mesmo aqui).

## Área "Marca & Favícon"
✅ `.logo` — wordmark: `Flow` (azul) + `NC` (laranja), itálico, + marca de velocidade `.speed` (3 linhas em gradiente). Versões: fundo escuro (preferencial), fundo claro, mono 1 cor.
✅ `.clear` — área de proteção / tamanho mínimo (respiro = altura da letra; mín. ≈ 110px).
✅ `.mcolor` — cores da marca (bolas + nome + hex): `#2E6BE6 · #5AA0FF · #E85D04 · #FF7A1E · #0A0E1A`.
✅ `.fav` / `.fmark` — favícon (só a marca de linhas azul): tamanhos 64 · 48 · 32 · 16.

---

# PARTE 2 — FALTA ADICIONAR AO HTML (⛔ referência, ainda não no contrato)
Itens **validados contra o app real** (`flownc/ui/` + `flownc/core/` + `PLAN.md`, em 2026-06-20): ficam aqui só os que o FlowNC realmente usa ou vai usar (changes C1–C8). O que o sistema não usa foi movido para **"Avaliado e descartado"** no fim. Só entram no HTML por ordem do Mestre.

## Listas, tabelas e cartões
⛔ **Tabela estilo Explorer** (larguras fixas; nome + data + tamanho) — `program_list_v4.py` + relatório código × programa.
⛔ **Cartão genérico** com estados (normal / "editando" âmbar / atenção / perigo) — cartões de edição do Lote.
⛔ **Cartão de resumo/registro** (índice + read-only + barra de ações + escopo) — resumo das edições montadas.

## Feedback e estados de tela
⛔ **Toast** variantes atenção / erro / info (hoje só sucesso).
⛔ **Banner inline** (aviso fixo com ação) — aviso de edição órfã com 2 botões (C1).
⛔ **Tooltip** (ajuda curta + prévia multilinha) — 25+ usos no app.
⛔ **Modal / diálogo** (overlay + cabeçalho + corpo + rodapé) — Conferência, Publicação, Inserir bloco, Adicionar código.
⛔ **Estado vazio** (ícone + título + apoio + CTA) — lista/biblioteca sem itens.
⛔ **Drop zone** (arrastar e soltar: repouso / arrasto / soltando) — `setAcceptDrops` na lista de programas.

## Editor / código
⛔ **Editor monoespaçado** com numeração (gutter) + linha atual — `editor_panel.py`.
⛔ **Realce de ocorrência** (comum / atual) — `OccurrenceHighlighter` (C7).
⛔ **Faixa de arquivos** lateral (item repouso / hover / ativo) — navegação entre programas no Editor.

## Utilitários visuais
⛔ **Separador** (régua fina) como componente — divisória 1px do acordeão (C1.5).
⛔ **Overlay / scrim** demonstrado (token `--scrim` já existe) — fundo dos modais bloqueantes.

## Sistema de ícones
⛔ **Sistema de ícones unificado** — catalogar o conjunto do `icons.py` (grade, lápis, etiqueta, relógio, duas-folhas, pasta, caret, ponto, marca-flow, atenção, lixeira) com tamanhos 16/20/24 e o mapa ícone→significado. Hoje o HTML usa glifos soltos (▶ ✓ ⌄ ⚠ ▤ ◎ ⚡).

## Acessibilidade (regra transversal)
⛔ **Foco de teclado visível** em TODOS os interativos (hoje só no `.focusring` / `.iconly.foc`; falta em campos, abas, caixinhas, chips, linhas, itens de menu).
⛔ **Área de clique mínima ≥ 24px** em botões-ícone, caixinhas e chips.
⛔ Confirmar **estado nunca só por cor** em todos os itens (erro/sucesso com ícone ou nota).

---

## Avaliado e descartado (NÃO entra no HTML)
Itens que o mapa previa mas o FlowNC **não usa** nem estão no `PLAN.md`. Ficam registrados só para não serem readicionados sem necessidade (validado contra o código em 2026-06-20):
- **Área de texto multilinha (textarea)** — coberta pelo *Editor monoespaçado*.
- **Date/time picker** · **Slider / range** — zero uso no código.
- **Checkbox indeterminado** — o app não usa tristate (`setTristate`).
- **Chip selecionável (filtro)** — só o removível é usado (Verificação).
- **Breadcrumb** · **Paginação** — navegação é por telas fixas + scroll; sem hierarquia nem páginas.
- **Stepper sutil** — o fluxo Conferir→Publicar é por modais, sem etapas numeradas.
- **Avatar com iniciais/imagem** — a forma simples `.avatar` do rail basta.
- **Barra de progresso indeterminada** · **Spinner / carregando** — a publicação usa `QProgressBar` determinada (%).
- **Skeleton** — sem carregamento assíncrono que justifique (havia sido pedido incluir; removido por não ter uso real — reponho como referência se quiser).
- **Popover** — coberto por *Tooltip* + *Menu de contexto*.
- **Estado de erro de tela** — erros aparecem via *Toast/Modal*, não em tela dedicada.
- **Bloco de código inline** — já demonstrado na seção *Tipografia* (mono em `--code-bg`).
- **Scrollbar estilizada** — o QSS não customiza scrollbar hoje.
- **Divisória / splitter móvel** — não está no `PLAN.md` (vem da proposta de redesign do Lote, ainda não incorporada); o *Separador* fixo cobre o uso atual.
