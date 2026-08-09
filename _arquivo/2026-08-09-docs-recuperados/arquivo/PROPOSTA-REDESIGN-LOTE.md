# Proposta de Redesign — Tela de Lote (FlowNC)

> ⚠️ HISTÓRICO — refere-se a um modelo anterior. Contrato atual: `mockups/FlowNC_painel_final_aprovado.html` (refinado aprovado 24/06/2026). Não usar como base.

status: análise concluída · refino UX aplicado (4 decisões fechadas) · pronto para virar mockup · 2026-06-16
documento canônico (fonte única deste ciclo de redesign). O arquivo da área de trabalho
`FlowNC_Proposta_Redesign_Lote.md` é só o resumo executivo e aponta para cá.
**Revisão UX 2026-06-16:** terminologia, contradições e lacunas resolvidas — ver **seção 11**
(camada canônica mais recente; onde conflitar com o texto acima, vale a seção 11).

> Regra do ciclo (inegociável): **MOCKUP PRIMEIRO**. Nenhuma UI vai ao app antes de estar
> no mockup aprovado `mockups/painel_final_aprovado.html`. Este redesign é a FASE 1 (mockup);
> existe um GATE de aprovação do Mestre antes de qualquer código.

---

## 1. Diagnóstico — por que redesenhar
Os operadores se perdem durante o uso: a tela não comunica **o que fazer nem em que ordem**.
O trabalho real do operador é um fluxo de 7 passos: (1) recebe a demanda, (2) analisa o que mudar,
(3) configura as alterações (trocar código / inserir bloco / renomear / remover código), (4) seleciona os
programas, (5) revisa, (6) executa/publica, (7) repete para outro tipo de alteração. A interface precisa
**guiar visualmente** esse fluxo sem travar o operador experiente.

## 2. Material de origem (o que aproveitar e o que descartar)
- `mockups/painel_final_aprovado.html` — **DESIGN CORRETO** (contrato): tema claro "Precisão Laranja",
  fontes IBM Plex, rail lateral, compositor com abas, conferência real. É a base sobre a qual reconstruir.
- `mockups/novo_lote_UX.html` — **FLUXO BOM, DESIGN ERRADO**. Aproveitar só as ideias de UX:
  stepper guiado, separação Pasta×Lote, duplo clique, empty states. **Descartar 100% do visual**
  (tema escuro, fontes Outfit/Space Grotesk via CDN, laranja #FF6B00, e a remoção do rail — que é regressão de navegação).

## 3. As 5 decisões (perguntas abertas resolvidas)
Decididas por um painel de 4 olhares de UX (operador de chão, convenção desktop/Qt, fluxo guiado,
auditor de fidelidade ao PLAN.md). Resumo + o porquê:

- **Q1 — Menu recolhível: PUSH (não overlay).** Unânime. Recolher empurra o conteúdo (estilo
  Explorer/VS Code); não abre flutuando por cima. Overlay esconde o que o operador está olhando
  (lista, avisos de conflito) e em Qt é caro e bugado (foco, clique-fora, ESC, vidro fosco inexistente nativo).
  **Refino do Mestre (2026-06-16):** o menu é uma **gaveta estilo chat** — por padrão fica **fechado e
  some por completo** (nem os ícones aparecem). No topo fica **só uma seta**: seta para um lado abre a
  gaveta; aberta, a seta vira e fecha. Aberta, mostra as 5 telas (ícone + nome). Quando fechada, o conteúdo
  usa a largura toda.
- **Q2 — SUPERSEDA: o stepper 1-2-3 foi descartado** (Mestre: "vai ficar feio" — GUIA §5.1). No lugar,
  uma **barra de progresso sutil** (~4 px) no topo do painel Lote: trilha slate que preenche em laranja da
  esquerda p/ direita, com seta/chevron na ponta, **sem números nem rótulos**. Read-only, só na tela Lote.
  (Texto original: "stepper dentro do Lote, em cinza/slate, nunca laranja, read-only".)
- **Q3 — SUPERSEDA pelo refino do Mestre (gaveta).** Não há estado "só-ícone". A gaveta tem só dois
  estados: **aberta** (ícone + nome, 5 telas) ou **fechada** (some por completo, só a seta de abrir no
  topo). Mantém-se o rótulo de texto quando aberta — operador reconhece pelo nome, ainda mais com a 5ª tela
  "Verificar".
- **Q4 — Lista de arquivos visível desde o início (B).** Unânime. Confirma que o app leu a pasta certa,
  permite marcar em qualquer ordem, mantém o layout estável. **Ressalva de fidelidade:** a lista mostra
  Nome/Modificado/Tamanho mas **não** "quantos serão afetados" — número real só no Conferir. O empty state
  só faz sentido na área da Receita (que começa vazia), não na lista de arquivos.
- **Q5 — Mockup das 5 telas, não só do Lote.** Unânime e de maior peso. A proposta dizia "4 views" —
  **desatualizado**: o PLAN.md já promoveu Verificar a 5ª tela. O redesign mexe no esqueleto compartilhado
  (menu 4→5, push, stepper) e a regra MOCKUP PRIMEIRO exige que Verificar (C5), biblioteca em 2 seções (C2),
  config multi-tipo (C3), histórico persistido (C6) e a barra do Editor (C7) nasçam no mockup antes do código.
  **Lote em alta fidelidade; as outras 4 esqueletadas** o suficiente para travar menu, navegação, tokens e
  componentes compartilhados.

## 4. Melhorias incorporadas (que a proposta não tinha)
Prioridade ALTA:
1. **Modelo de seleção único — checkbox OU carrinho, nunca os dois** (ver seção 9). Ter os dois cria duas
   verdades de "o que vai ser editado" — a pior fonte de erro num app que grava sem backup.
2. **Dizer POR QUE o "Executar alteração" está desabilitado** (sub-texto: "falta marcar 1 programa", "alteração 2 sem
   programas", "nome repetido na alteração 3") em vez de botão cinza mudo.
3. **Barreira consciente antes de gravar**, não só o toast "Desfazer" (que some em segundos): o modal de
   Conferir deve exigir um gesto deliberado antes de Publicar.

Prioridade MÉDIA:
4. **Contador de alvos fixo no rodapé** (N marcados), fonte mono grande — é escopo, não previsão (não fere "números honestos").
5. **Divisória móvel (QSplitter) entre as duas colunas — DECIDIDO (Mestre 2026-06-16):** esquerda
   (Compositor+Receita) **maior e em foco**; direita (Programas) **dinâmica/ajustável**; arrastar
   redimensiona; posição **lembrada** (saveState/restoreState em QSettings). **Substitui** a proporção fixa —
   é a única divisão da tela.
6. **Lembrar o layout em QSettings** (janela, menu recolhido/expandido, divisor, última aba).
7. **Atalhos de teclado** (Espaço marca/desmarca, Ctrl+1..5 nas telas, Del remove alteração) + equivalente por botão ao duplo-clique.
8. **Plano responsivo explícito para 1280px** antes do GATE (stepper vira faixa fina, densidade compacta, rodapé fixo).

Prioridade BAIXA:
9. **Affordance visível do duplo-clique** — manter botão "Incluir" e lixeira como caminhos primários; duplo-clique é só atalho.
10. **Ícones via QPainter (`ui/icons.py`)**, nunca emoji/fonte de ícone (vira quadradinho no Windows sem o glifo).
11. **Microcopy contextual inline** em vez de tutoriais grandes ("Monte a 1ª alteração para liberar o Conferir").

## 5. Riscos e mitigações
Severidade ALTA:
- **Menu 4 vs 5 telas** — o aprovado ainda diz "4 lugares fixos" (linha 44) e tem 4 itens, sem Verificar.
  *Mitigação:* corrigir a linha 44 para 5, inserir VERIFICAR no FIM da lista (não renumerar índices), atualizar `test_ui_smoke.py` para exigir 5.
- **Tela Verificar não existe em nenhum mockup.** *Mitigação:* nasce nesta FASE 1, ao menos como esqueleto (menu 5º item + chips de código + escopo=marcados + tabela do relatório reusando a linha única).
- **Dois modelos de seleção concorrentes** (checkbox do contrato × carrinho da proposta). *Mitigação:* travar UM modelo no GATE.
- **`novo_lote_UX` abandona a navegação** (sem ir para Editor/Códigos/etc.). *Mitigação:* reconstruir DENTRO do shell do `painel_final_aprovado.html`.
- **Tema escuro / fontes erradas / laranja errado** do mockup proposto ferem o design system. *Mitigação:* descartar 100% do visual; usar só como diagrama de fluxo.
- **Três formas de dividir a tela** (40/60 do contrato + duas listas com splitter + acordeão). *Mitigação:* um modelo só; protótipo em 1280px antes do GATE.

Severidade MÉDIA:
- "Aplicar aos marcados" ainda no mockup (linha 783) e pode ser portado por inércia → **remover explicitamente** (C1/I6).
- Aviso de alteração órfã pode regredir para só cor do cartão → exigir **2 botões inline** + bloqueio do CTA (C1/I10).
- Stepper confundido com o menu → diferenciar forte (menu vertical/slate/navegação; stepper horizontal/cinza/progresso).
- Aba Renomear e suas regras de conflito esquecidas (1 por vez, auto-incremento, nomes repetidos bloqueiam publicação) → mostrar os estados no mockup.
- 56px só-ícone reduz descoberta com 5 itens → padrão 84px com rótulo.
- Menu retrátil é **função nova fora do PLAN.md** → tratar como melhoria opcional; se mantido, registrar como adendo após o GATE.
- Toast "Desfazer" como única defesa contra gravar sem backup → reforçar barreira antes de gravar.
- Mostrar contagem de impacto fora do Conferir → na tela só escopo bruto.

Severidade BAIXA:
- Splitter ao meio reduz linhas visíveis em telas pequenas → posição padrão favorecendo a lista; densidade compacta.
- Empty states que reflowam o layout entre etapas → lista sempre presente; vazio só na Receita.

## 6. Checklist de fidelidade ao PLAN.md (o redesign não perde nenhuma função)
Status: **ok** = já contemplado · **ajustar** = precisa de ajuste · **conflito** = a proposta contradiz o plano.

| Função (PLAN.md / CONTEXTO) | Status |
|---|---|
| Menu: 5 lugares fixos (Lote, Editor, Códigos, Histórico, **Verificar**) | conflito |
| Compositor com **4 abas** (Substituir / Inserir bloco / Renomear / **Remover código** — aba nova do Mestre) | ajustar |
| Campo de código aceita valor digitado fora da biblioteca (autocomplete sugere, não exige cadastro) | ajustar |
| Botão "Adicionar alteração" (renomeado de "Adicionar ao lote") | ajustar |
| Aba Renomear: 1 por vez, auto-incremento, extensão preservada, nome repetido bloqueia publicação | ajustar |
| Cartões read-only + Editar/Duplicar/Excluir; fim da edição inline; editar reabre no compositor (banner + "Atualizar") | ajustar |
| Botão de ação único (ícone+texto) reusado em cartões/lista/biblioteca; Excluir = perigo | ok |
| Lista estilo Explorer (Nome/Modificado/Tamanho); "Abrir"→"Editar"; sem Excluir na linha | ok |
| Remover "Aplicar aos marcados" (C1/I6) | ajustar |
| Acordeão (nome+Modificado+Tamanho+lixeira+divisória 1px) (C4/I7) | ajustar |
| Aviso de alteração órfã com 2 botões inline + bloqueio do CTA (C1/I10) | ajustar |
| Conferir = números honestos; CTA "Executar alteração"; modal de publicação + toast desfazer | ok |
| Escopo = programas MARCADOS (checkbox) — herdado pela tela Verificar | conflito |
| Códigos: 2 seções (simples×blocos) + Editar por linha + input editável com autocomplete (C2) | ajustar |
| Config salva multi-tipo: swap+bloco+renomear, "salvar modelo" por aba (C3) | ajustar |
| Componente de linha de programa única (C4) reusado em Lista/Acordeão/Verificar | ajustar |
| Tela VERIFICAR (C5): escopo=marcados; chips de códigos; relatório código×programa | conflito |
| Histórico (C6): persistir em JSON (hoje só memória) | ajustar |
| Editor (C7): barra única busca/substituição; "Um a um" vira modo; Inserir bloco separado; área de aviso reservada; Salvar em barra própria; vigia externo | ajustar |
| Globais: gravação atômica + dupla SHA-256 SEM backup; números honestos só no Conferir; borda CNC; vigia externo | ok |
| Design system: tema CLARO "Precisão Laranja", IBM Plex, azul=marca, laranja #E85D04=ação; MOCKUP PRIMEIRO | ok |

7 ok · 8 ajustar · 3 conflito. **Nenhuma função do plano se perde** — todas foram mapeadas.

## 7. Escopo do mockup desta FASE 1
Cobrir as **CINCO** telas (Lote, Editor, Códigos, Histórico, Verificar). Lote em **alta fidelidade**;
as outras 4 em fidelidade média mas suficiente para travar menu, navegação, tokens e os componentes
compartilhados (linha de programa C4, botão de ação único), já incluindo as mudanças de contrato de cada
uma (C2/C3/C6/C7). Depois do GATE, atualizar PLAN.md FASE 1 e FASE 2 para incluir a migração do layout do
Lote em PySide6/Qt (QSplitter, duplo-clique em QTableView, ActionButton, menu de 5 itens).

## 8. Plano de composição do painel Lote (de cima para baixo)
Blueprint do mockup. Em chat, apresentado parte a parte para aprovação.

**Layout das duas colunas (decisão do Mestre 2026-06-16):** a área de trabalho do Lote tem duas colunas
separadas por uma **divisória móvel (splitter)** que o operador **arrasta** para redimensionar. Por padrão a
**coluna esquerda (Compositor + Receita) é a MAIOR e o foco visual** (mais evidência); a **coluna direita
(Programas) é dinâmica/ajustável**. A posição da divisória é **lembrada entre sessões**. Essa divisória móvel
**substitui** a proporção fixa anterior — é a única forma de dividir a tela.

1. **Cabeçalho global (topo, faixa escura slate #2B3A4A):** **APENAS a logo FlowNC** (decisão do Mestre,
   2026-06-16). O botão de informação ("i") é descartado. A configuração salva **NÃO** vai para o topo:
   os botões **"Abrir/Salvar configuração"** foram para **dentro de cada aba do compositor** (nome por tipo:
   "Salvar bloco", "Salvar troca"…) — **não** no cabeçalho da seção (decisão posterior, GUIA §5.2; ver Parte 4).
2. **Menu lateral = GAVETA estilo chat (esquerda):** por padrão **fechada e oculta** (nem ícones); no topo
   só uma **seta** que abre; aberta, a seta vira e fecha. Aberta mostra as 5 telas (ícone + nome) — Lote ·
   Editor · Códigos · Histórico · **Verificar** — com o item ativo destacado (barra laranja). *Comportamento:*
   clicar numa tela navega; fechada, o conteúdo ocupa a largura toda.
3. **Barra de progresso sutil (dentro do Lote, topo do painel, ~4 px):** trilha slate que preenche em laranja
   da esquerda p/ direita com seta/chevron na ponta; **sem números nem rótulos**. Reflete o estado, read-only;
   substitui o stepper 1-2-3 (GUIA §5.1).
4. **Coluna esquerda — Compositor + Receita do Lote:** os botões **"Abrir/Salvar configuração"** ficam **dentro
   de cada aba** do compositor (nome por tipo — GUIA §5.2), não no cabeçalho da seção;
   compositor com **4 abas** (Substituir código / Inserir bloco / Renomear programa / **Remover código** —
   aba nova, refino do Mestre 2026-06-16; nomes alinhados ao vocabulário já conhecido — **Remover código**
   remove só o código informado, preservando o resto da linha, mesma mecânica do Substituir) + campos da aba +
   botão **"Adicionar alteração"** (renomeado de "Adicionar ao lote"). Os campos de código **aceitam um
   valor digitado fora da biblioteca** (a biblioteca só sugere via autocomplete; não exige cadastro prévio);
   abaixo, a Receita: cartões read-only
   `[NN] resumo · escopo "N programas" · Editar/Duplicar/Excluir`, com acordeão de programas
   (nome/data/tamanho/lixeira). Cartão órfão em âmbar com 2 botões inline (Atribuir marcados / Remover
   alteração) que **bloqueia o "Executar alteração"**.
5. **Coluna direita — Programas (espelho ao vivo da pasta configurada):** abre **direto** na pasta já
   configurada (sem "abrir pasta + adicionar"); funciona como **espelho em tempo real** — incluir/remover/
   alterar arquivos na pasta reflete na hora na lista (file watcher). Seleção por **caixinha** (decisão do
   Mestre 2026-06-16): linha marcada = barra verde = escopo; "lote ativo" é só contador. Lista estilo
   Explorer: caixinha | Nome | Modificado | Tamanho, visível desde o início (sem "afetados"). Recursos:
   **campo de busca no cabeçalho**, **navegação por digitação** (estilo Explorer), **destaque do painel em
   foco**, **botões/atalhos de acesso rápido**, **botão "Voltar ao topo"**. Detalhe completo na seção 9.
6. **Rodapé / barra CTA:** contador de escopo (N marcados · N alterações) + botão **"Executar alteração"**
   (laranja; renomeado de "Conferir lote" — decisão do Mestre 2026-06-16). Clicar **abre a janela de revisão**
   com a contagem real (varredura em cadeia) e só então libera gravar (barreira consciente, pois grava sem
   backup); depois, aviso com desfazer. Quando desabilitado, mostra o **motivo** ao lado (o que falta).

## 9. Painel de Programas — modelo de seleção DECIDIDO + espelho ao vivo
**Modelo de seleção: CAIXINHA (checkbox)** — decisão do Mestre (2026-06-16). A linha marcada (barra verde)
**é** o escopo; "lote ativo" é só um contador derivado. Sem carrinho, sem segunda lista editável. A tela
Verificar herda essa mesma marcação. (Descartado o modo "carrinho/duas listas".)

### 9.1 Dinâmica de visualização de programas (refino do Mestre 2026-06-16)
**Problema atual:** abrir pasta → selecionar arquivos → adicionar = cliques demais, menos agilidade.

**Proposta:** o painel abre **direto na pasta já configurada** (que faz parte do fluxo diário do operador e
está pré-configurada), eliminando etapas. A área é um **espelho em tempo real** da pasta: inclusões,
remoções e modificações de arquivos refletem **automaticamente**, mantendo app e pasta sincronizados.

**Requisitos da seção:**
1. **Sincronização em tempo real** — exibir os arquivos da pasta com atualização automática (file watcher).
2. **Destaque visual da área ativa** — indicar claramente o painel em foco durante a navegação.
3. **Navegação por digitação** — começar a digitar localiza/pula para o arquivo, estilo Windows Explorer.
4. **Campo de busca visível no cabeçalho** — torna o atalho de digitação descobrível.
5. **Botões e atalhos de acesso rápido** — navegação sem depender só do mouse.
6. **Botão "Voltar ao topo"** — essencial para pastas com muitos arquivos.
7. **Recursos adicionais de navegação** — avaliar outros que aumentem velocidade/praticidade.

**Objetivo:** transformar a área num painel de **acesso e gestão rápida** dos programas, com o mínimo de cliques.

> **Nota de escopo:** o espelho ao vivo, a busca/digitação, o destaque de foco e o "voltar ao topo" são
> **funções novas além das changes C1–C8** atuais. Entram no mockup desta FASE 1 e devem ser **acrescentadas
> ao PLAN.md** (FASE 1/2) depois do GATE. Núcleo provável: `settings_store` (pasta configurada) + `QFileSystemWatcher`.

## 10. Regras invioláveis
- Design system: tema CLARO "Precisão Laranja", IBM Plex Sans/Mono, **azul = marca, laranja #E85D04 = ação**
  (laranja **exclusivo** do botão "Executar alteração"). O painel de Programas é espelho ao vivo, **sem botão
  "+ Adicionar"** — removida a antiga exceção azul. Ações secundárias (ex.: "Adicionar alteração") usam estilo
  neutro/ghost, **nunca laranja**.
- MOCKUP PRIMEIRO: nada vai ao app sem estar no mockup aprovado.
- Não regredir os comportamentos globais (gravação atômica sem backup, números honestos só no Conferir,
  borda CNC no matcher, vigia de alteração externa no Editor).
- O mockup é um **painel real**: sem textos informativos nem números explicativos — só os elementos e o que dá para clicar.

## 11. Refino UX (revisão 2026-06-16) — decisões fechadas e completudes
Camada canônica mais recente. Onde conflitar com as seções 1–10, **vale esta seção**. Fechou 4 decisões de
produto (aval do Mestre), completou as lacunas que faltavam e incorporou melhorias de boas práticas de UI/UX.

### 11.1 Decisões fechadas (aval do Mestre)
1. **Vocabulário único: "alteração"** em toda a UI visível ao operador — *Adicionar alteração*, *Executar
   alteração*, *Remover alteração*, *alteração órfã*, stepper *Configurar alterações*. "Edição" fica reservado
   à **tela Editor** e ao termo técnico "edição inline" (que segue **abolido** nos cartões do Lote).
2. **Painel de Programas sem "+ Adicionar":** o **espelho ao vivo** da pasta é a única fonte de programas.
   Removido o botão "+ Adicionar" e a antiga exceção de cor azul. Incluir/remover programa é feito **na pasta**
   (reflete na hora). Não há entrada manual de arquivos avulsos fora da pasta configurada.
3. **Barreira consciente antes de gravar:** na janela de revisão, o botão de **gravar** fica **separado e
   destacado**, exigindo um **clique deliberado** depois de o operador ver o impacto real. Sem digitação e sem
   checkbox — segurança suficiente para um app sem backup, sem travar o uso diário.
4. **Aba "Remover código":** remove **apenas o código informado** (mecânica de troca-por-vazio), **preservando
   o resto da linha** (não apaga a linha inteira). Mesma mecânica e mesmos campos do *Substituir código*, só
   que o "para" é vazio.

### 11.2 Lacunas completadas (boas práticas)
- **Seleção × espelho ao vivo (crítico — grava sem backup):** se um programa **marcado** for removido/renomeado
  fora do app, ele é **desmarcado e some** da lista; o contador de escopo cai e um aviso discreto informa
  ("1 programa marcado saiu da pasta"). Se uma alteração ficar **sem nenhum programa**, vira **órfã** (âmbar) e
  **bloqueia o Executar**. Arquivo novo na pasta entra **desmarcado**.
- **Estados do painel de Programas:** (a) pasta **não configurada** → CTA "Escolher pasta"; (b) pasta **vazia**
  → "Nenhum programa nesta pasta"; (c) pasta **inacessível/removida** (rede caiu) → faixa de erro "Pasta
  indisponível — verifique a conexão" + botão "Tentar de novo", **sem apagar** a seleção; (d) **muitos
  arquivos** → "Voltar ao topo" + densidade compacta.
- **Divisória móvel:** **largura mínima** de cada coluna (nenhuma colapsa a zero); **duplo-clique na divisória
  reseta** à proporção padrão (esquerda maior). Posição lembrada entre sessões.
- **Seleção compartilhada Lote↔Verificar:** a marcação é **um único estado compartilhado** — o que está marcado
  no Lote é o escopo em Verificar; mudar num lugar reflete no outro.
- **Busca × digitação são distintas:** a **Busca** (campo no cabeçalho) **filtra** a lista; a **digitação**
  (type-ahead estilo Explorer) **pula** para o arquivo **sem filtrar**. Coexistem.
- **Critérios de aprovação do mockup (GATE):** as 5 telas navegáveis; Lote com 4 abas, espelho ao vivo
  simulado, stepper, divisória, cartões + alteração órfã, rodapé com motivo do desabilitado; janela de revisão
  com a barreira; tudo no design system (tema claro, IBM Plex, laranja só no "Executar alteração"). **Alvo de
  tela: 1280–1920px** (em 1280 o stepper vira faixa fina, densidade compacta, rodapé fixo).

### 11.3 Melhorias UX incorporadas
- **Cor nunca é o único sinal (daltônicos):** seleção = **caixinha marcada** (+ barra verde de apoio);
  alteração órfã = **ícone ⚠ + texto + 2 botões**, não só o âmbar.
- **Botão desabilitado explica o porquê** em **texto visível ao lado** (não só tooltip): "falta marcar 1
  programa", "alteração 2 sem programas", "nome repetido na alteração 3".
- **Gaveta:** a seta usa **ícone reconhecível (menu)** + **tooltip** + atalho **Ctrl+B**; **na 1ª execução
  abre expandida** (o operador descobre as 5 telas) e depois lembra o último estado.
- **Teclado:** **foco visível** em todos os controles, **ordem de tabulação** lógica (gaveta → stepper →
  compositor → programas → rodapé), além dos atalhos já previstos (Espaço, Ctrl+1..5, Del).
