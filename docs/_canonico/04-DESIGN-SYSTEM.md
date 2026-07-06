# MANUAL DA MARCA & DESIGN SYSTEM — FlowNC

**Versão: 4.0.0** · Criado: 2026-06-19 · Atualizado: 2026-07-04
> **4.0.0 (2026-07-04):** **Reestruturação Geral e Manual da Marca.** Transição da visualização por abas no topo para um layout integrado com Menu Lateral Fixo (`.sidebar-nav`) e rolagem contínua com links âncora e destaque via IntersectionObserver. Consolidado o Manual da Identidade Visual como a primeira seção de apresentação (`[00] Apresentação`) e adicionado a seção de Governança & Changelog no final.
>

> **2.16.0 (2026-07-03):** **CodeCombo: reabrir sempre mostra a lista completa + favoritos.** (a) **Correção:** com o campo preenchido (ex.: `G54`), reabrir a gaveta pela seta exibia a lista filtrada pelo valor — parecia vazia e obrigava o operador a apagar o código para trocar a seleção. Agora a seta abre **sempre a lista completa**; o filtro por prefixo só atua **enquanto digita**. (b) **Favoritos:** cada `.cc-opt` ganha `.cc-favbtn` (mesma estrela SVG funcional dos snippets); favoritados recebem `.cc-opt.fav` e sobem para o bloco fixo `.cc-grp-fav` ("★ Favoritos") no topo da lista, sem duplicar no grupo de origem; cabeçalho de grupo só aparece se o grupo tiver opção visível. Persistência local (`localStorage`, por código), compartilhada por todos os CodeCombos. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.15.0 (2026-07-03):** **Favoritos de snippet + correções do Editor 2D.** (a) **Favoritos:** cada `.snip` ganha o botão `.snip-favbtn` (estrela SVG traço único `currentColor` no padrão funcional do DS, 22px, `aria-pressed`; estado `.on` = preenchida em `--accent`). Item favoritado recebe `.snip.fav` (fundo `--accent-bg`, borda `--accent-bd`) e sobe para um bloco fixo no topo da lista sob o cabeçalho `.sp-favhead` ("★ Favoritos"), separado dos demais por `.sp-favsep` — vale para todas as famílias e para os resultados de busca. Persistência local (`localStorage`, chave código+conteúdo — sobrevive ao recarregar a biblioteca da máquina). (b) **Gutter do CodeMirror:** removido o padding vertical de `.cm-gutters` que duplicava o deslocamento já aplicado pelo CodeMirror e desalinhava a numeração das linhas. (c) **Duplo clique no editor:** seleciona o código CNC inteiro (ex.: `X-10.5`), substituindo a seleção por "palavra" que quebrava no sinal/ponto. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.14.0 (2026-07-02):** **Correção do realce de cores do CodeMirror 6 + Banner de sincronia Lote → Editor 2D.** (a) **Cores restauradas:** os tokens do `StreamLanguage` passam a ser tags customizadas (`Tag.define()`) mapeadas por `tokenTable` e ligadas às classes `.cm-g-code-*` via `HighlightStyle`/`syntaxHighlighting` — o bundle (`codemirror.bundle.js`) foi regerado exportando `HighlightStyle`, `syntaxHighlighting`, `tags` e `Tag`. Sem isso o CodeMirror ignorava os nomes de token e o editor ficava sem cor (regressão do ITEM-08). (b) **Novo componente `.stale-banner`:** faixa de aviso (fundo/borda em `--warn`, ponto pulsante com respeito a `prefers-reduced-motion`, botão laranja `.stale-banner__btn` "Atualizar agora") exibida acima do editor quando o Lote executou alterações no programa aberto/cacheado — o Editor 2D detecta a versão nova no disco (`staleGC`), recarrega automaticamente ao abrir quando não há edição não salva, e oferece o botão de atualização rápida quando há. Salvar no editor ou atualizar remove o banner. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.13.0 (2026-07-02):** **Editor de Código Livre com CodeMirror 6 (ITEM-08).** Substituição do editor virtualizado antigo pela biblioteca CodeMirror 6 embarcada offline (`codemirror.bundle.js`). Integração de realce de sintaxe robusto para G-code via `StreamLanguage` que gera tokens classificados pelas famílias de código e mapeados no CSS do Design System (`.cm-g-code-*`). Preservação da mecânica de clique interativo para snippets (substituição/inserção), acionamento de atalhos globais (`Ctrl+S`, `Ctrl+Z`, `Ctrl+G`) e histórico de desfazer nativo. Controle inteligente de estado modificado (dirty) através de comparação direta com o snapshot original do arquivo carregado.
>
> **2.12.0 (2026-07-02):** **Reposicionamento do Botão Limpar e Modal de Confirmação (ITEM-07).** Botão "Limpar edições" (.btn.ghost) movido da barra de resumo inferior para a barra de ferramentas da Área de Trabalho (`.work-toolbar`), acoplado em um contêiner `.work-toolbar__actions` ao lado de "Adicionar programas". Adicionado diálogo de confirmação condicional (modal `.modal-overlay` sob id `#modal-clear-confirm`) acionado apenas quando hay alterações pendentes no painel.
>
> **2.11.0 (2026-07-02):** **Overflow controlado e Compactação de Layout (ITEM-02).** Limitação e quebra de chips por ResizeObserver nativo no `#file-list-wrap` (ajusta dinamicamente ao redimensionar). Chips normais ocultados geram o botão `+N` (classe `.chip-more`). Cliques no `+N` abrem o `.chips-popover` flutuante na raiz (`document.body`) listando chips ocultados na vertical com suas ações ✎/✕ funcionais e stopPropagation. Avisos críticos (`.aviso`) NUNCA são ocultados. **Otimização de Espaço:** Reduzimos padding vertical de `.exprow`/`.exphead` (linha de ~48px para ~40px) e paddings/gaps de `.lote-editor` e toolbar, permitindo a visualização simultânea de pelo menos 10 programas na área de trabalho. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.10.0 (2026-07-02):** **Ordem dos indicadores na linha (ITEM-12).** Layout linear reordenado na `.exprow` para F-pattern: `[☑] [Nome] [✓ exec] [⚠ n] [chips…] [+N] [✎] [✕]`. Adicionada classe `.warn-badge` (fundo `--warn-bg`, borda `--warn-bd` e texto `--warn`) para a contagem de avisos `⚠ n` ao lado do nome e antes dos chips. O nome ganha `min-width: 120px` para não ser esmagado. Botões de ação do programa foram convertidos em **só-ícone** simples, diferenciando-se das ações inline do chip. As colunas "Modificado/Tamanho" permanecem alinhadas à direita. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.

>
> **2.9.0 (2026-07-02):** **Snackbar com ação + reset de seleção (ITEM-06).** Nova classe `.snack-act` (botão de ação laranja dentro do toast) e o estado `.toast.snack` (reativa `pointer-events`). Ao **"Adicionar alterações"**, a seleção de programas é **zerada** e um **snackbar "Desfazer" (5s)** desfaz exatamente a leva recém-anexada — sem tocar nas anteriores. O mesmo reset de seleção ocorre **após "Executar"**. **Backend (justificado):** `createEdit` passa a devolver `lastCreatedEditId` (o id da leva), e o "Desfazer" chama `removeEdit(id)`; novo `@Slot clearSelection()` zera `selectedProgramIds` sem tocar em `_edits` (dimensão seleção, ITEM-10/11). No app o snackbar **reusa o `#toast`** ganhando o botão de ação. **Correção acoplada (ITEM-05):** o badge `.edited-mark` agora deriva de `programs[].execucao` (backend) — necessário porque `publish` com sucesso limpa os chips; o ✓ verde/`n/m` só aparece com o resultado real gravado. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.

>
> **2.8.0 (2026-07-02):** **Badge de conclusão por programa (ITEM-05).** A marca `.edited-mark` (ao lado do nome do programa na lista) passa de ✓ verde único a **3 estados** que separam planejado de executado: `.planned` (pílula neutra `--zone`/`--tx-3` com a **contagem** de alterações — nada gravado ainda), `.done` (✓ **verde** — todas aplicadas; tooltip com o horário) e `.partial` (`n/m` **âmbar** — parte aplicada, parte com aviso; tooltip com horário e detalhe). Resolve a ambiguidade do ✓ verde que antes aparecia já no planejamento. **Sem backend novo:** deriva do `status` dos chips (ITEM-13 — aplicadas = chips sem aviso) + horário (HH:MM) capturado no front ao disparar "Executar" (a gravação `publish` é síncrona; a barra de progresso global permanece intacta). DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.7.0 (2026-07-02):** **Exclusão mútua chip × aviso (ITEM-03).** O render passa a ser dirigido por uma **tabela única** `status → chip | aviso`: `pendente`/`aplicada` renderizam **chip**; `nao_encontrada`/`orfa`/`conflito` renderizam **aviso ⚠** no lugar do chip — os dois **nunca coexistem** na mesma alteração. Dois tons: `.aviso.warn` (âmbar — não encontrada/órfã, dá pra seguir) e `.aviso.err` (vermelho — conflito, bloqueia executar). O **aviso herda a anatomia do chip** (altura 24px, `.chip-tx` truncado, `.chip-acts` com ✎ corrigir / ✕ remover on-hover/foco, tooltip 500ms, gaveta no clique) — garante o ✕ ao virar aviso (risco §8 do plano). Adicionado `.rmchip.err` (detalhe inline do conflito em vermelho). Sem backend novo: o `web_bridge` já entrega `chip.status` (ITEM-13) + `conflict` legado; o front deriva via `alterStatus/isAviso/avisoCls`. DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.6.0 (2026-07-02):** **Anatomia padronizada do chip (ITEM-01).** O chip de alteração ganha estrutura definida: `.chip` (altura fixa 24px, `position:relative`) + `.chip-tx` (resumo dos dados truncado em ≤20 chars com ellipsis) + `.chip-acts` (contêiner das ações, `display:none`, revelado em `:hover`/`:focus-within`/`.kbd`) com `.chip-btn` (✎ corrigir dados / ✕ remover, 16px, `tabindex="-1"`, `stopPropagation`) + **tooltip** `.chip[data-tip]::after` com atraso de 500ms (`transition-delay:.5s`, suprimido sob `prefers-reduced-motion`). Adicionada também a classe `.chip.applied` ao DS (paridade com o contrato). Regras: 1 alteração = 1 chip; ✎ corrige os dados da alteração (**≠** Editor 2D/ITEM-08); clique no corpo abre a gaveta; acessível (Tab/Enter/Espaço/Delete, `role="listitem"` em lista com `aria-label`, contraste ≥4.5:1). DS = fonte da verdade; contrato `01` sincronizado na mesma leva.
>
> **2.4.0 (2026-06-29):** Refatoração visual da tela **Edições em Lote** + introdução do **Seletor de Máquina** (Fase 0 do plano `PLANO-REFAT-VISUAL.md`). Componentes novos/catalogados: **C1 `.machine-select`** (dropdown de máquina ativa com estados normal/hover/focus/aberto e rodapé composto `+ Adicionar máquina`); **C2 `.tabs-wrap`** (abas independentes Substituir/Inserir/Renomear/Remover com `flex-wrap`, substituindo o segmentado rígido em telas estreitas); **C3 `.sbnav-toggle`** (botão recolher menu = só-seta circular 26px, centralizado na vertical; rótulo em `title`/`aria-label`. *Override do Mestre 2026-06-29: a variante composta com texto foi descartada por desproporção*); **C4 `.btn-rowedit.lbl` / `.btn-rowdel.lbl`** (variante ícone + texto "Editar"/"Excluir" do par de ações de linha); **C5 `.tb-ic`** (icon-button 36px do header — ajuda, e o stub "Relatar bug" com tooltip "Em breve"); **C6 `.snippanel.managing`** (modo gerenciar paleta: cada snippet ganha `.snip-mng` com `.smbtn.edit`/`.smbtn.del` + `.snip-addbtn`, mais modal stub "Novo snippet" reusando o shell `.modal`); **C7** grid `.exphead`/`.exprow` reapertado para `28px · minmax(0,1fr) · 116px · 76px · 176px` (ação dimensionada ao conteúdo, sem coluna vazia à direita; breakpoints 1280/1080 atualizados); **C8 `.model-select`** (seletor de modelos salvos 34px). Mapeamento contrato→DS: `.machine-select`↔seletor da topbar, `.tabs-wrap`↔abas do compositor, `.sbnav-toggle`↔botão recolher do menu esquerdo (só-seta), `.tb-ic`↔icon-buttons do header. Todas as ações de backend (perfil por máquina, CRUD real de snippet) permanecem **fora de escopo** — stubs visuais apenas. DS = fonte da verdade; o contrato `01` espelha estas classes.
>
> **2.5.0 (2026-07-02):** Componente **Aviso (`.aviso`)** e documentação dos **5 estados da alteração** (ITEM-13): `pendente`, `aplicada`, `nao_encontrada`, `conflito`, `orfa` — fonte única de render dos itens 1/3/5/12. Chip = o que vai acontecer; aviso ⚠ = atenção. DS = fonte da verdade; contrato `01` a sincronizar após aprovação.
>
> **2.3.0 (2026-06-28):** Padronização de botões do painel contra o DS. Duas variantes aditivas para fechar lacunas do contrato `01`: **CTA porte 44px** `.cta.md` (ação principal de cartão/modal — laranja sem contorno interno; reserva o 56px `.cta` só para o **Executar** terminal) e **fantasma compacto** `.ghost.xs` (28px, fechar/dispensar inline). Mapeamento contrato→DS consolidado: `.btn-add`/`.btn-confirm`/`.btn-cta`→`.cta.md`, `.btn-exec`→`.cta`, `.btn-sm`/`.btn-addprog`/`.btn-ghost-sm`/`.btn-close`/`.btn-cancel`/`.btn-verif`→`.ghost`, `.btn-edit`/`.btn-del`→`.btn-rowedit`/`.btn-rowdel`, `.fbtn`→`.iconly.sm`, `.tb-ic`→`.iconly`, `.btn-save`→`.ed-save`, `.close-detail`→`.ghost.xs`. DS = fonte da verdade; o painel passa a usar exclusivamente estas classes.
>
> **2.2.0 (2026-06-28):** Componentes de **ação/ergonomia** do Editor 2D: **botão de ação compacto** `.btn-act` (Confirmar/Incluir/Substituir, usado na barra-guia ao copiar um código), **botão Salvar** `.ed-save` com estado `.dirty` (aceso/laranja quando há edição), **item de snippet** estado `.copied` (clique copia, não insere), campo *salvar código* `.sp-add`, **indicador de menu deslizante** `#navInd`, e **linha de programa** `.exprow.open` (aberto) + `.edit-dot` (não-salvo). Contrato `01` **espelha** essas classes (DS = fonte da verdade).
>
> **2.1.0 (2026-06-28):** Inclusão oficial dos 6 componentes do Editor 2D (Fase 2): painel deslizante `.editwrap`, barra-guia instrutiva `.guidebar`, tira de ícones de ferramenta `.toolrail`, painel de snippets deslizante `.snippanel`, itens de snippet `.snip`, realce de token `.tok.hit` com cursor inteligente `.ins-caret`, e colapsabilidade de chips para `.chipdot` na visualização estreitada.
>
> **1.2.2 (2026-06-23):** Caminhos de fontes locais `@font-face` foram corrigidos para o diretório físico (`../../flownc/assets/fonts/`); estilos legados de marcas textuais em CSS foram eliminados para priorizar o uso estrito do ativo oficial da marca; a acessibilidade visual foi estendida com pseudo-classes `:focus-visible` nativas de teclado em botões, abas, select, spin e linkbtn; correção no layout responsivo da tabela Explorer ocultando a coluna Modificado (`.dt`) abaixo de 1080px; eliminação de estilos inline nos chips e botões compactos substituídos por novas classes (`.rmchip` semânticos e `.btn.iconly.sm`); e acréscimo de tags semânticas ARIA no modal.
>
> **1.2.1 (2026-06-20):** demos legadas da área App foram alinhadas ao padrão aprovado de ícones funcionais **nomeados e monocromáticos**; o shell de navegação/contexto deixou de usar glifos antigos, a ação auxiliar do combo virou botão semântico (`.linkbtn`), a área de proteção da marca passou a usar classe específica (`.brand-clearspace`) e o `scrollTo` foi normalizado para `behavior: auto`.
>
> Documento derivado do contrato `docs/_canonico/03-DESIGN-SYSTEM.html`. Em caso de divergência, o HTML vence.

---

## 1. Princípio central
- **Laranja = única cor de ação.**
- **Azul/slate = estrutura, foco e apoio.**
- Tudo nasce de token existente; não há medida “no olho”.
- O contrato agora prioriza **componentes visualmente estáveis** e prováveis no redesign, não detalhes presos à dinâmica atual do app.
- Estados críticos precisam ser lidos por **forma + texto/ícone**, não só por cor.

---

## 2. Tokens e fundações

### Cor e Temas Dinâmicos
- **Três Temas Auditáveis:**
  - **☀️ App Claro (Contrato):** Fundo claro neutro (`#E8ECF4`), superfícies brancas, contraste alto padrão do painel offline.
  - **🌙 App Escuro:** Fundo escuro (`#0E1421`), superfícies escuras, tema de suporte aditivo.
  - **🎨 Site VC (Vendas & Criativos):** Fundo contrastado de marketing (`#F4F7FB`), botões principais em laranja de alta conversão, e marca secundária em azul.
- **Marca fixa:** `--brand-blue` (`#2E6BE6`), `--brand-blue-lt` (`#5AA0FF`), `--brand-orange` (`#E85D04` / `--accent`), `--brand-orange-lt` (`#FF7A1E`).
- **Texto sobre cor:** `--on-accent` (`#21130A`), `--on-sec` (`#FFFFFF`), `--on-err` (`#FFFFFF`).
- **Acessibilidade e Contraste WCAG:** Todo swatch no painel interativo calcula e exibe dinamicamente sua razão de contraste contra o fundo correspondente, validando em tempo real o nível WCAG:
  - **Nível AA:** Razão de contraste mínima de `4.5:1` (ideal para componentes e textos secundários).
  - **Nível AAA:** Razão de contraste superior a `7.0:1` (ideal para legibilidade perfeita).

### Tipografia
- **Fontes Locais (offline-first):**
  - **IBM Plex Sans:** Utilizada para textos de interface, rótulos, botões e descrições gerais. Pesos: 400, 600, 700.
  - **IBM Plex Mono:** Utilizada para coordenadas, linhas de código CNC, números e gutters de linha. Pesos: 500, 600, 700.
  - *Carregamento:* Pseudo-regra `@font-face` com `font-display: swap` apontando para o diretório de assets (`flownc/assets/fonts/`).

### Espaçamento
- **Escala oficial:** `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64`.
- **🔶 Aliases de Espaçamento Legados:** Os aliases `--sp-2` (4px), `--sp-6` (8px), `--sp-10` (12px), `--sp-14` (16px) e `--sp-20` (24px) foram marcados para auditoria futura e eventual remoção a fim de unificar a folha CSS.

### Raio
- `2 · 4 · 8 · 14 · pill`.

### Elevação
- `0` plano.
- `1` cartão flutuante (`--shadow`).
- `2` modal/menu (`--shadow-2`).

### Movimento
- `--t-fast .12s` · `--t .18s` · `--t-slow .3s`.
- Respeita o estado `@media (prefers-reduced-motion: reduce)` desabilitando animações e transições.

### Alturas
- CTA `56px`.
- Botão padrão `44px`.
- Fantasma compacto `34px`.
- Campo padrão `40px`.

### Regra de proporção
- Campo padrão = **190px** de largura.
- Conteúdo pode ter tamanho próprio; moldura/painel tende a ocupar largura cheia.
- Repetir medidas existentes é regra; inventar novo número é exceção.

---

## 3. Componentes-base mantidos
- Botões: CTA, secundário, fantasma, destrutivo, desabilitado, foco, perigo leve, ícone, toggle, split, CTA de 2 linhas. **FAB descontinuado** — não usar no painel (substituído pelo botão-fantasma "Adicionar programas").
- Campos: formulário, busca, número, combo pesquisável.
- Seleção: radio, checkbox, chip removível.
- Navegação: rail simples, gaveta retrátil, top bar, abas sublinhadas, menu de contexto.
- Estados rápidos: badge, pill, progresso, toast.
- Marca e área comercial permanecem válidas sem mudança estrutural.

---

## 4. Novos blocos estáveis do contrato

### 4.1 Listas, Cartões e Tabela Explorer
- **Tabela Explorer — Estrutura e Ordem das Colunas (Grid):**
  A linha do explorer (`.exprow`) e seu cabeçalho (`.exphead`) seguem um grid CSS estruturado com as seguintes larguras fixas por coluna:
  - Coluna 1 (Seleção): `.chk` — `28px` fixo.
  - Coluna 2 (Nome, Badges e Chips): `.nm-line` (no contrato `.nm`) — `minmax(0, 1fr)` flexível.
  - Coluna 3 (Tipo de Arquivo): `.col-tp` — `60px` fixo.
  - Coluna 4 (Ações Individuais de Linha): `.act` — `80px` fixo.
  - Coluna 5 (Última Modificação): `.dt` (no cabeçalho `.col-dt`) — `116px` fixo.
  - Coluna 6 (Tamanho do Arquivo): `.sz` (no cabeçalho `.col-sz`) — `76px` fixo.

  **CSS Grid Oficial:**
  ```css
  .exphead, .exprow {
    display: grid;
    grid-template-columns: 28px minmax(0,1fr) 60px 80px 116px 76px;
    gap: 10px;
    align-items: center;
  }
  ```

  **Ordem de Renderização Horizontal (Esquerda para Direita):**
  `[☑ Caixa de Seleção] [Nome, Badges e Chips] [Tipo] [Ações Rápidas] [Modificado] [Tamanho]`

  **Responsividade (Breakpoints):**
  - Em telas com largura $\le$ 1280px, a coluna de Tamanho (`.sz`/`.col-sz`) é oculta, aplicando-se: `grid-template-columns: 28px minmax(0,1fr) 60px 80px 116px;`.
  - Em telas com largura $\le$ 1080px, a coluna de Modificado (`.dt`/`.col-dt`) também é oculta, mantendo o controle essencial e ações: `grid-template-columns: 28px minmax(0,1fr) 60px 80px;`.

- **Anatomia Interna da Célula de Nome/Edições (`.nm-line`):**
  Estruturada como flexbox (`display: flex; align-items: center; gap: 9px; min-width: 0;`), exibindo seus elementos internos na seguinte ordem:
  1. **Indicador de Alteração não salva (`.edit-dot`):** Ponto laranja indicando rascunho de código ativo.
  2. **Avisos do Programa (`.warn-badge`):** Badge circular de avisos/erros (ex: `⚠ 2`) posicionado antes do nome do arquivo para detecção visual imediata.
  3. **Nome do Arquivo (`.mono`):** Rótulo do arquivo de programa CNC (mínimo `120px` de largura).
  4. **Badge de Conclusão / Sincronização (`.edited-mark`):** Badges de status da execução (`.planned`, `.done`, `.partial`).
  5. **Contêiner de Chips (`.chips-cell`):** Renderização horizontal de chips (`.chip` / `.aviso`) com ResizeObserver ativo e botão de overflow (`.chip-more` / `+N`).

- **Cartões:**
  - **Cartão genérico** com quatro estados de conformidade: normal, editando, atenção/órfão e perigo.
  - **Cartão de resumo/registro** com índice, conteúdo somente leitura, escopo e ações rápidas.

### 4.2 Ícones & Acessibilidade Visual
- **Biblioteca Unificada:** Pictogramas funcionais monocromáticos SVG (caixa 24×24px, traço único com `currentColor`), descartando glifos textuais legados de duas letras (`LT`, `ED`, etc.) no shell.
- **Acessibilidade de Foco:** Todo elemento interativo do aplicativo desktop possui outline visível e contrastante (`--ring`).
- **Comunicação Multissensorial:** Mensagens e badges de status de sucesso, erro ou atenção sempre combinam tom cromático com ícones específicos e rótulos contextuais, nunca dependendo exclusivamente de cor.

### 4.3 Chips de Lote, Badges de Status (5 Estados) & Edição de Chip
- **Chips de Alteração:** Representam alterações planejadas ou executadas. Altura fixa de 24px, contendo ícone e resumo (truncado em $\le$ 20 caracteres).
- **Os 5 Estados da Alteração:**
  - **Pendente:** Cor correspondente ao tipo de ação (substituir/inserir/renomear/remover). Revela botões rápidos ✎ (corrigir dados) e ✕ (remover) sob hover/foco.
  - **Aplicada:** Chip na cor verde com o ícone de verificação (✓). Não possui ações rápidas na linha (gravação concluída).
  - **Não Encontrada:** Aviso em tom âmbar (`.warn`) para sinalizar zero ocorrências do bloco original de código buscado.
  - **Conflito:** Aviso em tom vermelho (`.err`) indicando múltiplos destinos concorrentes (bloqueia a execução).
  - **Órfã:** Aviso âmbar (`.warn`) caso o arquivo de programa correspondente seja removido da área de trabalho.
- **Badges de Conclusão por Programa:**
  - **Planejado:** Pílula neutra (`.planned`) mostrando a quantidade de alterações pendentes.
  - **Executado:** Pílula verde com ✓ (`.done`) marcando gravação concluída com sucesso.
  - **Parcial:** Pílula âmbar (`.partial`) indicando que parte das alterações gerou avisos de não-conformidade.
  - **Avisos:** Badge circular `.warn-badge` com a contagem total de avisos daquele programa.
- **Overflow Controlado (+N):** Se os chips excederem a largura horizontal útil, são ocultados sequencialmente e substituídos por um botão `+N`, que abre um popover vertical contendo os itens ocultados. Avisos e conflitos críticos nunca sofrem colapso.
- **Papel do Estado de Edição de Chip (`.chip-editing` / `.aviso.chip-editing`):**
  - **Finalidade:** Identificar qual chip/aviso está sendo editado no Compositor de Lote no topo.
  - **Comportamento Visual:** O chip original permanece na tela no seu local original para referência do usuário. Ele recebe a classe `.chip-editing`, o que altera sua opacidade para `0.65`, aplica borda tracejada laranja (`border: 1px dashed var(--accent);`) e desabilita interações locais temporariamente (`pointer-events: none`).
  - **Ciclo de Edição:** Ao clicar em ✎ no chip, ele entra no estado `.chip-editing` e preenche o Compositor. Se o usuário clicar em **Cancelar edicao**, o chip remove o estado `.chip-editing` e retorna ao original intacto. Se clicar em **Salvar alteracoes**, as alterações são gravadas, a classe é removida e a linha se atualiza.

### 4.4 Componentes do Editor 2D
- **Editor Deslizante (`.editwrap`):** Painel interativo de edição de código CNC que desliza lateralmente a partir da direita ao ativar a classe `.editing`.
- **Barra-Guia (`.guidebar`):** Rodapé fixo com instruções de fluxo curtas (verbo no imperativo) e atalhos rápidos de navegação.
- **Tira de Ícones (`.toolrail`):** Barra vertical estreita acoplada para ferramentas rápidas e categorização de snippets.
- **Destaque de Tokens & Caret (`.tok.hit` / `.ins-caret`):** Cursor inteligente que pinta o token editado com fundo laranja suave (`--accent-bd` no modo substituir) ou cursor azul pulsante vertical no modo inserir.
- **Ficha-Letra Colapsada (`.chipdot`):** Versão minimalista de chip para layouts compactos, resumindo o status a uma única letra semântica correspondente (S, I, R, X).

### 4.5 Ergonomia de Ações e Trilho Lateral
- **Abas do Trilho Lateral (`.railtab`):** Rótulo sempre horizontal (ícone acima, texto abaixo) no trilho de gavetas.
- **Abas com Quebra (`.tabs-wrap`):** Botões de abas independentes que fluem em múltiplas linhas em larguras de tela menores, mantendo ativa apenas a opção em foco.
- **Recolher Menu (`.sbnav-toggle`):** Botão circular de 26px posicionado na borda direita da barra lateral (`top: 50%`) para minimizar/expandir o menu.
- **Recolhimento Automático da Sidebar no Importador:** ao abrir a gaveta de importação, a sidebar recolhe apenas se estava expandida e restaura o estado anterior ao fechar; a preferência base fica persistida no navegador (`localStorage`, chave `flownc.sidebarCollapsed`).
- **Sidebar sem Scroll em 1366x768:** a sidebar do painel foi compactada para caber inteira sem rolagem, preservando o rail, o logo, o toggle e o rodapé; os itens “Em breve” seguem visíveis no menu, mas com densidade reduzida e agrupamento visual mais compacto.
- **Seletor de Modelos Salvos (`.model-select`):** Combobox horizontal de 34px reposicionado no cabeçalho do compositor (`.zone-hd`) à direita das abas.
- **Gerenciar Paleta (`.snippanel.managing`):** Painel de customização que exibe botões rápidos de editar/excluir stubs ao lado de cada snippet.
- **Trilho de Gavetas do Contrato (`.drawer-rail` / `.drawer-tab`):** Rótulos sempre horizontais alinhados com o design lateral do app. Ativo = realce azul (info). Esconde gavetas cujas ações não existem no estado atual.

### 4.6 Componentes Adicionais do Ciclo UX Explorer
- **Barra de Ações do Explorer (`.explorer-actions-bar`):**
  - *Finalidade:* Agrupar os comandos em lote aplicados à seleção múltipla de arquivos do explorer.
  - *Anatomia:* Barra horizontal localizada acima da tabela, integrada ao topo da mesma, contendo botões como Acesso rápido (com chevron), Copiar, Renomear, Duplicar e Apagar (este último com estilo destrutivo leve `.btn.ghost.danger`).
- **Badge de Sincronização de Pasta ao Vivo (`.folder-sync-status`):**
  - *Finalidade:* Indicar em tempo real a sincronia do diretório de trabalho com o sistema de arquivos local.
  - *Anatomia:* Rótulo em formato de pílula (`.folder-sync-status`) com uma bolinha de status (`.dot`) e o horário da última verificação.
  - *Comportamento/Estados:* A bolinha pisca suavemente (classe `.pulse`) ao detectar modificações externas ou durante varreduras SMB.
- **Marquee Selection Box (`.marquee-box`):**
  - *Finalidade:* Prover o retângulo de seleção visual por arrasto de mouse sobre a lista de arquivos.
  - *Anatomia:* Caixa com borda tracejada de cor laranja `--accent` e preenchimento de baixa opacidade em laranja (`rgba(232, 93, 4, 0.08)`).
- **Modal de Reporte de Bugs (`.modal-overlay#modal-bugreport`, implementado 06/07/2026):**
  - *Finalidade:* Diálogo interativo offline-first que permite o reporte de bugs contendo contexto de diagnóstico automático (versão, máquina ativa, tela ativa) sem interromper a usabilidade offline.
  - *Anatomia:* Moldura `.modal-box` padrão com textarea de descrição (`.modal-input#bugreport-desc`) e uma seção somente leitura de metadados do sistema (`.ds-bug-context#bugreport-context` — máquina ativa + tela, preenchidos no cliente ao abrir; versão é anexada no backend).
  - *Fluxo:* `reportBug(descricao, tela)` grava a fila local (offline-first, ver `02-CONTEXTO-FLOWNC.md` §16 bloco I) e fecha o modal na hora — o envio ao backend acontece em background e nunca bloqueia.
- **Modo Guiado (`.guide-scrim` / `.guide-tip` / `.guide-anchor`, implementado 06/07/2026 — blocos J1+J2):**
  - *Finalidade:* Tutorial de 4 etapas fixas (Adicionar pasta → Montar edição → Conferir → Publicar) que ancora dicas visuais nos elementos reais do fluxo.
  - *Anatomia:* `.guide-scrim` (dim de bloqueio suave, mesmo token `--scrim` do `.modal-overlay`) + `.guide-tip` (balão flutuante posicionado abaixo do elemento ativo, com mensagem da etapa e ação Próximo/Pular) + `.guide-anchor` (contorno em `--accent` aplicado ao elemento da etapa atual: `#tab-imp` → `#lote-editor` → `#resumo-bar` → `#btn-exec`).
  - *Máquina de estados (J2):* `idle → running → done | skipped`, persistida em `localStorage` (`flownc.guide.status` + `flownc.guide.step`). Inicia sozinho ao fechar o modal de primeira execução (só se `idle`); "Pular" grava `skipped`; concluir a etapa 4 grava `done`. O botão "Ajuda" da topbar (`restartGuidedMode()`) sempre reinicia do zero (etapa 1), independente do estado salvo.
  - *Bloqueio suave (J2):* enquanto `running`, o `.guide-scrim` (pointer-events:all) intercepta clique em qualquer ação fora do tutorial — sair só pelos botões Próximo/Concluir/Pular do balão.

### 4.7 Catálogo de Microinterações (K1 — passada final, 06/07/2026)
Auditoria de toda superfície animada do contrato `01`. Critério de aceite: motion curto (`--t-fast`/`--t`/`--t-slow`, nunca decorativo) e ligado a um evento ou estado real — nenhuma tocada só por estética. Todas já respeitam `prefers-reduced-motion` via a regra global `*{animation-duration/transition-duration:.01ms!important}` (linha ~49 do contrato), que também neutraliza os `@keyframes` `infinite` sem precisar de override por componente.

| Superfície | Trigger real | Motion |
|---|---|---|
| `.blocker-banner` | Erro bloqueante de renomear (colisão de nomes) aparece | `slideDown` |
| `.exprow-expand` | Clique no chip expande a gaveta de detalhe da linha | `slideDown` |
| `.cc.open .cc-list` | Abrir um combobox de código (CodeCombo) | `slideDown` (`--t-fast`) |
| `.chip.applied` / `.ci` | Chip muda para o estado "aplicado" após Executar | `chip-applied-pop` + `check-scale` |
| `.folder-sync-status.pulse .dot` | Sincronização de pasta em andamento (watcher/SMB) | `pulse-sync` (loop só durante a sincronização real) |
| `.modal-overlay.on .modal-box` | Qualquer modal abre | `modalIn` |
| `.toast.on` | Toast de feedback aparece | `toast-slide-in` |
| `.ins-caret` | Modo de inserção ativo no compositor (cursor piscando) | `blink` |
| `.stale-banner .dot` | Programa tem versão nova no disco não refletida no Editor 2D | `stale-pulse` (loop só enquanto o banner está visível) |
| `.guide-scrim` / `.guide-tip` | Etapa do modo guiado muda (§4.6) | fade `opacity` (`--t`) |

**Achado (não é bug, é redundância inofensiva):** `.folder-sync-status.pulse .dot` e `.stale-banner .dot` têm overrides locais de `prefers-reduced-motion` (linhas ~753 e ~1338) que já são cobertos pela regra global `!important` — mantidos como estavam para não introduzir diff sem necessidade; não afetam o comportamento.

---

## 5. Linguagem Comercial e Criativos

### 5.1 Identidade Visual Comercial (Site de Vendas Claro - VC)
- **Proposta Visual:** Tom expressivo com tipografia display generosa, respiro amplo, leve translucidez e profundidade de sombras.
- **Paleta Comercial:**
  - **Primária Azul:** `#2E6BE6` (marca corporativa)
  - **Conversão (CTA):** Laranja intenso `#E85D04`
  - **Fundo Claro (VC):** Claro neutro de alto contraste `#F4F7FB`
  - **Superfície e Bordas:** Superfície branca `#FFFFFF` com bordas leves `#DCE4F0`
- **Tratamento de Imagem:** Filtro característico de saturação e contraste (`saturate(.78) contrast(1.06) brightness(.92)`) com gradientes escuros sobrepostos para legibilidade perfeita de textos promocionais.

### 5.2 Mockups de Campanha
- **Post LinkedIn (1200x628px):** Peça com proporção 1:3 para comunicação corporativa de novidades (ex: lançamento da v4.0). Tipografia display pesada e contraste do logo em fundo escuro de marca com botão CTA laranja.
- **Banner de E-mail (600x200px):** Peça com proporção 3:1 para topo de e-mails de produto. Apresenta o logotipo FlowNC, título de anúncio rápido, tag do recurso e um botão de ação rápida azul.

---

## 6. O que NÃO usar (Antipadrões)
- **Roxo ou múltiplas cores de ação:** O aplicativo desktop utiliza exclusivamente laranja (`--brand-orange`) para ações principais; azul sinaliza status ativo ou informação neutra.
- **Gradientes aleatórios e glow (dentro do app):** Manter o acabamento sóbrio e limpo para manter o foco operacional e evitar aspecto artificial de "IA genérica".
- **Sombras pesadas ou neon:** A elevação segue estritamente a escala estabelecida (`--shadow` e `--shadow-2`), sem brilhos coloridos.
- **Emojis e glifos decorativos:** Substituídos integralmente por ícones SVG funcionais e rótulos semânticos precisos.
- **Raios de canto inconsistentes:** Devem seguir rigorosamente a escala de raios (`2px · 4px · 8px · 14px · pill`).
- **Brilho 3D e efeitos de marketing dentro do app:** Estilos promocionais (translucidez exagerada, gradientes em arco-íris, mockups 3D) são de uso exclusivo do site comercial e criativos de marketing.

---

## 7. Regras de uso
- Se o componente for estrutural e provavelmente sobreviver ao redesign, ele merece catálogo.
- Se o componente depender de uma interação específica que ainda pode mudar, ele não entra como contrato ainda.
- Novas demos devem nascer com estados visíveis e nomes claros.
- O HTML continua sendo o contrato; `MAPA-ELEMENTOS.md` descreve a ordem e os estados reais.

---

## 8. Fora do escopo por enquanto
- Componentes muito presos ao fluxo atual do compositor.
- Padrões visuais ainda não consolidados na proposta nova.
- Detalhes operacionais de comportamento que não alterem o contrato visual.

---

## 9. Histórico de Versões (Changelog)
- **v4.0.0 (2026-07-04):** Reestruturação do Design System para layout de Menu Lateral Fixo e Manual da Marca institucional.
- **v3.0.0 (2026-06):** Implementação dos 5 estados de alteração em lote (ITEM-13) e Badges de Conclusão por programa (ITEM-05).
- **v2.4.0 (2026-05):** Lançamento das Edições em Lote com Seletor de Máquina (`.machine-select`), Abas dinâmicas, recolhimento do menu lateral e controle de snippets.
