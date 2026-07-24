# NOTAS-DS — Experimento Explorador + Área de Trabalho

Registro dos componentes/padrões **novos** criados neste mockup que ainda não existem no Design System canônico (`03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md`). Nada daqui entra no DS antes da aprovação do Mestre (fluxo mockup-primeiro).

## Componentes novos a catalogar (preencher durante a execução)

| # | Componente | Classe(s) | Base reaproveitada | Etapa |
|---|---|---|---|---|
| 1 | Navegação do Explorador (coluna esquerda: Favoritos/Recentes/árvore) | `.fx-nav`, `.fx-nav-sec`, `.fx-nav-hd`, `.fx-nav-it`, `.fx-tree` | anatomia do `.sbnav` (itens 30px, grupos uppercase 10px, active com fundo `--accent-bg` + filete `--accent`) | 2 |
| 2 | Barra de caminho (histórico + breadcrumb + busca) | `.fx-bar`, `.fx-histbtn`, `.fx-crumb`, `.fx-crumb-it`, `.fx-search` | `.tb-ic` (botões 30–36px), campo de busca do `.file-search-wrap` | 2 |
| 3 | Lista do Explorador (colunas Nome/Tipo/Modificado/Tamanho) | `.fxhead`, `.fxrow` (+ `.is-folder`, `.active`), `.fx-empty`, `.fx-status` | grid de larguras fixas do `.exphead`/`.exprow` (28px+1fr+fixas), mesmos breakpoints 1280/1080 | 2 |
| 4 | Trilho contextual por tela (abas do Lote × abas do Explorador) | `.drawer-tab.lote-only` / `.fx-only` + `html[data-screen]` | `.drawer-rail`/`.drawer-tab` existentes — só ganharam visibilidade condicional | 3 |
| 5 | Gaveta multi-funções do Explorador | `.fx-drawer`, `.fx-pane` | mecânica/motion do `.side-panel` (fixed, translateX, `--t` cubic-bezier); cabeçalho reutiliza `.sp-hd`/`.sp-ic`/`.sp-title`/`.sp-sub` | 3 |
| 6 | Editor rápido (lista da pasta + CodeMirror) | `.fx-ed-split`, `.fx-ed-list`, `.fx-ed-item` (+ `.dirty`), `.fx-ed-bar`, `.fx-ed-file`, `.fx-ed-body` | `.editor-shell` + CodeMirror do contrato (`makeEditorState` replicado, padrão `medir` em 2 ciclos), botão `.ed-save` com estado `.dirty`, dot laranja = mesmo sinal do `.edit-dot` | 3 |
| 7 | Calculadora do operador | `.fx-calc`, `.fx-calc-display`, `.fx-calc-keys`, `.fx-calc-key` (+ `.op`/`.fn`/`.eq`), `.fx-calc-hist`, `.fx-hist-it` | teclas 44px (altura de botão padrão), `=` em `--accent`/`--on-accent`, display em `--code-bg` + IBM Plex Mono; avaliação sanitizada (só dígitos/operadores), resultado ao vivo, teclado físico, histórico em localStorage (`flownc.fx.calcHist`) | 4 |
| 8 | Tabelas & Parâmetros (galeria + tabelas editáveis) | `.fx-tb-top`, `.fx-gal`, `.fx-gal-card`, `.fx-ptable` (+ `-hd`, `.rowdel`, `.fx-addrow`, `.fx-tbldel`), `.fx-lightbox` | sub-abas = `.tabs-wrap`/`.twtab` do DS; upload FileReader→dataURL; lightbox com `--scrim`; persistência localStorage (`flownc.fx.images` / `flownc.fx.paramTables`) com aviso se estourar a cota | 4 |
| 9 | Barra de preparação de lote | `.fx-prep-bar` (+ `.on`), `.fx-prep-count`, `.fx-prep-lbl`, `.fx-prep-link`, `.fxrow.checked` | checkbox = `.chk`/`.chk.on` do DS; seletor de ponto zero = `.seg`/`.segb.on` do DS (+ botão `+` que cria G58/G59); CTA = `.btn.cta.md`; fundo `--accent-bg` sinaliza modo ativo; slide-down `--t` | 5 |
| 10 | Cabeçalho sticky de grupo por Ponto Zero | `.wo-head` (+ `.closed`, `.drop-hint`), `.wo-empty` | sticky no scroll do `.explorer-wrap`; nome do grupo em `--brand-blue` (estrutura); drop-hint = `--accent-bg` + inset `--accent-bd`; acordeão com `aria-expanded` | 6 |
| 11 | Drag & drop entre grupos + pulso de chegada | `.file-entry[draggable]`, `.file-entry.drop-before`, `.exprow.moved` (keyframe `woPulse`) | HTML5 DnD nativo; soltar no cabeçalho = fim do grupo, soltar numa linha = insere antes dela (reordenação); pulso laranja ~0.9s na linha movida | 6 |

| 12 | Gaveta de Configuração (Setup + 4 funções) | `.cfg-drawer`, `.cfg-mode`, `.cfg-body`, `.cfg-pane`, `.cfg-block`, `.cfg-blk-hd`, `.cfg-rep`, `.cfg-row`, `.cfg-empty`, `.cfg-foot` | mesma mecânica do `.side-panel`; cabeçalho `.sp-hd`; toggle de formato = `.seg`/`.segb`; campos `.fin` 40px; seletores segmentados; CTA terminal `.btn.cta` 56px largura total; anatomia doc §4 (cabeçalho fixo → corpo scroll → rodapé fixo) | 7 |
| 13 | Linha de orientação (etapa atual da Área de Trabalho) | `.wt-steps`, `.wt-steps .step` (+ `.on`), `.wt-steps .sep` | texto+CSS puro, sem novo mecanismo de navegação; cor acesa = `--brand-blue` (mesma linguagem de "estrutura" do resto do painel), 11px uppercase igual aos rótulos de grupo `.cfg-blk-hd .t` | Rodada 3 · 6 |
| 14 | Badge informativo de WCS ≠ grupo | `.wcs-badge` | mesma anatomia de `.edited-mark`/`.warn-badge` (pill 16px + tooltip `[data-tip]::after`), mas em cinza (`--zone`/`--tx-3`) porque é só leitura — nunca um chip editável | Rodada 3 · 2 |
| 15 | Botão Desfazer fantasma→aceso | `.fx-undo` (+`.armed`) | fantasma (transparente, `--tx-3`) sem alvo; `.armed` = `--accent-bg`/`--accent-bd`/`--accent` + micro-animação `undoArm`; hover armado inverte p/ `--accent`/`--on-accent` | Rodada 4 · Editor rápido |
| 16 | Divisor do trilho (ação × apoio) | `.drawer-sep` | linha 38×1px `--border-strong` centrada entre grupos de `.drawer-tab` | Rodada 4 · trilho direito |
| 17 | Linha de contexto de tela | `.fx-context` | texto 12px `--tx-3` com termos-âncora em `--brand-blue` (mesma família do `.wt-steps` §13) | Rodada 4 · topo do Explorador |

## Polimento (Etapa 8)

- **Desfazer por leva:** `cfgApplyClick`/`cfgReplicate` passam pelo `snackbar()` do DS (5s) — desfaz exatamente a leva (restaura chips e ponto zero anteriores), padrão 2.9.0.
- **Conflito de RPM (doc §10):** com 1 programa marcado, ≥2 valores distintos de `S` no arquivo mostram aviso âmbar inline no bloco RPM ("definir um valor unifica todas").
- **Teclado no Explorador:** ↑/↓ percorrem as linhas (foco visível `inset ring --info`), Enter abre pasta/programa, Espaço marca no modo lote; Esc já fechava as gavetas.
- **aria-live="polite"** nos textos dinâmicos (`#fx-status`, `#cfg-status`, `#fx-prep-count`).
- Animações novas (`fxPrepIn`, `woPulse`) cobertas pela regra global `prefers-reduced-motion` do contrato.

## Mudanças estruturais na tela Lote (Etapas 6–7)

- **Etapa 7:** o `#lote-editor` foi **transplantado via JS** (appendChild no boot) para dentro de `#cfg-pane-simple` — os IDs/handlers originais (abas, CodeCombo, modelos salvos, addEdit) continuam funcionando; CSS `.cfg-drawer .lote-editor` re-empilha o layout em coluna.
- **Painel opera sobre a seleção** (checkboxes): 0 marcados = estado vazio · 1 = setup individual (mostra nome + grupo + RPM detectado) · N = lote. Respeita a decisão ITEM-04 (clique na linha marca o checkbox) em vez do "clique põe ativo" do doc §3.5.
- **Conversão intenção → código (Setup):** cada campo preenchido vira chip planejado — Ponto zero = move de grupo + chip `sub`; T/H = chips `sub T→Tnn/H→Hnn`; RPM = `sub S→Snnnn`; Refrigeração = `ins M0x no início`; G68 = `ins G68 X0 Y0 R±ang no início`. "Replicar no grupo" aplica só aquele campo a todos os programas dos grupos dos selecionados.
- Nova aba no trilho da tela lote: ⚙ **Configurar** (`#tab-config`).

- `#sc-lote .lote-editor` **oculto via CSS** (não removido do HTML — o conteúdo será transplantado para o modo "simples" da gaveta de configuração na Etapa 7; os JS que o referenciam continuam válidos).
- Tela renomeada: menu + `SCREEN_TITLES` → **"Área de Trabalho"**.
- `renderFiles()` agora itera **grupos de ponto zero** (`woGroups`) em vez da lista plana; o corpo da linha (`.exprow`, chips, badges, gaveta de detalhe) ficou intacto.
- `normalizeProgram` ganhou o campo `wo` (default `G54`); DEMO_STATE semeia G54×2 + G55×2.

## Decisões pendentes anotadas para a homologação

- **RPM — M3/M4 (questão 3 do doc §14):** o mockup mostra só o campo RPM (como o esboço mais recente). Decidir na homologação se M3/M4 (sentido do fuso) entra como campo.
- **"Replicar para todos os pontos zero"** (além do grupo atual): fora desta fase; exigirá confirmação de segurança quando entrar.

## Regras deste experimento

- Base: cópia do contrato canônico de 10/07/2026 (`01-MOCKUP-EXPLORER.html`).
- Todo componente novo usa tokens existentes (escala de espaçamento, paleta azul=estrutura/laranja=ação, alturas 56/44/40px, raios 2/4/8/14/pill, motion `--t-fast/--t/--t-slow`).
- Proibido tocar `docs/_canonico/*` e `flownc/*`.
