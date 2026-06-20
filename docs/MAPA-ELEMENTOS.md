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
> Todos com ícone (`.ic`) + rótulo, raio 8px, peso único.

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

### 13. Controles — seção "Controles"
✅ `.toggle` — liga/desliga: **desligado** / **ligado** `.on` (laranja, knob desliza). Knob `.knob` com contorno.
✅ `.seg` — segmentado: botões `.segb`, um **ativo** `.on` (laranja); **hover** nos inativos (`--sec-tint`).
✅ `.select` — seletor: caixa com rótulo + seta `.chev` (⌄).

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
✅ `.vrules` — regras: `.allow` (permitido só em criativos) e `.deny` (evitar mesmo aqui).

## Área "Marca & Favícon"
✅ `.logo` — wordmark: `Flow` (azul) + `NC` (laranja), itálico, + marca de velocidade `.speed` (3 linhas em gradiente). Versões: fundo escuro (preferencial), fundo claro, mono 1 cor.
✅ `.clear` — área de proteção / tamanho mínimo (respiro = altura da letra; mín. ≈ 110px).
✅ `.mcolor` — cores da marca (bolas + nome + hex): `#2E6BE6 · #5AA0FF · #E85D04 · #FF7A1E · #0A0E1A`.
✅ `.fav` / `.fmark` — favícon (só a marca de linhas azul): tamanhos 64 · 48 · 32 · 16.

---

# PARTE 2 — FALTA ADICIONAR AO HTML (⛔ referência, ainda não no contrato)
Itens úteis previstos no mapa que o contrato **ainda não tem**. Só entram no HTML por ordem do Mestre.

## Botões
⛔ Botão de perigo variante **texto-vermelho** (hoje só o sólido `.danger`).
⛔ **Botão-ícone** isolado (sem texto) + estados.
⛔ **CTA de 2 linhas** (título + subtítulo) — existe no app, não no contrato.
⛔ **Botão alternável** (toggle button) isolado.
⛔ **Botão dividido** (split: ação + caret).
⛔ **FAB / botão flutuante**.

## Campos e entrada
⛔ **Campo de busca** (lupa + limpar ✕).
⛔ **Área de texto multilinha** (textarea), inclusive mono.
⛔ **Campo numérico** (spinner +/−).
⛔ **Dropdown pesquisável** aberto (busca + lista filtrada + "nada encontrado") — existe no app, não no contrato.
⛔ **Combo editável** (digita ou escolhe; autocomplete).
⛔ **Date/time picker**.
⛔ **Slider / range**.

## Seleção e controles
⛔ **Radio** (opção única).
⛔ **Checkbox** isolado de formulário (hoje só a caixinha `.chk` de linha; falta o estado **indeterminado**).
⛔ **Chip removível** (tag com ✕).
⛔ **Chip selecionável** (filtro).

## Navegação e estrutura
⛔ **Gaveta retrátil** (drawer aberta/fechada + animação).
⛔ **Barra superior do app** (top bar do produto, com marca + ações).
⛔ **Abas** estilo aba com sublinhado (hoje só o segmentado `.seg`).
⛔ **Breadcrumb** (trilha).
⛔ **Paginação**.
⛔ **Menu de contexto / dropdown de menu** (item/hover/separador/perigo/atalho/submenu).
⛔ **Stepper sutil** (barra fina de etapas sem números — distinto da `.prog`).

## Listas, tabelas e cartões
⛔ **Tabela estilo Explorer** com larguras fixas + ordenação (seta no cabeçalho).
⛔ **Cartão genérico** com estados (selecionado / destacado "editando" / atenção / perigo).
⛔ **Cartão de resumo/registro** (índice + read-only + barra de ações + escopo).
⛔ **Avatar** com iniciais/imagem (hoje só a forma `.avatar` no rodapé do rail).

## Feedback e estados de tela
⛔ Barra de progresso **indeterminada**.
⛔ **Spinner / carregando** (pequeno e grande).
⛔ **Skeleton** (fora do escopo atual do DS — registrado).
⛔ **Toast** variantes atenção / erro / info (hoje só sucesso).
⛔ **Banner inline** (aviso fixo com ação).
⛔ **Tooltip** (ajuda curta + prévia multilinha).
⛔ **Modal / diálogo** (overlay + cabeçalho + corpo + rodapé) — fora do escopo atual do DS.
⛔ **Popover**.
⛔ **Estado vazio** (ícone + título + apoio + CTA).
⛔ **Estado de erro de tela**.
⛔ **Drop zone** (arrastar e soltar: repouso/arrasto/soltando).

## Editor / código
⛔ **Editor monoespaçado** com numeração (gutter) + linha atual.
⛔ **Realce de ocorrência** (comum / atual).
⛔ **Faixa de arquivos** lateral (item repouso/hover/ativo).
⛔ **Bloco de código inline** demonstrado (token `--code-bg` já existe).

## Utilitários visuais
⛔ **Scrollbar** estilizada (claro/escuro).
⛔ **Divisória / splitter** móvel (alça arrastável + foco).
⛔ **Separador** (régua fina) como componente.
⛔ **Overlay / scrim** demonstrado (token `--scrim` já existe).

## Sistema de ícones
⛔ **Sistema de ícones unificado** — o HTML hoje usa glifos soltos (▶ + ✓ ⌄ ⚠ ▤ ◎ ⚡). Falta catalogar um conjunto único (tamanhos 16/20/24, cor por contexto) e o mapa ícone→significado. (No app já existem desenhados via QPainter: grade, lápis, etiqueta, relógio, duas-folhas, pasta, caret, ponto, marca-flow, atenção, lixeira.)

## Acessibilidade (regra transversal)
⛔ **Foco de teclado visível** em TODOS os interativos (hoje só demonstrado no `.focusring` dos botões; falta em campos, abas, caixinhas, chips, linhas, itens de menu).
⛔ **Área de clique mínima ≥ 24px** em botões-ícone, caixinhas e chips.
⛔ Confirmar **estado nunca só por cor** em todos os itens (erro/sucesso com ícone ou nota).
