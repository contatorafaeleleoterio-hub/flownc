# Guia de Interações — FlowNC

**Versão: 3.0.0** · Última atualização: 2026-06-25

> Comportamentos, estados, transições e regras de ação da interface — **alinhado ao contrato** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (refinado aprovado 24/06/2026). Tokens/componentes: `docs/_canonico/03-DESIGN-SYSTEM.html`.
>
> **Onde divergir do mockup, o mockup vence.** Este guia detalha o *como funciona*; a estrutura visual e os estados estão no mockup. Antes de implementar um elemento, confira-o no mockup; recorra aqui para a regra de interação.
> Campos marcados com `⚠ A DEFINIR` não têm decisão tomada — não implementar sem aprovação.
>
> **Como funciona por dentro:** a tela é HTML real rodando no app; cada ação chama um método da ponte Python (`flownc/ui/web_bridge.py`) e a tela se redesenha a partir do estado devolvido — importar → `importPrograms`, escolher pasta → `pickFolder`, montar edição → `createEdit`, conferir → `runCheck`, **Executar** → `publish`, verificar → `runVerify`, editar/salvar G-code → `openEditor`/`saveEditor`. Mapa completo em `07-ARQUITETURA.md`.
>
> **⚠ Isso é a lista de métodos, não um fluxo obrigatório (esclarecido em 04/08/2026).** O trabalho real são **seis caminhos disparados por evento** (`14-ROTINA-REAL-DO-OPERADOR.md` §2.2, decisão `08-DECISOES.md` `#18`). Três deles **não chegam a `createEdit` nem a `publish`**: **A** (nada a fazer), **B** (correção pontual direto no Editor 2D) e **C** (só conferir e sair). Terminar sem publicar é **resultado legítimo** — nenhum estado de UI pode tratar isso como trabalho abandonado.

---

## 📌 Regra de versionamento (obrigatória)
> A cada mudança neste documento, atualize **Versão** + **Última atualização** + uma linha no histórico. Formato **MAJOR.MINOR.PATCH**.

### Histórico de versões
| Versão | Data | Mudança |
|--------|------|---------|
| 3.0.0 | 2026-06-25 | **Reescrito para o fluxo do contrato.** Removido todo o fluxo antigo (stepper/barra de progresso, "Receita" como lista separada, 2 colunas + splitter, prévia em hover, transição slide entre telas, cabeçalho "só logo 56px", botão "+ Adicionar ao lote"). Fluxo atual: editor de lote no topo (4 abas + **Executar**), edições como **chips na linha de cada programa**, **painel direito deslizante** (Editar G-code / Importar pasta), rodapé de resumo. |
| 2.0.0 | 2026-06-25 | Reenquadrado como referência subordinada ao contrato; refs renumeradas. |
| 1.8.0 | 2026-06-17 | (histórico do fluxo anterior — ver git) |

---

## 1. Princípios de Interação

| # | Princípio | Na prática |
|---|-----------|-----------|
| P1 | **Um número, uma fonte** | Nenhum contador estimado. Números só após varredura real (conferência simula a publicação). |
| P2 | **Nome do botão = efeito exato** | "Executar" só executa; o Verificador só confere, nunca grava. |
| P3 | **Cor nunca é o único sinal** | Seleção = caixinha marcada; aviso = ícone + texto. Daltônicos incluídos. |
| P4 | **Botão desabilitado explica o porquê** | Texto/tooltip visível quando bloqueado. |
| P5 | **Laranja = ação** | Laranja `#E85D04` (`--accent`) marca a ação: CTA "Executar", aba ativa, item de menu ativo, chip de substituição. O azul da marca só aparece em **anel de foco**. |
| P6 | **Estado vazio nunca é tela morta** | Toda área vazia tem ícone + texto-guia + ação. |
| P7 | **Gravação = gesto deliberado** | Nunca gravar por acidente: "Executar" abre o modal de confirmação antes de qualquer escrita em disco. |
| P8 | **Vocabulário único** | "alteração/edição planejada" no Lote; "editar rápido" no painel de G-code. Ver [Vocabulário](#vocabulário). |

---

## 2. Tokens de comportamento

- **Cor de ação:** laranja `#E85D04` (claro) / `#F26511` (escuro) com texto escuro `--on-accent`. Neutros = slate frio. Semânticos: verde (ok), dourado/âmbar (atenção), vermelho (erro), azul (info). Foco = anel azul (`--ring`).
- **Tipografia:** IBM Plex Sans (interface) + IBM Plex Mono (códigos/nomes/números), embutidas, offline.
- **Animações:** gaveta abre/fecha em **160 ms ease-out** (corta sob `prefers-reduced-motion`); painel direito desliza da borda; listas/expansões usam `slideDown` curto. Troca de tela é instantânea (CSS/JS: alterna a classe `.screen.active`; no fallback Qt era `QStackedWidget`).

---

## 3. Gaveta de navegação (`.sbnav`)

Menu lateral retrátil, princípio "lugares, não modos".

### Estados
| Estado | Visual | Como chegar |
|--------|--------|-------------|
| **Aberta** | Painel lateral empurra o conteúdo (PUSH, não flutua); ícone + rótulo, com títulos de seção em cinza. | Padrão / clique no toggle / Ctrl+B |
| **Recolhida** | Só ícones (rail estreito); rótulos somem. | Clique no toggle (`.sbnav-toggle`) / Ctrl+B |

### Comportamento
- **Abrir/fechar só por clique no toggle ou Ctrl+B** — nunca por hover.
- **Clique num item navega e a gaveta permanece** (sidebar persistente; auto-fechar é de mobile, descartado).
- **Item ativo:** fundo laranja (`--accent`) com texto escuro.
- Estado lembrado entre sessões (`QSettings` / `localStorage`).
- Logo oficial (`logo_flownc.png`) só aqui (`.sbnav__brand`) — nunca texto puro nem marca recriada.

### Estrutura (do contrato)
Telas **ativas:** **Painel** · **Edições em Lote** · **Editor 2D** · **Verificador em Lote**.
Itens **"em breve" (desabilitados, opacos):** Ferramentas (Calc. Massa, Calc. Trig., Calc. de Parâmetros, Conversão de Arquivo) e Referência (Biblioteca ISO, Tabelas, Materiais, Roscas). Clique mostra só "disponível em breve" — sem tela, sem lógica.

> A biblioteca de **Códigos de edição** (reuso/autocomplete) e o **Histórico** são acessados **dentro de Edições em Lote**, não como itens de menu.

---

## 4. Barra superior (`.topbar`, 54px)

Presente em todas as telas. Conteúdo: marca + **título da tela** (`.topbar__screen`) + **caminho/breadcrumb** (`.topbar__crumb`) + **chip da pasta lembrada** (`.topbar__folder`) + ações de ícone (`.tb-ic`).
- **Sem** seletor de configuração e **sem** chip de backup no topo — a configuração ("Salvar modelo") mora no editor de lote; o app não usa backup.
- Em ≤1080px o breadcrumb some; em ≤1280px o chip de pasta encurta.

---

## 5. Tela "Edições em Lote"

Layout em três faixas empilhadas + painel deslizante:
1. **Editor de Lote** (cartão no topo) — monta a alteração.
2. **Área de trabalho** (`.lote-work`) — Explorer dos programas, com as edições como **chips na linha**.
3. **Rodapé de resumo** (`.resumo-bar`) — contadores + "Abrir no Verificador" + **Executar**.
4. **Painel direito deslizante** (`.side-panel`) — Editar G-code ou Importar pasta.

### 5.1 Editor de Lote (`.lote-editor`)
Cartão no topo com **quatro abas segmentadas** (`.segb`): **Substituir · Inserir · Renomear · Remover**. A aba ativa é laranja. À direita do cabeçalho fica **"Salvar modelo"** (salva a configuração da aba para reuso). A ação da aba aplica a edição aos **programas marcados**, anexando os chips correspondentes às linhas deles.

- **Estado `await-import`:** quando ainda não há pasta/programas, o corpo do editor fica atenuado e a área de trabalho mostra o estado vazio com a ação de importar. *(O texto do estado vazio não deve pressupor intenção de editar: nos caminhos A e C o operador chega sem nada para alterar — `08-DECISOES.md` `#18`.)*

#### Regra dos campos de código (todas as abas)
- Aceitam qualquer valor digitado — não exigem que o código esteja na biblioteca.
- A biblioteca de Códigos de edição aparece como **autocomplete** (CodeCombo `.cc`, pesquisável, "★ frequentes" no topo).
- Código fora da biblioteca: opção inline **"Salvar 'XXX' na biblioteca?"** — salva direto (descrição vazia, editável depois) e confirma com toast, sem diálogo.

#### Aba Substituir
- Campos por par: **De** (origem) e **Para** (destino). Destino vazio **não** remove — remoção é escolha explícita (aba Remover).
- Pode empilhar vários pares para aplicar aos mesmos programas de uma vez.

#### Aba Inserir
- Bloco a inserir (uma instrução por linha) + posição-âncora ("abaixo da 1ª ocorrência de [código]" ou "abaixo da linha Nº [n]"; a opção por número avisa que "a linha pode variar entre programas").
- Prévia confere a inserção no 1º programa marcado; âncora inexistente bloqueia.

#### Aba Renomear
- **Prefixo** (texto livre) + **Começar em Nº**. Novo nome = `prefixo+número`; extensão preservada e não editável.
- Só habilita com **exatamente 1** programa marcado; número auto-incrementa; o programa sai da seleção ao adicionar.
- Nome inválido (`\ / : * ? " < > |`), nome final repetido entre edições, ou colisão com arquivo no disco → **bloqueia a execução** (banner `.blocker-banner`).
- Exemplo ao vivo do prefixo ajuda o operador (`PECA_10.nc · PECA_11.nc …`).

#### Aba Remover
- Campo único **Código**. Remove só o código informado da linha; linha que ficar vazia é apagada. Mesma mecânica de "substituir por vazio".
- **Remoção de palavra de endereço:** informar só a letra (ex: `S`) remove o token inteiro com seu valor variável (`S2000`, `S1500`…), incluindo sinal/decimais; informar o token completo (`S2000`) remove só aquela ocorrência. Prévia obrigatória lista, por programa, o que será retirado.

### 5.2 Edições como chips na linha (substitui a "Receita")
Cada programa no Explorer mostra suas edições planejadas como **chips coloridos na própria linha** (`.chip`): substituir (laranja), inserir (verde), renomear (azul), remover (vermelho), aviso (âmbar). Quando há mais que cabem, um `.chip-more` (`+N`) resume; sem edições, `.chip-none` (—).
- **Expandir:** clicar num chip abre a gaveta inline da linha (`.exprow-expand`) com o detalhe da edição (de→para, bloco, novo nome) e a borda colorida pelo tipo.
- **Conflito/órfão:** linha/edição com problema recebe chip âmbar + texto. Conflito real = mesma origem para destinos diferentes **no mesmo programa** (escopo por arquivo; origem igual em programas diferentes **não** é conflito). Nome repetido em renomeação **bloqueia**.

### 5.3 Área de trabalho (`.lote-work`) — Explorer de programas
- **Origem:** pasta lembrada (configurada); a lista é espelho ao vivo dela (`QFileSystemWatcher`). Mudança externa (arquivo novo/removido/renomeado) reflete automaticamente; arquivo novo entra **desmarcado**.
- **Tabela** (`.exprow`): caixa de seleção · nome (mono) + chips · modificado (`.dt`) · tamanho (`.sz`) · ação. Responsivo: ≤1280px esconde tamanho, ≤1080px esconde modificado.
- **Seleção:** checkbox por linha (marca = no escopo da edição e da verificação, escopo compartilhado). Marcar/desmarcar todos respeita o filtro de busca; Espaço alterna o item focado.
- **Busca:** campo no topo filtra por "contém", case-insensitive.
- **Adicionar programas:** toolbar do cartão (não há FAB flutuante) abre o painel direito no modo **Importar**.
- **Estados:** pasta não configurada → ação "Escolher pasta"; vazia → "Nenhum programa"; indisponível → faixa de erro + "Tentar de novo" (seleção preservada).

### 5.4 Painel direito deslizante (`.side-panel`) — dois modos
Desliza da borda direita sobre um scrim; fecha no ✕, no scrim ou Esc.
- **Modo Editar (G-code):** título "Editar rápido — salvar grava imediatamente". Barra de busca/substituição (`.findbar`: buscar → substituir por, contador, botão substituir) + área de código (`.gcode-area`) + **Salvar** (grava in-place na hora, feedback "Salvo") + Fechar. *(Substitui a antiga tela cheia "Editor 2D" aberta por slide; a edição rápida agora é este painel.)*
- **Modo Importar (pasta-fonte):** "Trocar pasta…", contador de selecionados, lista de arquivos da pasta e **"Adicionar à área de trabalho"** (habilita com ≥1 selecionado).

### 5.5 Rodapé de resumo (`.resumo-bar`) e Executar
- **Contadores (números reais):** "N programas com edição · N alterações planejadas · N avisos" (avisos em âmbar).
- **"Abrir no Verificador"** leva à tela de verificação.
- **"Executar"** (`.btn-exec`, laranja) fica **desabilitado** até haver ao menos uma edição válida e nenhum bloqueio (nome repetido/colisão, órfã). Clicar abre o **modal de confirmação**.

### 5.6 Barreira de execução (modais)
1. **Confirmar execução** (`#modal-confirm`): "As alterações planejadas serão aplicadas e os arquivos originais sobrescritos. Esta ação **não pode ser desfeita**." + resumo do impacto. Botões **Cancelar** / **Confirmar e executar** (este é a barreira: clique deliberado, sem digitar confirmação).
2. **Gravando** (`#modal-progress`): barra de progresso + "gravação atômica com verificação SHA-256 — não feche o app". Não fecha durante a gravação (evita arquivo parcial).
3. **Relatório** (`#modal-report`): resultado por arquivo (sucesso/falha isolada). **Sem "Desfazer" após publicação** — como grava sem backup, oferecer desfazer seria enganoso; a fonte de verdade dos originais é o PC do programador.

---

## 6. Verificador em Lote

- **Escopo:** os programas **marcados** no Lote (seleção compartilhada).
- Operador informa os códigos a checar (chips); botão **Verificar** roda a varredura **só ao clicar** (não automática).
- **Resultado:** tabela Código × Arquivo (presente/ausente + quantidade).

> **⚠ Lacuna conhecida — falta o *onde* (registrada em 04/08/2026).** Esta tela atende o Caminho C (conferência dirigida), e o desenho está certo na forma: o operador **já sabe** qual código procura, então a matriz código × arquivo é a resposta correta. O que falta é o passo seguinte: **o custo real dele é localizar** a ocorrência dentro de um programa longo, repetido em 2/4/6+ arquivos (`14` §3.7, `13` §5). Presença/ausência **sem posição** resolve metade do problema — ele confirma que existe e ainda precisa ir caçar. O `quantidade` já é meia-ponte; o que fecharia é **linha/ocorrência + ir direto ao ponto**. Não implementar sem aprovação do Mestre.
- Sem programa marcado: "Verificar" desabilitado com tooltip; tabela em estado vazio orientando a marcar. Export do relatório = fase futura.

---

## 7. Componentes globais

### 7.1 Toast
Rodapé; verde = sucesso, âmbar = alerta; pode ter 1 ação (ex: "Desfazer"); some em ~5 s; novo toast **substitui** o anterior (não empilha).

### 7.2 Modal
Fecha com ✕, clique fora ou Esc (exceto o de progresso). Botão primário à direita; perigo em vermelho/âmbar. Scrim slate ~50–55%, sem desfoque.

### 7.3 CodeCombo / dropdown pesquisável (`.cc`)
Campo de código mono + seta que abre a lista; busca filtra ao digitar; grupos (`.cc-grp`), opção destacada (`.cc-opt.hi`) com descrição (`.desc`), estado vazio (`.cc-empty`) com ação "salvar na biblioteca". "★ Frequentes" contados globalmente.

### 7.4 Botão de ação
Variantes: neutro (padrão) · perigo (vermelho/âmbar) · **primário laranja** (só "Executar"/CTA). Sempre ícone + texto; desabilitado = cinza, sem cursor.

### 7.5 Estados vazios
Toda área/lista vazia: ícone + título + texto-guia + ação. Nunca área em branco sem orientação.

---

## Vocabulário

| Usar | Não usar | Onde |
|------|----------|------|
| alteração / edição planejada | edição | Lote (chips, resumo) |
| Executar | Conferir / Publicar | botão do rodapé |
| Editar rápido | Editor 2D (como tela cheia) | painel direito de G-code |
| Verificador em Lote | Verificar (tela solta) | menu/tela de conferência |
| pasta lembrada | abrir pasta | origem dos programas |
| sequência de chamada | fila / lista / mestre | programa que chama um subprograma após o outro (`12` #12) |
| subprograma | sub / rotina | o programa chamado pela sequência |
| formato de saída | template / modelo | sintaxe da sequência, ajustável por fabricante (`08` `#19`) |

> **Cuidado com "fila" (registrado em 04/08/2026).** O termo tem **dois sentidos** no projeto e vira ambiguidade: a **lista de programas importados** no painel, e a **fila magazinada** que a máquina executa sozinha (`14` §2.2, Caminho F). Na interface, "fila" deve significar apenas o segundo; para a lista importada, usar **lote** ou **programas**.

---

## Responsividade
Regra completa em `docs/_canonico/10-RESPONSIVIDADE.md` (conteúdo travado em 1240px, viewport cheia sem rolagem de página, breakpoints **1500/1280/1080**).

---

## Atalhos de teclado

| Atalho | Ação |
|--------|------|
| Ctrl+B | Abre/recolhe a gaveta |
| Ctrl+1 | Edições em Lote |
| Ctrl+2 | Editor 2D |
| Ctrl+3 | Verificador em Lote |
| Ctrl+0 | Painel |
| Espaço | Marca/desmarca o programa focado |
| Ctrl+F | Foca a busca no painel de G-code |
| Ctrl+S | Salva no painel de G-code |
| Esc | Fecha painel/modal/dropdown aberto |
