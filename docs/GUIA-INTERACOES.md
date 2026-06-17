# Guia de Interações — FlowNC
> Documento canônico de comportamentos, estados, transições e regras de ação da interface.
> É a extensão do mockup `mockups/painel_final_aprovado.html` — o mockup mostra **como parece**,
> este guia define **como funciona**.
>
> **Como usar:** antes de implementar qualquer elemento, consulte a seção dele aqui.
> Campos marcados com `⚠ A DEFINIR` não têm decisão tomada — não implementar sem aprovação.
>
> **Fontes extraídas:** `PROPOSTA-REDESIGN-LOTE.md`, `CONTEXTO-IA.md`, specs `openspec/specs/`,
> `design.md` da change `mockup-redesign-lote`.
>
> Última atualização: 2026-06-17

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
| Abertura de gaveta | `⚠ A DEFINIR` | `⚠ A DEFINIR` | Gaveta do menu |
| Troca de tela | Instantâneo | — | QStackedWidget não anima |
| Toast entrada | `⚠ A DEFINIR` | `⚠ A DEFINIR` | Toast aparecendo |
| Toast saída | `⚠ A DEFINIR` | `⚠ A DEFINIR` | Toast desaparecendo |
| Cartão novo piscando | `⚠ A DEFINIR` | `⚠ A DEFINIR` | Ao adicionar alteração à Receita |
| Scroll até cartão novo | `⚠ A DEFINIR` | `⚠ A DEFINIR` | Após adicionar à Receita |
| Highlight de ocorrência | Instantâneo | — | Realce no editor |

---

## 3. Gaveta de Navegação (menu lateral)

### Estados
| Estado | Visual | Como chegar |
|--------|--------|-------------|
| **Fechada** | Invisível (zero largura). Só uma seta/ícone de menu no topo da tela. O conteúdo ocupa a largura toda. | Padrão após 1ª execução |
| **Aberta** | Painel lateral aparece empurrando o conteúdo (PUSH — não flutua por cima). Mostra 5 itens: ícone + nome. | Clique na seta ou Ctrl+B |

### Comportamento
- **Primeira execução:** abre expandida automaticamente para o operador descobrir as 5 telas.
- **Sessões seguintes:** lembra o último estado (aberta ou fechada). No app: `QSettings`. No HTML: `localStorage`.
- **Clique num item:** navega para a tela e fecha a gaveta. `⚠ A DEFINIR: fecha automaticamente ou mantém aberta?`
- **Ctrl+B:** alterna aberta/fechada em qualquer tela.
- **Item ativo:** destaque com barra laranja na borda esquerda do item.
- **Transição de abertura/fechamento:** `⚠ A DEFINIR` — duração e easing da animação de slide.

### Itens (ordem fixa)
1. Lote
2. Editor
3. Códigos
4. Histórico
5. Verificar

### Indicadores por item
- **Editor:** bolinha laranja aparece sobre o ícone quando há alteração não salva no editor. Some ao salvar ou descartar.

### No app (Qt)
- Implementação: painel colapsável com `QPropertyAnimation` na largura.
- Atalho: `QShortcut(QKeySequence("Ctrl+B"))`.
- Estado persistido: `QSettings`.

---

## 4. Cabeçalho Global

- Conteúdo: **só a logo FlowNC**.
- O botão "i" (informações) foi descartado.
- "Abrir configuração" e "Salvar configuração" **não ficam aqui** — pertencem ao cabeçalho da seção "Editar Lote" dentro da tela Lote.
- Fundo: slate escuro #2B3A4A.
- `⚠ A DEFINIR: altura do cabeçalho.`

---

## 5. Tela Lote

Layout: 2 colunas separadas por divisória arrastável.

| Coluna esquerda | Coluna direita |
|----------------|----------------|
| Compositor + Receita | Programas |
| Maior — foco visual (padrão) | Dinâmica/ajustável |

### Divisória (splitter)
- Arrastável livremente.
- Largura mínima de cada coluna: `⚠ A DEFINIR` px — nenhuma colapsa a zero.
- **Duplo-clique na divisória:** reseta para a proporção padrão (esquerda maior).
- Posição lembrada entre sessões (`QSettings` / `saveState`).
- No app: `QSplitter` + `saveState/restoreState`.

---

### 5.1 Stepper

- Localização: faixa abaixo do título da tela Lote. **Não aparece em nenhuma outra tela.**
- 3 passos: **Configurar alterações → Selecionar programas → Revisar e executar**
- Cor: cinza/slate. **Nunca laranja.**
- É indicador de progresso — mostra em qual passo o operador está.
- **Não trava a ordem:** operador pode pular passos livremente.
- Em 1280px: vira faixa fina com textos menores (ver Responsividade).
- `⚠ A DEFINIR: qual ação exatamente avança cada passo? (ex: adicionar 1 alteração avança do passo 1 para o 2?)`

---

### 5.2 Compositor (4 abas)

Cabeçalho da seção "EDITAR LOTE" contém:
- Título "EDITAR LOTE"
- Botões **"Abrir configuração"** e **"Salvar configuração"** no canto direito.

#### O que acontece ao "Abrir configuração"
`⚠ A DEFINIR`

#### O que acontece ao "Salvar configuração"
`⚠ A DEFINIR`

---

#### Regra dos campos de código (todas as abas)
- Aceitam qualquer valor digitado — **não exigem que o código esteja na biblioteca**.
- A biblioteca aparece como **sugestão automática** enquanto digita (autocomplete/`QCompleter`).
- Se o código digitado não estiver na biblioteca: aparece opção inline **"Salvar 'XXX' na biblioteca?"**.
- `⚠ A DEFINIR: ao clicar em "Salvar na biblioteca?", abre diálogo ou salva direto?`

#### Botão "Adicionar alteração"
- Localizado abaixo do compositor, fora das abas.
- **Habilitado quando:** campos obrigatórios da aba ativa preenchidos E ao menos 1 programa marcado.
- **Desabilitado com tooltip** explicando o que falta quando as condições não são atendidas.
- Ao clicar: cria cartão na Receita, cartão pisca brevemente, lista rola até ele.

---

#### Aba 1 — Substituir código
Campos:
- **De:** código de origem (autocomplete)
- **Para:** código de destino (autocomplete) ou opção especial **"✕ Remover (sem código)"**

Comportamento da opção "Remover":
- Ao selecionar "✕ Remover (sem código)": o campo "Para" exibe visual vermelho com "✕ remover".
- Destino vazio sozinho **não** significa remoção — só a escolha explícita da opção configura isso.

#### Aba 2 — Inserir bloco
Campos:
- Textarea "Bloco a inserir (uma instrução por linha)"
- Posição: "Abaixo da 1ª ocorrência de [código]" ou "Abaixo da linha Nº [n]"
  - A opção "linha Nº" exibe aviso: "a linha pode variar entre programas"
- `⚠ A DEFINIR: prévia do bloco no compositor (mostrar trecho do 1º programa marcado)?`
- Modelos salvos: `⚠ A DEFINIR`

#### Aba 3 — Renomear programa
Campos:
- **Prefixo** (texto livre, opcional)
- **Começar em Nº** (inteiro)
- Programa selecionado (automaticamente o único marcado)
- **Novo nome:** pré-preenchido com `prefixo+número`; extensão original exibida ao lado, fixa e não editável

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
- `⚠ A DEFINIR: o campo "Para" aparece mas fica bloqueado/vazio, ou a aba só tem o campo "De"?`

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
- `⚠ A DEFINIR: ao cancelar a edição, o compositor limpa ou volta ao estado que estava?`

**Ao clicar Duplicar:**
- `⚠ A DEFINIR`

**Ao clicar Excluir:**
- Remove o cartão. Demais cartões são renumerados.
- `⚠ A DEFINIR: pede confirmação ou remove direto?`

#### Acordeão de programas (dentro do cartão)
- Clique em "N programas" expande a lista de arquivos daquela alteração.
- Cada linha: Nome | Data | Tamanho | Botão lixeira.
- Botão lixeira: remove o arquivo daquela alteração (não do disco).
- Ao recolher: arquivos removidos (riscados) são confirmados como removidos da alteração.
- `⚠ A DEFINIR: ao remover o último programa, o cartão vira órfão imediatamente ou só ao recolher o acordeão?`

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
- Colunas: ☐ (caixinha) | Nome | Modificado | Tamanho
- Linha marcada = barra verde = arquivo no escopo da operação.
- Arquivo novo que entrar na pasta: **entra desmarcado**.

#### Seleção
- Modelo: **checkbox por linha** (estado único).
- Caixinha marcada + barra verde = no escopo.
- O escopo é compartilhado com a tela Verificar (mesma marcação).
- `⚠ A DEFINIR: existe "Marcar todos" / "Desmarcar todos"?`
- `⚠ A DEFINIR: Espaço marca/desmarca o item com foco?`

#### Busca e navegação
- **Campo de busca (cabeçalho):** filtra a lista ao digitar.
- **Type-ahead (digitar sem clicar no campo):** pula para o arquivo sem filtrar — coexiste com a busca, não conflita.
- **Botão "Voltar ao topo":** aparece quando há muitos arquivos (scroll abaixo de N linhas).
- `⚠ A DEFINIR: a busca é case-sensitive?`
- `⚠ A DEFINIR: a busca filtra por nome exato, prefixo ou contém?`

#### Sincronia ao vivo — comportamento em mudanças externas
| Evento externo | O que acontece na lista |
|---------------|------------------------|
| Arquivo novo entra na pasta | Aparece na lista, **desmarcado** |
| Arquivo marcado é removido da pasta | Desmarcado e some; contador cai; aviso discreto: *"1 programa marcado saiu da pasta"* |
| Arquivo marcado tem nome alterado fora do app | `⚠ A DEFINIR` |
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
- `⚠ A DEFINIR: conflito de origem duplicada bloqueia ou só avisa?`

---

### 5.6 Janela de Revisão (barreira consciente)

Abre ao clicar "Executar alteração". É um modal.

#### Conteúdo do modal
1. **Resumo:** faixa verde com número grande de alterações totais + texto descritivo.
   - Se total = 0 e sem renomeações: faixa âmbar "Nenhuma alteração encontrada".
2. **Avisos:** conflitos e alterações sem efeito.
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
- `⚠ A DEFINIR: toast de desfazer após publicação? (o app grava sem backup — desfazer é possível?)`

#### Fechar o modal sem executar
- Botão ✕, clique fora ou Esc: fecha sem gravar nada.
- **Exceção:** modal de progresso em andamento **não fecha** (evitar arquivo parcial).

---

## 6. Tela Editor

### Layout
- Duas áreas: **faixa de arquivos** (esquerda, ~200px) + **editor** (restante — tela quase cheia).
- Clicar num arquivo na faixa: troca o arquivo aberto sem sair da tela.
- Abrir pelo Lote: rail navega para Editor e o arquivo clicado já abre.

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
- `⚠ A DEFINIR: a barra de busca fica sempre visível ou aparece com atalho (ex: Ctrl+F)?`
- `⚠ A DEFINIR: "Substituir" avança automaticamente para a próxima ocorrência?`

### Área "Inserir bloco" (separada da barra de busca)
- `⚠ A DEFINIR: é um painel colapsável, botão que abre modal, ou área fixa na tela?`
- Proteção: se o código-âncora não existe no arquivo, prévia avisa e botão fica bloqueado.

### Área de aviso
- Altura **fixa** — não empurra o layout quando vazia.
- `⚠ A DEFINIR: o que aparece aqui e em que situações?`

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

## 7. Tela Códigos

### Estrutura (C2 — pós redesign)
- **Seção "Códigos":** lista de códigos simples (ex: M09, G28).
- **Seção "Blocos":** lista de blocos de código (múltiplas linhas).
- Campo de busca/filtro no topo (filtra nas duas seções simultaneamente).

### Linha de cada item
- Código + Descrição + botão **Editar** + botão **Excluir**.
- Editar: abre diálogo pré-preenchido com os dados do código.
- `⚠ A DEFINIR: confirmação antes de excluir?`

### Adicionar novo código
- `⚠ A DEFINIR: botão "+ Adicionar" abre modal ou expande campo inline?`
- Campos: Código + Descrição + Bloco (opcional — se preenchido, o item aparece na seção "Blocos").

### Autocomplete nos campos de código do app
- Os códigos da biblioteca alimentam o autocomplete do Compositor e do Editor.
- `⚠ A DEFINIR: frequência de uso é rastreada para exibir "★ Frequentes"?`

---

## 8. Tela Histórico

### Estrutura
- Uma linha por publicação: data/hora + resumo da operação.
- `⚠ A DEFINIR: formato exato da linha de histórico.`
- `⚠ A DEFINIR: limite de entradas exibidas? Paginação?`
- `⚠ A DEFINIR: é possível expandir uma entrada para ver o detalhe?`

### Persistência (C6)
- Histórico salvo em JSON ao fechar o app.
- Carregado ao abrir.
- `⚠ A DEFINIR: onde o arquivo JSON é salvo (pasta do app, AppData, pasta do projeto)?`
- `⚠ A DEFINIR: o que acontece se o JSON estiver corrompido?`

---

## 9. Tela Verificar

### Conceito
- Escopo: programas **marcados** no Lote (mesmo estado de seleção, compartilhado).
- Operador informa quais códigos quer checar.
- App varre os arquivos e exibe relatório.

### Estrutura
- Área de chips de código: operador digita ou seleciona códigos a checar (ex: M09, G28).
- Botão "Verificar".
- Tabela de resultado: Código | Arquivo | Presente/Ausente | Quantidade.

### Comportamento
- `⚠ A DEFINIR: a verificação roda automaticamente ao mudar os chips, ou só ao clicar "Verificar"?`
- `⚠ A DEFINIR: o que acontece se nenhum programa estiver marcado?`
- `⚠ A DEFINIR: export do relatório (adiado para fase futura — não implementar agora).`

---

## 10. Componentes Globais

### 10.1 Toast

- Aparece no rodapé da tela.
- Verde: sucesso. Âmbar: alerta.
- Pode conter **um botão de ação** (ex: "Desfazer").
- Desaparece automaticamente após **~5 segundos**.
- Clique no botão de ação executa e fecha o toast.
- `⚠ A DEFINIR: o que acontece se um novo toast aparecer enquanto outro está visível? Fila ou substitui?`

### 10.2 Modal

- Fecham com: ✕, clique fora da área do modal, ou tecla **Esc**.
- **Exceção:** modal de progresso em andamento não fecha.
- Botão primário sempre à direita.
- Botão de perigo em vermelho ou âmbar.
- `⚠ A DEFINIR: overlay do fundo (opacidade, desfoque)?`

### 10.3 Dropdown Pesquisável

- Abre com campo de busca já focado.
- Clique fora fecha.
- Seleção de item fecha o dropdown.
- Seção "★ Frequentes" no topo (5 mais usados).
- Texto visível: só o código. Descrição aparece em tooltip ao passar o mouse.
- `⚠ A DEFINIR: os "Frequentes" são contados globalmente ou por tela?`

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
| Adicionar alteração | Adicionar ao lote | botão do compositor |
| Executar alteração | Conferir lote / Publicar | botão do rodapé |
| Remover alteração | Deletar edição | ação no cartão |
| alteração órfã | edição sem programa | aviso no cartão |
| Configurar alterações | — | stepper, passo 1 |
| Selecionar programas | — | stepper, passo 2 |
| Revisar e executar | — | stepper, passo 3 |
| edição | alteração | tela Editor (contexto de edição de texto) |

---

## Responsividade

Alvo: 1280px a 1920px.

**Em 1280px:**
- Stepper: faixa fina com textos menores.
- Listas: densidade compacta (menos padding por linha).
- Rodapé: fixo na base da tela.
- Splitter: posição padrão favorece a coluna esquerda.

`⚠ A DEFINIR: breakpoints exatos e o que muda em cada um.`

---

## Atalhos de Teclado

| Atalho | Ação |
|--------|------|
| Ctrl+B | Abre/fecha a gaveta de navegação |
| Ctrl+1 | Navega para tela Lote |
| Ctrl+2 | Navega para tela Editor |
| Ctrl+3 | Navega para tela Códigos |
| Ctrl+4 | Navega para tela Histórico |
| Ctrl+5 | Navega para tela Verificar |
| Espaço | Marca/desmarca programa com foco no Painel de Programas |
| Del | Remove alteração com foco na Receita |
| Esc | Fecha modal/dropdown aberto |

`⚠ A DEFINIR: Ctrl+F abre barra de busca no Editor?`
`⚠ A DEFINIR: Ctrl+S salva no Editor?`
`⚠ A DEFINIR: verificar colisão do Ctrl+B no Qt antes de confirmar.`
