# Guia de Interações — FlowNC

**Versão: 2.0.0** · Última atualização: 2026-06-25

> ⚠️ **SUPERADO PELO CONTRATO.** Este guia foi escrito sobre o redesign do Lote **antes** do mockup-contrato refinado. A fonte de verdade de comportamento agora é **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`** (refinado aprovado 24/06/2026): onde este guia divergir do mockup, **o mockup vence**. Tokens/componentes: `docs/_canonico/03-DESIGN-SYSTEM.html`.
>
> Vale como **referência histórica** de comportamentos, estados e transições (parte ainda válida), não como contrato. Antes de implementar, confira o elemento no mockup-contrato; só recorra a este guia para detalhe de interação que o mockup não cubra.
> Campos marcados com `⚠ A DEFINIR` não têm decisão tomada — não implementar sem aprovação.

---

## 📌 Regra de versionamento (obrigatória)

> **A cada mudança neste documento, atualize a versão e registre no histórico abaixo.** Sem exceção.

- Formato **MAJOR.MINOR.PATCH** (ex: `1.2.0`):
  - **MAJOR** — mudança que quebra/redefine um fluxo já aprovado (ex: trocar o modelo de um painel inteiro).
  - **MINOR** — nova decisão, nova seção, novo comportamento (ex: adicionar a função multi-pares).
  - **PATCH** — correção pequena, texto, ajuste de redação sem mudar comportamento.
- Atualize **três coisas juntas**: o número em **Versão**, a data em **Última atualização** e uma linha no **Histórico de versões**.
- A mesma regra vale para os demais documentos versionados (`02-CONTEXTO-FLOWNC.md`, `05-MAPA-ELEMENTOS.md`): cabeçalho com **Versão** + histórico.

### Histórico de versões
| Versão | Data | Mudança |
|--------|------|---------|
| 2.0.0 | 2026-06-25 | Reenquadrado como **referência histórica subordinada ao contrato** `01-PAINEL-CONTRATO-VISUAL.html` (onde divergir, o mockup vence). Removidas as anotações soltas do topo e as referências a docs apagados (`PROPOSTA-REDESIGN-LOTE.md`, `IMPLEMENTACOES.md`, change `mockup-redesign-lote`). Caminhos canônicos renumerados. |
| 1.8.0 | 2026-06-17 | Revisão do painel com o Mestre: renome "Lote"→"Edições em Lote"; gaveta com toggle no **rodapé**, **sem hover**, **não fecha ao navegar** (sidebar persistente), animação **160ms** + `prefers-reduced-motion`; barra de progresso **33/66/100** (sem marco "selecionar pasta"); empilhar "+" também em **Inserir bloco** e **Remover código** (Renomear não); **exemplo ao vivo do prefixo** no Renomear; Adicionar ao lote **desmarca sem rolar a lista** + feedback (toast + flash). |
| 1.7.0 | 2026-06-17 | Diretriz: botão "Adicionar alterações ao lote" deve ficar próximo dos inputs (posição exata a definir no novo mockup). |
| 1.6.0 | 2026-06-17 | Salvar/Abrir saiu do cabeçalho → vai para CADA aba do compositor, com nome por tipo (Salvar troca / Salvar bloco / Salvar renomeio / Salvar remoção); salvamento individual por tipo. |
| 1.5.0 | 2026-06-17 | Regras de conflito REVISADAS: escopo por programa; mesma origem→destinos diferentes em programas diferentes deixa de ser conflito (corrige falso-positivo do T01). |
| 1.4.0 | 2026-06-17 | "Remover código": remoção de palavra de endereço (letra + valor, ex: S→S2000) com aviso do valor retirado por programa. |
| 1.3.0 | 2026-06-17 | Transição slide Lote↔Editor 2D ("mesmo ambiente") + botão vira "Voltar"; botão da linha de Programas → "Editor 2D"; prévia rápida em hover (15 linhas, só leitura + "Abrir no Editor 2D"). |
| 1.2.0 | 2026-06-17 | Aba "Trocar código" com múltiplos pares (empilhar trocas); botão → "Adicionar alterações ao lote"; 4ª aba "Remover código" confirmada + dívida de sincronia. |
| 1.1.0 | 2026-06-17 | Reestruturação do menu (seções + Dashboard + renomes); stepper → barra de progresso sutil; split das duas bibliotecas; resolução de todos os ~40 `⚠ A DEFINIR`. |
| 1.0.0 | 2026-06-17 | Versão inicial do guia (comportamentos, estados, transições, regras). |

---

## ÍNDICE
1. [Princípios de interação](#1-princípios-de-interação)
2. [Design system — tokens de comportamento](#2-design-system--tokens-de-comportamento)
3. [Gaveta de navegação (menu lateral)](#3-gaveta-de-navegação-menu-lateral)
4. [Cabeçalho global](#4-cabeçalho-global)
5. [Tela Lote](#5-tela-lote)
   - 5.1 Stepper
   - 5.2 Compositor (4 abas)
   - 5.3 Receita (lista de alterações)
   - 5.4 Painel de Programas
   - 5.5 Rodapé e botão Executar
   - 5.6 Janela de revisão (barreira)
6. [Tela Editor](#6-tela-editor)
7. [Tela Códigos](#7-tela-códigos)
8. [Tela Histórico](#8-tela-histórico)
9. [Tela Verificar](#9-tela-verificar)
10. [Componentes globais](#10-componentes-globais)
    - 10.1 Toast
    - 10.2 Modal
    - 10.3 Dropdown pesquisável
    - 10.4 Botão de ação (ActionButton)
    - 10.5 Estados vazios
    - 10.6 Linha de programa (componente único)

---

## 1. Princípios de Interação

Estes princípios governam toda decisão de comportamento. Em caso de dúvida, consultar aqui.

| # | Princípio | O que significa na prática |
|---|-----------|---------------------------|
| P1 | **Um número, uma fonte** | Nenhum contador estimado. Números só aparecem após varredura real. |
| P2 | **Nome do botão = efeito exato** | "Executar alteração" só executa. "Conferir" nunca grava. |
| P3 | **Cor nunca é o único sinal** | Seleção = caixinha + barra verde. Órfão = ⚠ + texto + botões. Daltônicos incluídos. |
| P4 | **Botão desabilitado explica o porquê** | Texto visível ao lado (não só tooltip) quando o botão está bloqueado. |
| P5 | **Laranja exclusivo do CTA principal** | Só o botão "Executar alteração" é laranja (#E85D04). Tudo mais é neutro ou azul (marca). |
| P6 | **Estado vazio nunca é tela morta** | Toda lista/área vazia tem ícone + texto-guia + ação. |
| P7 | **Gravação = gesto deliberado** | Nunca gravar por acidente. Sempre há barreira com clique separado antes de qualquer escrita em disco. |
| P8 | **Vocabulário único** | "alteração" no Lote; "edição" só na tela Editor. Ver tabela completa em [Vocabulário](#vocabulário). |

---

## 2. Design System — Tokens de Comportamento

### Cores com semântica de estado
| Token | Cor | Quando usar |
|-------|-----|-------------|
| CTA principal | Laranja #E85D04 | **Só** o botão "Executar alteração" |
| Marca / ação secundária | Azul #2563EB | Botões de navegação, links |
| Sucesso / confirmação | Verde | Salvar confirmado, item marcado no escopo |
| Aviso / atenção | Âmbar | Alteração órfã, conflito, atenção sem bloqueio |
| Perigo / remoção | Vermelho | Excluir, opção "Remover código" |
| Inativo / desabilitado | Cinza | Botão desabilitado, stepper inativo |

### Tipografia
- Interface: IBM Plex Sans
- Códigos, nomes de arquivo, números: IBM Plex Mono
- Fontes embutidas localmente — app 100% offline, nunca via CDN

### Animações — durações padrão
| Tipo | Duração | Easing | Quando usar |
|------|---------|--------|-------------|
| Abertura de gaveta | 160 ms | ease-out | Gaveta do menu (corta sob prefers-reduced-motion) |
| Troca de tela (geral) | Instantâneo | — | QStackedWidget não anima |
| Slide Lote ↔ Editor 2D | 220 ms | ease-out | Abrir/voltar do Editor 2D vindo do Lote (ver §6) |
| Prévia em hover (Programas) | abre após ~400 ms | fade 120 ms | Popover com as 15 primeiras linhas (ver §5.4) |
| Toast entrada | 180 ms | ease-out | Toast aparecendo |
| Toast saída | 150 ms | ease-in | Toast desaparecendo |
| Cartão novo piscando | 600 ms (1 pulso) | ease-in-out | Ao adicionar alteração à Receita |
| Scroll até cartão novo | 250 ms | ease-out | Após adicionar à Receita |
| Highlight de ocorrência | Instantâneo | — | Realce no editor |

---

## 3. Gaveta de Navegação (menu lateral)

> **Reestruturação aprovada (2026-06-17).** O menu passou a ser **agrupado por seções**
> (inspirado em modelo trazido pelo Mestre — apenas a *ideia* de estrutura; **cores e paleta
> permanecem as da v4**: azul = marca, laranja #E85D04 = ação/seleção, fundos slate). Itens que
> antes eram telas soltas ("Códigos", "Histórico") saíram do menu e viraram **botões dentro de
> Edições em Lote**. Vários itens novos de ferramentas/referência foram reservados.
> Atividade de execução: ver `IMPLEMENTACOES.md` (GRUPO A — Reestruturar o menu lateral).

### Estados
| Estado | Visual | Como chegar |
|--------|--------|-------------|
| **Fechada** | Invisível (zero largura). Só o botão de toggle no **rodapé** da faixa lateral. O conteúdo ocupa a largura toda. | Padrão após 1ª execução |
| **Aberta** | Painel lateral aparece empurrando o conteúdo (PUSH — não flutua por cima). Mostra os itens agrupados: ícone + nome, com títulos de seção em cinza. | Clique no botão de toggle ou Ctrl+B |

### Comportamento *(revisado 2026-06-17 — alinhado às boas práticas atuais de desktop)*
- **Primeira execução:** abre expandida automaticamente para o operador descobrir as telas.
- **Sessões seguintes:** lembra o último estado (aberta ou fechada). No app: `QSettings`. No HTML: `localStorage`.
- **Abrir/fechar:** **somente** por clique no botão de toggle ou Ctrl+B. **Nunca** abre/fecha por *hover* (passar o mouse) — evita aberturas e fechamentos acidentais.
- **Clique num item:** navega para a tela e a gaveta **permanece aberta** (padrão **desktop = sidebar persistente**; auto-fechar ao navegar é comportamento de mobile e foi descartado). Só fecha quando o operador clica no toggle / Ctrl+B.
- **Ctrl+B:** alterna aberta/fechada em qualquer tela.
- **Botão de toggle:** fica **fixo no rodapé** da faixa lateral (não no topo) — permanece visível mesmo com a lista rolando, libera a 1ª linha para conteúdo e é mais rápido de alcançar. Ícone reconhecível (menu/chevron) + tooltip. Mantido no mesmo canto em todas as telas (consistência).
- **Item ativo:** destaque com barra laranja na borda esquerda do item.
- **Transição de abertura/fechamento:** slide de **160 ms, ease-out** (`QPropertyAnimation` na largura). Sob **`prefers-reduced-motion`** (ou equivalente do SO): sem slide — troca instantânea / fade ≤100 ms. *(revisado 2026-06-17 — curto > 200 ms p/ sensação instantânea + acessibilidade)*

### Estrutura (seções e itens)
O menu é dividido em **seções com título em cinza** (igual ao modelo de referência). Ordem fixa:

**Dashboard** *(tela inicial)*
- Tela de abertura. Conteúdo: últimas operações com atalho "continuar de onde parei", pasta de trabalho atual, atalhos rápidos (Novo lote / Editor 2D) e resumo (nº de programas na pasta, última publicação).

**EDIÇÃO**
1. **Edições em Lote** *(antigo "Lote" — renomeado)* — painel principal de substituição/edição em lote.
2. **Editor 2D** *(antigo "Editor")* — edição arquivo a arquivo.
3. **Verificador em Lote** *(antigo "Verificar")* — conferência em lote.

**FERRAMENTAS**
4. Calc. Massa
5. Calc. Trig.
6. Calculadora de Parâmetros
7. Conversão de Arquivo
8. **Tabelas** — *flyout*: ao clicar, abre submenu/gaveta com as tabelas (não navega sozinho). Itens iniciais (telas "Em breve"): Rosca · Alargador · Tolerâncias ISO · Pastilhas ISO · Dureza. *(outras a discutir)*

**REFERÊNCIA**
9. **Biblioteca de Código ISO** — referência de **todos os G/M e funções de cada comando**. **Independente** dos "Códigos de edição" (ver abaixo).

> **Saíram do menu:** "Códigos" e "Histórico". Agora vivem **dentro de Edições em Lote**:
> - **Códigos de edição** — biblioteca de códigos salvos para reuso nas edições; **botão de acesso rápido e bem visível**. Alimenta o autocomplete do Compositor/Editor. **Não confundir** com a "Biblioteca de Código ISO" (referência): são duas coisas distintas e independentes.
> - **Histórico** — acesso mais discreto (link/ícone secundário), sem destaque de menu.

> **Itens "Em breve":** Dashboard (conteúdo a montar), calculadoras, Conversão de Arquivo e as Tabelas começam como telas-stub "Em breve"; só o lugar fica reservado no menu.

### Indicadores por item
- **Editor 2D:** bolinha laranja aparece sobre o ícone quando há alteração não salva no editor. Some ao salvar ou descartar.

### No app (Qt)
- Implementação: painel colapsável com `QPropertyAnimation` na largura.
- Atalho: `QShortcut(QKeySequence("Ctrl+B"))`.
- Estado persistido: `QSettings`.

---

## 4. Cabeçalho Global

- Conteúdo: **só a logo FlowNC**.
- O botão "i" (informações) foi descartado.
- "Abrir configuração" e "Salvar configuração" **não ficam aqui** — e também **não ficam mais no cabeçalho "EDITAR LOTE"**: foram para **dentro de cada aba do compositor**, com nome por tipo (Salvar bloco, Salvar troca…). Ver §5.2. *(decisão 2026-06-17)*
- Fundo: slate escuro #2B3A4A.
- Altura do cabeçalho: **56 px**. *(decisão 2026-06-17)*

---

## 5. Tela Lote

Layout: 2 colunas separadas por divisória arrastável.

| Coluna esquerda | Coluna direita |
|----------------|----------------|
| Compositor + Receita | Programas |
| Maior — foco visual (padrão) | Dinâmica/ajustável |

### Divisória (splitter)
- Arrastável livremente.
- Largura mínima de cada coluna: **320 px** — nenhuma colapsa a zero. *(decisão 2026-06-17)*
- **Duplo-clique na divisória:** reseta para a proporção padrão (esquerda maior).
- Posição lembrada entre sessões (`QSettings` / `saveState`).
- No app: `QSplitter` + `saveState/restoreState`.

---

### 5.1 Barra de progresso sutil *(substitui o stepper numerado — decisão 2026-06-17)*

> O stepper "1‑2‑3" com rótulos foi **descartado** (Mestre: "vai ficar feio"). No lugar, uma
> **barra de progresso contínua e discreta** — comunica avanço sem o peso visual de um wizard.

- Localização: faixa fina (~4 px) no topo do painel **Edições em Lote**. **Não aparece em nenhuma outra tela.**
- **Sem números, sem rótulos de etapa.** É uma trilha slate que **preenche em laranja** (#E85D04) da esquerda para a direita, com uma **seta/chevron discreta na ponta** do preenchimento.
- **Marcos que preenchem a barra** (guia, nunca trava — operador pula passos livremente). *(revisado 2026-06-17: o marco "selecionar pasta" foi **removido** — a pasta já vem pré-configurada e o painel abre direto nela como espelho ao vivo (§5.4); selecionar pasta deixou de ser passo do fluxo diário. A barra começa **zerada** e reflete só o trabalho do lote.)*
  - 1ª alteração adicionada à Receita → ~33%
  - Programas marcados no escopo → ~66%
  - Tudo válido, pronto para Executar → 100% (a seta **pulsa de leve**, convidando ao botão Executar)
- Some/zera quando o fluxo é reiniciado (novo lote).
- Em 1280px: continua como faixa fina (sem texto algum, então não há o que reduzir).
- No app: `QProgressBar` estilizado (sem texto) ou `QWidget` custom com `paintEvent`; transição de preenchimento de 200 ms ease-out.

---

### 5.2 Compositor (4 abas)

> **Dívida de sincronia (2026-06-17):** o mockup/app atual mostra só **3 abas** (Trocar código,
> Inserir bloco, Renomear programa). A **4ª aba "Remover código" está confirmada** e deve ser
> adicionada no mockup e depois no app. As 4 abas são: Substituir/Trocar código · Inserir bloco ·
> Renomear programa · **Remover código**.

Cabeçalho da seção "EDITAR LOTE" contém:
- Título "EDITAR LOTE"
- *(Os botões globais de configuração saíram daqui — ver abaixo.)*

> **Nota de terminologia (split de 2026-06-17):** a "biblioteca" citada nesta seção é a de
> **Códigos de edição** (reuso nas edições, alimenta o autocomplete) — **não** a "Biblioteca de
> Código ISO" (referência G/M). Ver seção 3.

#### Salvar/Abrir POR ABA *(decisão 2026-06-17 — substitui os botões globais do cabeçalho)*
> Os botões globais "Abrir configuração" / "Salvar configuração" **saíram do cabeçalho**. Cada aba
> passa a ter **seu próprio par**, escopado ao tipo de edição — assim cada tipo tem sua dinâmica e
> fica mais intuitivo (ex: na aba Inserir bloco o botão é "Salvar bloco", não "Salvar configuração").

- Cada aba mostra, no seu próprio rodapé/canto, o par **Abrir / Salvar** com o vocabulário do tipo:

| Aba | Botão salvar | Botão abrir | O que é salvo/carregado |
|-----|--------------|-------------|--------------------------|
| Trocar código | **Salvar troca** | **Abrir troca** | O conjunto de pares montados (multi-pares) daquela troca |
| Inserir bloco | **Salvar bloco** | **Abrir bloco** | O texto do bloco + posição-âncora |
| Renomear programa | **Salvar renomeio** | **Abrir renomeio** | Prefixo + número inicial + regra |
| Remover código | **Salvar remoção** | **Abrir remoção** | O(s) código(s) a remover |

- Cada tipo salva/carrega seu próprio arquivo (`.json`) **só daquele tipo** — não mistura com os outros.
- Ao **abrir**, preenche os campos **daquela aba** (não substitui a Receita inteira); o operador então adiciona à Receita normalmente.
- Confirmação com toast curto ("Bloco salvo", "Troca carregada"...). Se houver dados não salvos na aba ao abrir outro, avisa antes de sobrescrever os campos.
- **Não confundir** com "Salvar 'XXX' na biblioteca de Códigos de edição" (regra abaixo): aquilo salva um código avulso na biblioteca; isto salva a configuração **da edição** daquela aba.

---

#### Regra dos campos de código (todas as abas)
- Aceitam qualquer valor digitado — **não exigem que o código esteja na biblioteca**.
- A biblioteca aparece como **sugestão automática** enquanto digita (autocomplete/`QCompleter`).
- Se o código digitado não estiver na biblioteca: aparece opção inline **"Salvar 'XXX' na biblioteca?"**.
- Ao clicar em "Salvar 'XXX' na biblioteca?": **salva direto** na biblioteca de Códigos de edição com descrição vazia (editável depois na biblioteca) e confirma com toast. Sem diálogo, para não cortar o fluxo. *(decisão 2026-06-17)*

#### Botão "Adicionar alterações ao lote" *(renomeado 2026-06-17 — antes "+ Adicionar ao lote")*
- **Diretriz de posicionamento (a definir no novo mockup):** o botão deve ficar **próximo dos inputs** da aba ativa — não isolado lá no fim do compositor — para ser **intuitivo, objetivo e eficiente** (o olho/clique vai direto dos campos para o botão). A posição exata será resolvida ao refazer o mockup; deve apenas respeitar este enquadramento. *(decisão 2026-06-17)*
- **Texto:** "Adicionar alterações ao lote" (mantém o vocabulário "alteração" da tela do Lote; plural porque pode levar vários pares de uma vez — ver Aba 1 multi-pares).
- **Habilitado quando:** campos obrigatórios da aba ativa preenchidos E ao menos 1 programa marcado. Na aba Trocar código com múltiplos pares: ao menos 1 par válido.
- **Desabilitado com tooltip** explicando o que falta quando as condições não são atendidas.
- Ao clicar: cria o(s) cartão(ões) na Receita (na aba Trocar código com vários pares = **1 cartão agrupado**), o cartão pisca brevemente e a lista **da Receita** rola até ele.
- **Limpar seleção dos programas SEM mover a lista *(decisão 2026-06-17)*:** logo após adicionar, todos os programas marcados são **desmarcados** (saem do escopo, somem as barras verdes), mas a **posição de rolagem do painel de Programas permanece exatamente onde estava** — a lista **não** volta ao topo. Assim o operador continua de onde parou e seleciona os próximos programas sem ter que rolar de novo. (No app: limpar o modelo de seleção sem `scrollTo`/`scrollToTop`; preservar o `verticalScrollBar().value()`.)
- **Feedback visual da adição *(decisão 2026-06-17)*:** ao adicionar, dar um sinal claro de que aconteceu — além do pulso do cartão novo na Receita, mostrar um **toast curto** ("Alteração adicionada ao lote") e/ou um **flash rápido nas linhas que foram desmarcadas** (as 4 que estavam selecionadas piscam de verde→neutro ao perderem a seleção), para o operador perceber a transição em vez de a seleção sumir "do nada".

---

#### Aba 1 — Substituir código *(com múltiplos pares — decisão 2026-06-17)*
Campos de cada par:
- **De:** código de origem (autocomplete)
- **Para:** código de destino (autocomplete) ou opção especial **"✕ Remover (sem código)"**

Comportamento da opção "Remover":
- Ao selecionar "✕ Remover (sem código)": o campo "Para" exibe visual vermelho com "✕ remover".
- Destino vazio sozinho **não** significa remoção — só a escolha explícita da opção configura isso.

##### Múltiplos pares de uma vez (empilhar trocas)
> **Problema que resolve:** quando o operador precisa trocar vários códigos **nos mesmos
> programas** (ex: G54→G55 **e** T01→T02 **e** H01→H02), montar tudo de uma vez em vez de
> adicionar à Receita um por um (menos cliques, mais clareza).

- Cada par De/Para vive dentro de um **bloco compacto** (os dois inputs ficam mais enxutos, agrupados visualmente como um cartãozinho).
- À **direita do bloco**, um botão **"+"** que dá a sensação de pertencer ao grupo (mesma moldura/encostado no bloco). Rótulo/ícone a definir no mockup — testar "+" puro vs "+ outra troca" pelo que ficar mais intuitivo.
- **Ao clicar "+":** o bloco **duplica em movimento de gaveta** (slide para baixo, ~200 ms ease-out), formando **dois blocos conectados** que se leem como um grupo único; o botão "+" **desce junto** para o fim da pilha, sugerindo que dá pra continuar adicionando trocas.
- Cada bloco tem **ação de remover** (✕ discreto) e é **editável** a qualquer momento.
- **Validação:** cada par segue as mesmas regras de um par único. Pares incompletos não contam; pelo menos 1 par válido + 1 programa marcado habilita o botão de adicionar.
- **Escopo:** este empilhamento existe nas abas **"Substituir código", "Inserir bloco" e "Remover código"** (mesmo botão "+", mesmo movimento de gaveta). **"Renomear programa" NÃO empilha** — segue um por vez (regra de 1 programa marcado por renomeio). *(revisado 2026-06-17)*
- **Todos os pares usam o mesmo conjunto de programas marcados** — não há seleção de programas por par.

##### Como entra na Receita
- O conjunto de pares vira **1 cartão agrupado** (ex: *"3 trocas · N programas"*), expansível para mostrar cada par (G54→G55, T01→T02, H01→H02). *(decisão 2026-06-17)*
- Editar o cartão reabre todos os pares no compositor; excluir remove o grupo inteiro (com toast Desfazer).

#### Aba 2 — Inserir bloco
Campos:
- Textarea "Bloco a inserir (uma instrução por linha)"
- Posição: "Abaixo da 1ª ocorrência de [código]" ou "Abaixo da linha Nº [n]"
  - A opção "linha Nº" exibe aviso: "a linha pode variar entre programas"
- **Prévia:** sim — mostra um trecho do 1º programa marcado com o bloco já inserido na posição-âncora, para conferência antes de adicionar. Se a âncora não existir no arquivo, a prévia avisa e o botão fica bloqueado. *(decisão 2026-06-17)*
- **Modelos salvos:** adiado para fase futura — não implementar agora. *(decisão 2026-06-17)*
- **Empilhar blocos (botão "+") *(decisão 2026-06-17)*:** a aba aceita **vários blocos de uma vez** — cada bloco (textarea + posição-âncora) num cartãozinho, com botão **"+"** à direita que duplica o bloco no mesmo movimento de gaveta da Aba 1. Cada bloco tem ✕ para remover e é editável. Validação por bloco (bloco incompleto/sem âncora válida não conta); 1 bloco válido + 1 programa marcado habilita. Todos usam o mesmo conjunto de programas marcados e viram **1 cartão agrupado** na Receita.

#### Aba 3 — Renomear programa
Campos:
- **Prefixo** (texto livre, opcional)
- **Começar em Nº** (inteiro)
- Programa selecionado (automaticamente o único marcado)
- **Novo nome:** pré-preenchido com `prefixo+número`; extensão original exibida ao lado, fixa e não editável

> **Ajuda visual do prefixo (decisão 2026-06-17 — o termo confundia o operador):** abaixo dos campos,
> mostrar um **exemplo ao vivo** que reage ao que está sendo digitado, deixando claro que prefixo é o
> "texto fixo na frente" e o número é a parte que muda:
>
> ```
>   Prefixo: PECA_     Começar em Nº: 10
>   Exemplo:  PECA_10.nc · PECA_11.nc · PECA_12.nc …
>             └──┬──┘└┬┘
>            prefixo número (incrementa)
> ```
>
> O exemplo se atualiza conforme o operador digita o prefixo/número; sem prefixo, mostra `10.nc · 11.nc …`.
> Texto curto de apoio: *"O prefixo é o texto fixo no começo do nome; o número muda a cada programa."*

Regras:
- Só habilita com **exatamente 1** programa marcado.
- Nome não pode conter `\ / : * ? " < > |`
- Ao adicionar: número incrementa sozinho; programa sai da seleção (auto-desmarcar).
- Se nome digitado terminar em dígitos: próximo número continua a partir dele.
- Nome repetido entre cartões: conflito âmbar que **bloqueia publicação**.
- Colisão com arquivo já existente no disco: também bloqueia.

#### Aba 4 — Remover código
Campos:
- **Código:** o código a remover (autocomplete)

Comportamento:
- Remove **apenas o código informado** da linha — preserva o resto da linha.
- Linhas que ficarem vazias após a remoção são apagadas.
- Mesma mecânica do "Substituir código" com destino vazio.
- A aba tem **só o campo "Código"** (não exibe campo "Para"). É a forma explícita e enxuta de remover; o "Substituir com destino vazio" continua existindo na Aba 1 como caminho alternativo. *(decisão 2026-06-17)*
- **Empilhar remoções (botão "+") *(decisão 2026-06-17)*:** a aba aceita **vários códigos de uma vez** — cada código a remover num cartãozinho com botão **"+"** à direita (mesmo movimento de gaveta da Aba 1), ✕ para remover, editável. Validação por item; 1 código válido + 1 programa marcado habilita. Todos usam o mesmo conjunto de programas marcados e viram **1 cartão agrupado** na Receita. A prévia/aviso do "que será retirado" (abaixo) lista por código empilhado.

##### Remoção de palavra de endereço (letra + valor) *(decisão 2026-06-17)*
> **Problema que resolve:** códigos como `S` (rotação), `F` (avanço), `T`, `H`, `D` vêm **colados a
> um valor que muda em cada programa** (`S2000`, `F300`...). Hoje o operador teria que caçar cada
> `S` na busca, um a um. Aqui ele informa só a letra e o app remove o token inteiro.

- Se o operador informa **só a letra de endereço** (ex: `S`), o app remove a **letra + o valor numérico colado a ela** como uma unidade (ex: encontra `S2000` → remove `S2000` inteiro; encontra `S1500` em outro programa → remove `S1500`).
  - O valor inclui **sinal e decimais** quando houver (ex: `F2.5`, `S-100` removidos por completo).
- Se o operador informa um **token completo** (ex: `S2000` ou `M09`), remove **apenas aquela ocorrência exata** (não mexe em `S1500`).
- Códigos **sem valor variável** (ex: `M09`, `G28`) continuam removidos como token exato — comportamento inalterado.
- **Aviso/prévia obrigatória:** antes de confirmar, o app mostra **o que será retirado junto** — como o valor difere entre programas, lista por programa (ex: *"Será removido: S2000 (02170) · S1500 (02171) · S3000 (02172)"*). Aparece na prévia da aba e/ou na Janela de Revisão (§5.6). Dá ao operador a chance de conferir que não vai apagar algo indevido.
- Respeita a borda CNC do matcher (`S` não casa dentro de outra coisa indevida) — a captura é "letra de endereço + número imediatamente seguinte".

---

### 5.3 Receita (lista de alterações)

#### Cartão de alteração
Conteúdo:
- Número sequencial `[NN]`
- Resumo da alteração
- Escopo: "N programas" (clicável — abre acordeão)
- Ações: **Editar** / **Duplicar** / **Excluir**

**Ao clicar Editar:**
- Reabre os campos no compositor com dados pré-preenchidos.
- Banner aparece no compositor: "Atualizando alteração X"
- Botão "Adicionar alteração" vira "Atualizar"
- Ao **cancelar** a edição: o compositor **limpa** (volta ao estado vazio/padrão), some o banner "Atualizando alteração X" e o botão volta a ser "Adicionar alteração". O cartão original permanece intacto. *(decisão 2026-06-17)*

**Ao clicar Duplicar:**
- Cria um **novo cartão idêntico** ao original (mesma alteração e mesmo escopo de programas), inserido logo abaixo; os demais são renumerados. Útil para variar levemente uma alteração já montada. *(decisão 2026-06-17)*

**Ao clicar Excluir:**
- Remove o cartão **direto** (sem modal) e mostra toast **"Alteração removida — Desfazer"** por ~5 s. Demais cartões são renumerados. *(decisão 2026-06-17)*

#### Acordeão de programas (dentro do cartão)
- Clique em "N programas" expande a lista de arquivos daquela alteração.
- Cada linha: Nome | Data | Tamanho | Botão lixeira.
- Botão lixeira: remove o arquivo daquela alteração (não do disco).
- Ao recolher: arquivos removidos (riscados) são confirmados como removidos da alteração.
- Ao remover o **último** programa: o cartão vira **órfão imediatamente** (fundo âmbar, bloqueia Executar) — feedback na hora, sem esperar recolher o acordeão. *(decisão 2026-06-17)*

#### Cartão órfão (sem programas)
- Fundo âmbar.
- Ícone ⚠ visível.
- Texto explicando o problema.
- 2 botões inline: **"Atribuir marcados"** e **"Remover alteração"**.
- **Bloqueia o botão "Executar alteração"** enquanto existir.
- Cor âmbar **nunca é o único sinal** — ícone e texto são obrigatórios.

#### Conflito entre cartões
- Dois cartões com o mesmo código de origem: ambos ficam âmbar com "▲ Conflito".
- Duas renomeações com o mesmo nome final: bloqueiam publicação.
- Chip no painel mostra "⚠ N conflitos".

---

### 5.4 Painel de Programas

#### Conceito: espelho ao vivo da pasta configurada
- A pasta está pré-configurada (configuração do app).
- A lista abre diretamente com os arquivos da pasta — sem "abrir pasta" a cada uso.
- Qualquer mudança na pasta (arquivo novo, removido, renomeado) reflete **automaticamente**.
- No app: `QFileSystemWatcher` + `settings_store` (pasta configurada).

#### Estrutura da lista
- Colunas: ☐ (caixinha) | Nome | Modificado | Tamanho | **botão "Editor 2D"**
- Linha marcada = barra verde = arquivo no escopo da operação.
- Arquivo novo que entrar na pasta: **entra desmarcado**.

#### Botão "Editor 2D" (por linha) *(decisão 2026-06-17)*
- Rótulo: **"Editor 2D"** (antes "Editar"). Abre **aquele arquivo** no Editor 2D.
- A abertura usa a **transição em slide lateral** que dá sensação de "mesmo ambiente" — ver §6 "Transição Lote ↔ Editor 2D".

#### Prévia rápida em hover *(decisão 2026-06-17 — eleva percepção de valor)*
> Resolve ~90% das dúvidas de "só preciso conferir a linha/código certo" **sem sair do Lote**.

- **Gatilho:** passar o mouse sobre a linha do programa (estilo prévia das abas na barra do Windows). Abre um **popover flutuante** após pequeno atraso (~400 ms) e some ao tirar o mouse.
- **Conteúdo:** as **primeiras 15 linhas** do arquivo, em fonte mono, **somente leitura**.
- **Ação:** um link/botão pequeno **"Abrir no Editor 2D"** dentro do popover, para quem quiser editar de verdade (dispara a mesma transição em slide).
- Se o arquivo tiver menos de 15 linhas, mostra o que houver; se estiver indisponível, mostra aviso curto no lugar.
- Não interfere na seleção (caixinha) nem no foco da lista.

#### Seleção
- Modelo: **checkbox por linha** (estado único).
- Caixinha marcada + barra verde = no escopo.
- O escopo é compartilhado com a tela Verificar (mesma marcação).
- **Marcar todos / Desmarcar todos:** sim — botão no topo da lista que alterna entre marcar e desmarcar tudo (respeita o filtro de busca ativo: marca só os visíveis). *(decisão 2026-06-17)*
- **Tecla Espaço:** marca/desmarca o item com foco. *(decisão 2026-06-17)*

#### Busca e navegação
- **Campo de busca (cabeçalho):** filtra a lista ao digitar.
- **Type-ahead (digitar sem clicar no campo):** pula para o arquivo sem filtrar — coexiste com a busca, não conflita.
- **Botão "Voltar ao topo":** aparece quando há muitos arquivos (scroll abaixo de N linhas).
- A busca é **case-insensitive** (ignora maiúsculas/minúsculas). *(decisão 2026-06-17)*
- A busca filtra por **"contém"** (substring em qualquer parte do nome). *(decisão 2026-06-17)*

#### Sincronia ao vivo — comportamento em mudanças externas
| Evento externo | O que acontece na lista |
|---------------|------------------------|
| Arquivo novo entra na pasta | Aparece na lista, **desmarcado** |
| Arquivo marcado é removido da pasta | Desmarcado e some; contador cai; aviso discreto: *"1 programa marcado saiu da pasta"* |
| Arquivo marcado tem nome alterado fora do app | Tratado como o antigo saindo (desmarca e some, com o mesmo aviso discreto) e o novo nome entrando **desmarcado** — o app não tenta adivinhar que é o mesmo arquivo. *(decisão 2026-06-17)* |
| Alteração fica sem nenhum programa após remoção | Cartão vira órfão (âmbar, bloqueia Executar) |

#### Estados do painel
| Situação | O que aparece |
|----------|--------------|
| Pasta não configurada | Botão "Escolher pasta" (estado vazio com ação) |
| Pasta vazia | "Nenhum programa nesta pasta" |
| Pasta inacessível / rede caiu | Faixa de erro "Pasta indisponível — verifique a conexão" + botão "Tentar de novo". **Seleção é preservada.** |
| Muitos arquivos (com scroll) | Botão "Voltar ao topo" aparece |

---

### 5.5 Rodapé e Botão Executar

- **Contador de escopo:** "N marcados · N alterações" (fonte mono grande). Atualiza em tempo real.
- **Botão "Executar alteração"** (laranja #E85D04).
- **Quando desabilitado:** texto visível ao lado explicando o motivo (não só tooltip):
  - "Falta marcar 1 programa"
  - "Alteração 2 sem programas"
  - "Nome repetido na alteração 3"
  - "Nenhuma alteração criada"

#### Condições para habilitar
- Ao menos 1 alteração na Receita.
- Nenhuma alteração órfã (sem programas).
- Nenhum conflito de nome em renomeações.
- Sem **conflito real** de mapeamento (definição revisada abaixo).

#### Regras de conflito — REVISADAS *(decisão 2026-06-17)*
> **Correção de falso-positivo.** O sistema marcava conflito (mudança de cor/aviso) quando o mesmo
> código de origem ia para destinos diferentes em **programas diferentes** — mas isso é **exatamente
> o uso pretendido** (ex: `T01→T02` no prog1, `T01→T03` no prog2). **Não é conflito.**

**O escopo do conflito é por PROGRAMA (por arquivo), nunca global pelo lote.**

- ✅ **Não é conflito (uso legítimo):** mesmo origem → destinos diferentes em **programas diferentes**.
  Ex: `T01→T02` aplicado ao prog1 e `T01→T03` aplicado ao prog2. **Sem aviso, sem cor.**
- ⚠️ **Conflito real (ambíguo):** o **mesmo código de origem** mapeado para **dois destinos diferentes
  dentro do MESMO programa** (ex: duas alterações dizem, para o prog1, `T01→T02` e `T01→T03`). Aí o app
  não sabe qual aplicar → avisa em âmbar **só nos programas afetados**.
  - Continua **não bloqueando**: a **ordem dos cartões** decide (o último vence) e o operador pode "Executar mesmo assim".
- 🚫 **Bloqueia de fato (inalterado):** nome de programa repetido entre renomeações e colisão de arquivo no disco.

> Itens que **deixam de gerar aviso**: origem duplicada entre programas distintos; mesma origem com destinos diferentes desde que em arquivos diferentes. Reavaliar todas as marcações de "conflito" do app/mockup contra estas regras (dívida de sincronia).

---

### 5.6 Janela de Revisão (barreira consciente)

Abre ao clicar "Executar alteração". É um modal.

#### Conteúdo do modal
1. **Resumo:** faixa verde com número grande de alterações totais + texto descritivo.
   - Se total = 0 e sem renomeações: faixa âmbar "Nenhuma alteração encontrada".
2. **Avisos:** conflitos **reais** (ver "Regras de conflito" em §5.5 — só ambiguidade dentro do mesmo programa) e alterações sem efeito. Não exibir aviso para origem repetida entre programas diferentes.
3. **Um cartão por alteração:** detalhes do impacto com exemplo real (linha original → linha nova).
4. **Linha de segurança:** "🛡 Ao executar: gravação atômica + conferência dupla SHA-256 — o arquivo nunca fica parcial. Sem cópia de backup."
5. **Rodapé fixo (não rola):** repete o veredito + botão de executar separado e destacado.

#### Botão de gravar (barreira)
- Fica **separado e destacado** no rodapé do modal.
- Exige **clique deliberado** — sem digitação de confirmação, sem checkbox.
- Com conflito de troca: vira âmbar "Executar mesmo assim — …"
- Com nome repetido/colisão: **bloqueado** "Corrija os nomes para executar".
- Sem alterações: "Nada a executar".

#### Após execução
- Modal de progresso: barra de andamento + etapa atual.
- Ao concluir: "Executado ✓" + resumo + botões "Ver no Histórico" e "OK — novo lote".
- **Sem "Desfazer" após publicação.** Como o app grava direto nos arquivos sem backup, oferecer desfazer seria enganoso. A conclusão mostra "Executado ✓" + resumo + botões "Ver no Histórico" e "OK — novo lote". *(decisão 2026-06-17)*
  - **Exceção explícita:** o toast de "Desfazer" descrito em §10.1 (ações reversíveis como excluir alteração) **não se aplica** aqui — a conclusão da publicação usa o modal de resultado acima, nunca um toast de desfazer.

#### Fechar o modal sem executar
- Botão ✕, clique fora ou Esc: fecha sem gravar nada.
- **Exceção:** modal de progresso em andamento **não fecha** (evitar arquivo parcial).

---

## 6. Editor 2D *(antiga "Tela Editor")*

### Layout
- Duas áreas: **faixa de arquivos** (esquerda, ~200px) + **editor** (restante — tela quase cheia).
- Clicar num arquivo na faixa: troca o arquivo aberto sem sair da tela.
- Abrir pelo Lote: usa a **transição em slide lateral** (abaixo) e já abre o arquivo clicado.

### Transição Lote ↔ Editor 2D *(decisão 2026-06-17 — "mesmo ambiente")*
> Objetivo: ao abrir o Editor 2D a partir de um programa do Lote, **não pode dar a sensação de
> "fui para outra tela"**. O operador muitas vezes só quer conferir a linha/código certo e voltar.

- **Animação:** slide **lateral** — o Lote desliza saindo para a esquerda e o Editor 2D entra pela direita (e o inverso ao voltar). ~**220 ms, ease-out**. Substitui a troca instantânea do `QStackedWidget` **apenas neste par** de telas.
- **Botão "Voltar":** ao entrar no Editor 2D vindo do Lote, o acesso "Editor 2D" **se transforma em "← Voltar"**; clicar volta ao Lote com o slide inverso.
- **Estado preservado:** ao voltar, o Lote reaparece **exatamente como estava** (scroll, seleção/escopo, Receita, aba do compositor). Nada é perdido.
- **No app (Qt):** animar com `QPropertyAnimation` sobre as posições dos dois widgets (ou um container deslizante) — o `QStackedWidget` puro não anima, então este par recebe tratamento dedicado.
- Abertura do Editor 2D pelo **menu** (não pelo Lote) segue troca normal de tela (sem "Voltar" contextual).

### Cabeçalho do arquivo
- "Editando `NOME.NC`" (fonte mono)
- Selo "● alterações não salvas" em laranja — visível **só quando há alterações pendentes**
- Aviso permanente: **"⚠ salva direto, sem cópia"**
- Botões: ↶ (Desfazer) · ↷ (Refazer) · "Salvar como…" · "Salvar" (verde)
- Botão Salvar: **desabilitado** sem alterações; **habilitado** ao 1º edit; volta a desabilitado após salvar.

### Barra de busca e substituição (nova — C7)
- Campo de busca + contador "i/N" + setas ‹ › para navegar entre ocorrências.
- Botão "Substituir" (substituição única na ocorrência atual).
- Botão "Substituir todos".
- Escolher o código ou abrir o arquivo **já reconta** as ocorrências — sem botão de varredura manual.
- Ocorrência atual: realce mais forte. Demais ocorrências: realce amarelo padrão.
- A barra de busca fica **sempre visível** (faixa fixa acima do editor); **Ctrl+F** apenas dá foco no campo de busca. *(decisão 2026-06-17)*
- **"Substituir" avança automaticamente** para a próxima ocorrência após substituir. *(decisão 2026-06-17)*

### Área "Inserir bloco" (separada da barra de busca)
- É um **painel colapsável** dentro da própria tela do Editor 2D (abre/fecha sem tirar o operador do contexto). *(decisão 2026-06-17)*
- Proteção: se o código-âncora não existe no arquivo, prévia avisa e botão fica bloqueado.

### Área de aviso
- Altura **fixa** — não empurra o layout quando vazia.
- Mostra mensagens contextuais do Editor 2D: âncora inexistente para inserir bloco, "0 ocorrências encontradas" na busca, arquivo somente-leitura/indisponível, ou colisão ao "Salvar como…". Vazia (mas com a altura reservada) quando não há aviso. *(decisão 2026-06-17)*

### Botão "Salvar" — posicionamento (mudança C7)
- Fica em **barra própria colada acima da caixa de texto**, alinhado à esquerda.
- "Salvar como…" e os botões ↶ ↷ continuam no cabeçalho.

### Toast após salvar
- Aparece no rodapé após salvar com sucesso: cor verde, texto "Salvo", botão **"Desfazer"**.
- "Desfazer": restaura o conteúdo ao estado antes do save e reabilita o botão Salvar.
- Toast desaparece automaticamente após **~5 segundos** se não for usado.

### Guarda de alterações não salvas
- Ao trocar de arquivo na faixa com alteração pendente: diálogo "salvar antes de trocar?" com **Salvar / Descartar / Cancelar**.
- Cancelar: mantém o editor no arquivo atual sem perda.

### Indicadores de estado
- Bolinha laranja no nome do arquivo na faixa lateral: alteração não salva.
- Bolinha laranja no item "Editor" da gaveta: a mesma condição.
- Ambas somem ao salvar ou descartar.

### Salvar como…
- Modal com: extensão (.nc/.txt/.tap/.iso/.min/.mpf) + codificação (UTF-8, UTF-8 c/ BOM, ANSI) + quebra de linha (CRLF/LF) + prévia.
- Default: formato original do arquivo preservado.
- Salvar como não afeta o Salvar normal.

### Gravação
- Atômica: grava `.tmp` e renomeia.
- Preserva codificação/BOM/EOL original.
- Conferência SHA-256 pós-escrita.

---

## 7. Códigos de edição *(biblioteca de reuso — antiga "Tela Códigos")*

> **Pós split de 2026-06-17:** isto é a biblioteca de **Códigos de edição** — códigos/blocos que
> o operador salva para reusar nas edições; alimenta o autocomplete do Compositor e do Editor 2D.
> **Deixou de ser item de menu**: passa a ser acessada por **botão rápido e bem visível dentro do
> Editor em Série**. Não confundir com a **Biblioteca de Código ISO** (seção 7.1), que é referência
> de comandos e é independente desta.

### Estrutura (C2 — pós redesign)
- **Seção "Códigos":** lista de códigos simples (ex: M09, G28).
- **Seção "Blocos":** lista de blocos de código (múltiplas linhas).
- Campo de busca/filtro no topo (filtra nas duas seções simultaneamente).

### Linha de cada item
- Código + Descrição + botão **Editar** + botão **Excluir**.
- Editar: abre diálogo pré-preenchido com os dados do código.
- **Excluir:** remove direto e mostra toast **"Removido — Desfazer"** por ~5 s (sem modal). *(decisão 2026-06-17)*

### Adicionar novo código
- Botão **"+ Adicionar"** **expande um campo inline** no topo da lista (não abre modal) — adição rápida sem sair da tela. *(decisão 2026-06-17)*
- Campos: Código + Descrição + Bloco (opcional — se preenchido, o item aparece na seção "Blocos").

### Autocomplete nos campos de código do app
- Os códigos desta biblioteca (Códigos de edição) alimentam o autocomplete do Compositor e do Editor 2D.
- **"★ Frequentes":** sim, a frequência de uso é rastreada para ordenar os mais usados no topo do dropdown pesquisável. *(decisão 2026-06-17)*

---

## 7.1 Biblioteca de Código ISO *(referência — nova, split de 2026-06-17)*

> Tela **independente** dos "Códigos de edição" (seção 7). Fica no menu, grupo **REFERÊNCIA**.

- **Propósito:** referência de **todos os G/M e funções de cada comando** (consulta, não reuso de edição).
- Conteúdo: código (ex: G00, M03) + nome/função + descrição do que faz. Apenas leitura/consulta nesta fase (curadoria do conteúdo a definir depois).
- **Não alimenta** o autocomplete das edições (isso é papel da biblioteca de Códigos de edição).
- Busca: mesma regra global — case-insensitive, por "contém".
- Estado inicial pode ser **"Em breve"** até o conteúdo ISO ser semeado. *(decisão 2026-06-17)*

---

## 8. Histórico *(acesso discreto dentro do Editor em Série)*

> **Pós split de 2026-06-17:** Histórico **deixou de ser item de menu**. É acessado por um
> link/ícone **discreto** dentro do Editor em Série (sem destaque). Abre como painel/overlay.

### Estrutura
- Uma linha por publicação: **data/hora · pasta · resumo** (ex: "17/06 14:32 · /PECAS · 3 alterações em 12 programas"). *(decisão 2026-06-17)*
- **Limite/paginação:** exibe as **últimas 100 entradas**; rolagem carrega mais (scroll infinito), sem paginação numerada. *(decisão 2026-06-17)*
- **Expandir entrada:** sim — clique expande para mostrar o detalhe (cartões/alterações daquela publicação e arquivos afetados). *(decisão 2026-06-17)*

### Persistência (C6)
- Histórico salvo em JSON ao fechar o app. Carregado ao abrir.
- **Local do JSON:** `%APPDATA%/FlowNC/historico.json` (pasta de dados do usuário no Windows) — não na pasta do app (que pode ser somente-leitura) nem na pasta dos programas. *(decisão 2026-06-17)*
- **JSON corrompido:** o app não quebra — registra o erro, **renomeia o arquivo para `.corrompido`** e começa um histórico novo vazio, avisando o operador com toast. *(decisão 2026-06-17)*

---

## 9. Verificador em Lote *(antiga "Tela Verificar")*

### Conceito
- Escopo: programas **marcados** no Lote (mesmo estado de seleção, compartilhado).
- Operador informa quais códigos quer checar.
- App varre os arquivos e exibe relatório.

### Estrutura
- Área de chips de código: operador digita ou seleciona códigos a checar (ex: M09, G28).
- Botão "Verificar".
- Tabela de resultado: Código | Arquivo | Presente/Ausente | Quantidade.

### Comportamento
- A verificação roda **só ao clicar "Verificar"** (não automática ao mudar chips) — evita varreduras repetidas e dá controle ao operador. *(decisão 2026-06-17)*
- **Nenhum programa marcado:** botão "Verificar" desabilitado com tooltip "Marque ao menos 1 programa no Editor em Série"; a tabela mostra estado vazio orientando a marcar. *(decisão 2026-06-17)*
- **Export do relatório:** adiado para fase futura — não implementar agora. *(decisão 2026-06-17)*

---

## 10. Componentes Globais

### 10.1 Toast

- Aparece no rodapé da tela.
- Verde: sucesso. Âmbar: alerta.
- Pode conter **um botão de ação** (ex: "Desfazer").
- Desaparece automaticamente após **~5 segundos**.
- Clique no botão de ação executa e fecha o toast.
- Novo toast com outro visível: **substitui** o anterior (o novo toma o lugar; não empilha nem enfileira). *(decisão 2026-06-17)*

### 10.2 Modal

- Fecham com: ✕, clique fora da área do modal, ou tecla **Esc**.
- **Exceção:** modal de progresso em andamento não fecha.
- Botão primário sempre à direita.
- Botão de perigo em vermelho ou âmbar.
- Overlay do fundo: **slate escuro a ~55% de opacidade, sem desfoque** (desfoque pesa no Qt). Foca o modal sem custo de performance. *(decisão 2026-06-17)*

### 10.3 Dropdown Pesquisável

- Abre com campo de busca já focado.
- Clique fora fecha.
- Seleção de item fecha o dropdown.
- Seção "★ Frequentes" no topo (5 mais usados).
- Texto visível: só o código. Descrição aparece em tooltip ao passar o mouse.
- "★ Frequentes" são contados **globalmente** (um único ranking de uso, válido em qualquer tela). *(decisão 2026-06-17)*

### 10.4 Botão de Ação (ActionButton)

- Componente único reusado em cartões, lista e biblioteca.
- Variantes: padrão (neutro) · perigo (vermelho/âmbar) · primário (laranja — só "Executar alteração").
- Sempre ícone + texto.
- Estado desabilitado: cinza, sem cursor pointer.

### 10.5 Estados Vazios

- Toda área/lista vazia tem: ícone ilustrativo + título + texto-guia + botão de ação.
- Nunca exibir área em branco sem orientação.

### 10.6 Linha de Programa (componente único — C4)

Componente reutilizado em todos os lugares que listam arquivos (Painel de Programas, acordeão da Receita, tela Verificar).

- Colunas: ☐ (caixinha) | Nome (mono) | Modificado | Tamanho | Ação
- Divisória de 1px entre linhas.
- Ação varia por contexto: lixeira no acordeão, nada no Verificar, etc.

---

## Vocabulário

| Usar | Não usar | Onde |
|------|----------|------|
| alteração | edição | tela Lote (qualquer elemento visível) |
| Adicionar alterações ao lote | Adicionar Edições / Adicionar ao lote | botão do compositor (plural — pode levar vários pares) |
| Executar alteração | Conferir lote / Publicar | botão do rodapé |
| Remover alteração | Deletar edição | ação no cartão |
| alteração órfã | edição sem programa | aviso no cartão |
| edição | alteração | Editor 2D (contexto de edição de texto) |

---

## Responsividade

Alvo: 1280px a 1920px.

**Breakpoints e o que muda em cada um** *(decisão 2026-06-17)*:

| Faixa | O que muda |
|-------|-----------|
| **≥ 1600px (confortável)** | Layout pleno; gaveta pode ficar aberta sem apertar o conteúdo; densidade normal. |
| **1280–1599px (padrão)** | Listas em densidade compacta (menos padding por linha); gaveta abre em modo PUSH; splitter favorece a coluna esquerda; barra de progresso continua fina. |
| **< 1280px (mínimo)** | Gaveta vira overlay (flutua por cima ao abrir, em vez de empurrar); colunas respeitam o mínimo de 320px e, se não couber, a coluna direita (Programas) colapsa atrás de um botão "Programas". |

- Rodapé sempre fixo na base da tela.

---

## Atalhos de Teclado

| Atalho | Ação |
|--------|------|
| Ctrl+B | Abre/fecha a gaveta de navegação |
| Ctrl+1 | Edições em Lote |
| Ctrl+2 | Editor 2D |
| Ctrl+3 | Verificador em Lote |
| Ctrl+0 | Dashboard |
| Espaço | Marca/desmarca programa com foco no Painel de Programas |
| Del | Remove alteração com foco na Receita |
| Ctrl+F | Foca a barra de busca no Editor 2D *(barra é sempre visível; só dá foco)* |
| Ctrl+S | Salva no Editor 2D *(equivale ao botão Salvar; desabilitado sem alterações)* |
| Esc | Fecha modal/dropdown/flyout aberto |

> Atalhos `Ctrl+1..3/0` seguem a nova ordem do menu; itens de FERRAMENTAS/REFERÊNCIA são acessados pelo menu (sem atalho numérico nesta fase).
> **Ctrl+B no Qt:** sem colisão padrão conhecida com os widgets usados — confirmado seguro para alternar a gaveta. *(decisão 2026-06-17)*

