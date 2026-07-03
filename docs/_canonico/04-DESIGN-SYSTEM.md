# DESIGN SYSTEM — FlowNC

**Versão: 2.16.1** · Criado: 2026-06-19 · Atualizado: 2026-07-03
> **2.16.1 (2026-07-03):** **Correção definitiva do desalinhamento do gutter (Editor 2D).** Causa raiz: o agendador interno de medição do CodeMirror não dispara no nosso bundle — o gutter ficava com alturas **estimadas** (14px) enquanto as linhas reais renderizam 26px (line-height 2em), desalinhando a numeração progressivamente. Correção no contrato `01`: `medirEditor2D()` chama `view.measure()` em **dois ciclos** consecutivos (1º corrige alturas, 2º aplica a compensação do padding do conteúdo), executada ao renderizar o editor e após a transição de abertura (360ms). Verificado no navegador: desvio 0px da primeira à última linha.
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

### Cor
- Marca fixa: `--brand-blue`, `--brand-blue-lt`, `--brand-orange`, `--brand-orange-lt`, `--brand-bg-dark`.
- Texto sobre cor: `--on-accent`, `--on-sec`, `--on-err`.
- Semânticos por tema: sucesso, atenção, erro e info com tríades próprias.
- `--scrim` existe por tema e agora é demonstrado dentro do modal.

### Espaçamento
- Escala oficial: `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64`.

### Raio
- `2 · 4 · 8 · 14 · pill`.

### Elevação
- `0` plano.
- `1` cartão flutuante (`--shadow`).
- `2` modal/menu (`--shadow-2`).

### Movimento
- `--t-fast .12s` · `--t .18s` · `--t-slow .3s`.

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

### 4.1 Listas e cartões
- **Tabela Explorer** — grid de **5 colunas** do contrato `28px minmax(0,1fr) 116px 76px 176px` (caixa · nome+chips inline · modificado · tamanho · ação; ajustado em v2.4.0/C7, antes `32px … 80px 40px`). Os **chips de ação vivem inline no nome** (sem coluna "Alterações" separada); a coluna de ação comporta os botões rotulados Editar/Excluir.
- Responsivo: abaixo de **1280px** esconde Tamanho; abaixo de **1080px** esconde Modificado também.
- Estados de linha explicitados: padrão, hover, selecionado e foco.
- **Cartão genérico** com quatro estados estáveis: normal, editando, atenção/órfão e perigo.
- **Cartão de resumo/registro** com índice, conteúdo read-only, escopo e barra de ações.

### 4.2 Feedback e estados de tela
- **Toast** em quatro variantes: sucesso, atenção, erro e info.
- **Banner inline** para avisos persistentes com CTA(s).
- **Modal/dialog shell** com cabeçalho, corpo, rodapé e scrim no contexto real.
- **Estado vazio** com ícone, título, apoio e CTA.
- **Drop zone** com repouso, arrasto e soltando.
- **Tooltip** curto e multilinha.
- **Aviso (`.aviso`)** — etiqueta de atenção da alteração (ITEM-13), distinta do chip. Variantes `.warn` (âmbar: não encontrada, órfã) e `.err` (vermelho: conflito, bloqueia). Sem ação inline.
- **Estados da alteração — 5 situações (ITEM-13):** `pendente` (chip na cor do tipo, publica), `aplicada` (chip verde com ✓, sem ação), `nao_encontrada` (aviso âmbar, publica 0 ocorrência), `conflito` (aviso vermelho, bloqueia), `orfa` (aviso âmbar, bloqueia). Fonte única de render dos itens 1/3/5/12. Interação: chip pendente tem ✎ (corrigir) e ✕ (remover) on-hover + gaveta de detalhe no corpo (`stopPropagation`); avisos não têm ação. Animação: pendente→aplicada faz leve `scale` do ✓ (`--t-fast`), suprimida sob `prefers-reduced-motion`.

### 4.3 Editor e utilitários
- **Faixa lateral de arquivos** com hover, ativo, foco e dirty.
- **Editor monoespaçado** com gutter.
- **Realce de ocorrência** em dois níveis: ocorrência comum e atual.
- **Separador** de 1px como utilitário explícito.
- **Estados nomeados do Editor de Lote** (contrato do refinado): `await-import` (fila vazia → corpo a `opacity:.5; pointer-events:none` + dica âmbar `.ds-editor-hint`); `.ds-blocker-banner` (colisão de Renomear — sinaliza sem descartar a linha).
- **Ações e ergonomia do Editor 2D:** **botão de ação compacto** `.btn-act` (Confirmar/Incluir/Substituir — primário ~34px, na barra-guia); **botão Salvar** `.ed-save` (estado `.dirty` = aceso/laranja quando há edição não salva); **botão Reverter** `revertBtn` (secundário `.btn.ghost`, disabled quando limpo) acoplado com popover flutuante `.revert-popover` para descarte em memória (desfazível via Ctrl+Z); **item de snippet** estado `.copied` (clique = copiar, aplica só após escolher local + confirmar); campo *salvar código* `.sp-add` (Meus snippets); **linha de programa** `.exprow.open` (aberto) + `.edit-dot` (não-salvo) p/ a lista como navegador; **indicador de menu deslizante** `#navInd`. **Regra:** laranja só em ação; seleção/ativo = azul/slate; estado por forma+texto.

### 4.5 Tokens de layout do painel
- `--h-top: 54px`, `--h-bottom: 72px`, `--maxw: 1240px`, `--gutter: max(20px, calc((100% - 1240px)/2))`.
- Sidebar: `--sidebar-w: 232px` / `--sidebar-w-collapsed: 60px`; painel direito `--sidepanel-w: clamp(560px, 50vw, 980px)` (máx 94vw).
- Escala de espaçamento **autoritativa** = 4·8·12·16·24·32·40·48·64. `sp-2/6/10/14/20` são **apelidos remapeados** ao vizinho válido, não novos passos.
- Breakpoints do contrato: **1500 · 1280 · 1080**. Colapso do menu: `width .3s cubic-bezier(.4,0,.2,1)`.
- Chip **Substituir** usa texto `--accent-ac (#A8430A)` sobre `--accent-bg` (contraste). Botão **Executar** = CTA terminal 56px com contorno interno de ação. **Tema claro = tema do contrato**; escuro é camada aditiva.

### 4.4 Ícones e acessibilidade visual
- **Sistema mínimo de ícones** com nomes estáveis para o redesign: flowmark, lote/grid, editor, códigos/tag, histórico/clock, pasta, caret, aviso, duplicar, excluir e fechar.
- As demos antigas do App também passam a usar siglas funcionais nomeadas em mono (`GO`, `SR`, `CL`, `PV`, `NX`, `CF`, `SV`, `FC`, etc.) no lugar de glifos soltos.
- Os blocos adicionados nesta rodada já exibem **foco visível** consistente com anel azul.
- Componentes de erro/atenção/info/sucesso novos sempre carregam rótulo e/ou ícone junto do tom cromático.

### 4.6 Componentes do Editor 2D (Fase 2)
- **Editor Deslizante (`.editwrap`)** — painel que entra deslizando por `transform: none` e `opacity: 1` quando `.editing` está ativa no contêiner pai.
- **Barra-guia (`.guidebar`)** — rodapé fixo sob o editor que fornece instruções contextuais curtas com verbo no início e atalhos na direita (ícone, mensagem e botão de histórico expansível).
- **Tira de Ícones (`.toolrail`)** — barra lateral estreita para ferramentas rápidas do editor (busca e famílias de snippets). Ativo recebe `--brand-blue` estrutural.
- **Painel de Snippets (`.snippanel` / `.snip`)** — gaveta lateral interna do editor contendo busca global e cartões de snippets (G, M, Ciclos, Cabeçalhos e Sub-rotinas).
- **Token Highlight (`.tok.hit`) e Caret (`.ins-caret`)** — marcações do cursor inteligente: fundo laranja suave com borda `--accent-bd` no token ativo (modo substituir) e cursor vertical piscante azul no espaço vazio (modo inserir).
- **Ficha-Letra Colapsada (`.chipdot`)** — versão compacta e minimalista dos chips de edições no explorer estreitado, colapsando o rótulo para apenas uma letra semântica correspondente (S, I, R, X) com fundo e bordas de sua cor original.

### 4.7 Ações de linha e trilho lateral (responsividade/padronização)
- **Par Editar/Excluir (`.btn-rowedit` / `.btn-rowdel`)** — dupla canônica de ações por linha de programa: dois botões 32px só-ícone, borda neutra, raio `md`. Hover azul (info) em Editar, âmbar (warn) em Excluir. Usar sempre juntos, nessa ordem, ao fim da linha. No contrato correspondem a `.btn-edit`/`.btn-del`.
- **Aba de trilho lateral (`.railtab`)** — aba do trilho fixo das gavetas com **rótulo sempre horizontal** (ícone em cima, texto embaixo) — nunca vertical. Variante `.railtab.iconly` (só-ícone, rótulo no `title`/`aria-label`) para espaço crítico. Ativa = realce azul (info). **Regra:** esconder a aba cuja ação não existe no estado atual (ex.: "Editor" quando não há programas na área de trabalho — resta só "Adicionar pasta"). No contrato corresponde a `.drawer-tab`/`.dt-lbl`.
- **Controle segmentado responsivo (`.seg`/`.segb`)** — as 4 opções de edição em lote (Substituir/Inserir/Renomear/Remover) nunca somem: a barra (`.zone-hd`) quebra linha e o segmentado ocupa a largura cheia em telas médias; em mobile (≤640px) vira grade 2×2 com todos os itens visíveis.
- **Primária 44px (`.cta.md`)** — variante laranja de 44px **sem** contorno interno, para a ação principal de um cartão ou modal (ex.: "Adicionar edição aos arquivos", "Confirmar e executar", "Salvar modelo"). O CTA 56px (`.cta`) fica reservado só para o **Executar** terminal que grava na pasta. No contrato correspondem a `.btn-add`/`.btn-confirm`/`.btn-cta`.
- **Fantasma compacto (`.ghost.xs`)** — botão-fantasma de 28px para fechar/dispensar inline em espaço denso (ex.: "Fechar" do detalhe de chip expandido). No contrato corresponde a `.close-detail`.

### 4.8 Edições em Lote + Seletor de Máquina (v2.4.0)
- **Seletor de Máquina (`.machine-select`)** — dropdown da máquina ativa no topo do painel. Botão `.machine-select__btn` (40px, ícone de torno + rótulo + chevron), menu `.machine-select__menu` com `.machine-select__opt` (selecionada = azul/info com check `.ck`) e rodapé composto `.machine-select__add` ("+ Adicionar máquina", laranja de ação → modal stub). Estado aberto = classe `.open` no contêiner. **Sem lógica de troca de perfil nesta leva** — apenas visual.
- **Abas com wrap (`.tabs-wrap`)** — substitui o segmentado rígido por botões de aba independentes `.twtab` que quebram linha (`flex-wrap:wrap`) em largura reduzida; ativo = laranja (única ação visível por vez). Usar nas 4 edições Substituir/Inserir/Renomear/Remover.
- **Recolher menu (`.sbnav-toggle`)** — botão **só-seta circular** de 26px fixo na borda direita da sidebar, **centralizado na vertical** (`top:50%`). `.is-collapsed` rotaciona a seta 180° (recolher ↔ expandir); o rótulo vive só em `title`/`aria-label` dinâmicos. *Override do Mestre (2026-06-29): a variante composta com rótulo de texto (`.sbnav-toggle-composite`) foi descartada por ficar desproporcional no painel.*
- **Par Editar/Excluir rotulado (`.btn-rowedit.lbl` / `.btn-rowdel.lbl`)** — variante ícone + texto do par de ações de linha; mesma semântica de cor (Editar=info, Excluir=warn no hover), largura por conteúdo. Usada nas colunas de ação da tabela Explorer do painel.
- **Icon-button do header (`.tb-ic`)** — botão 36px só-ícone do cabeçalho (Ajuda; e o stub "Relatar bug" com ícone de inseto e tooltip "Em breve", sem ação). No contrato corresponde a `.tb-ic`.
- **Seletor de modelos salvos (`.model-select`)** — combo 34px no **cabeçalho do compositor (`.zone-hd`), à direita das abas** (par "Modelos salvos…" + "Salvar modelo"), ocupando o espaço livre ao lado de Substituir/Inserir/Renomear/Remover. *Override do Mestre 2026-06-29: movido do corpo do compositor para o cabeçalho.* No contrato corresponde a `.model-select`.
- **Gerenciar paleta (`.snippanel.managing`)** — modo visual ativado pela engrenagem do rodapé da `.toolrail`; cada `.snip` exibe `.snip-mng` (`.smbtn.edit`/`.smbtn.del`, stubs) e o cabeçalho ganha `.snip-addbtn` ("+ Adicionar snippet" → modal stub "Novo snippet"). **CRUD real fora de escopo.**
- **Grid Explorer ajustado (`.exphead`/`.exprow`)** — colunas reapertadas para `28px · minmax(0,1fr) · 116px · 76px · 176px`; ação dimensionada ao conteúdo (acomoda os botões rotulados de C4) e sem área vazia à direita. Responsivo: ≤1280px esconde Tamanho, ≤1080px esconde Modificado, ambos preservando a coluna de ação por conteúdo.
- **Trilho de gavetas no contrato (`.drawer-rail`/`.drawer-tab`)** — espelham `.railtabs`/`.railtab` do DS: rótulo sempre horizontal (ícone em cima, texto embaixo), variante só-ícone para o rail direito (Item 4 oculta os textos). Ativo = realce azul (info).

---

## 5. Regras de uso
- Se o componente for estrutural e provavelmente sobreviver ao redesign, ele merece catálogo.
- Se o componente depender de uma interação específica que ainda pode mudar, ele não entra como contrato ainda.
- Novas demos devem nascer com estados visíveis e nomes claros.
- O HTML continua sendo o contrato; `MAPA-ELEMENTOS.md` descreve a ordem e os estados reais.

---

## 6. Fora do escopo por enquanto
- Componentes muito presos ao fluxo atual do compositor.
- Padrões visuais ainda não consolidados na proposta nova.
- Detalhes operacionais de comportamento que não alterem o contrato visual.
