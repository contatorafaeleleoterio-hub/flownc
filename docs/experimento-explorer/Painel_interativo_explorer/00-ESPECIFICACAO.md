# ESPECIFICAÇÃO CONSOLIDADA — Área de Trabalho & Painel Lateral de Configuração
### FlowNC · Curadoria das 3 sessões de discussão + alinhamento ao `04-DESIGN-SYSTEM.md` (v4.0.0)

**Versão deste documento:** 1.2 · **Data:** 10/07/2026 · **Status:** superado parcialmente pelo ADENDO abaixo (contexto do Mestre = fonte primária)

---

## ⭐ ADENDO v1.2 — Contexto do Mestre (10/07/2026) — FONTE PRIMÁRIA

> Onde este adendo conflitar com o restante do documento, **vale o adendo**. Plano de execução do mockup: `C:\Users\USUARIO\.claude\plans\c-users-usuario-downloads-especificacao-cozy-bird.md` (cópia das decisões abaixo).

**Mudança central:** o **Explorador** deixa de ser backlog (Seção 12) e vira o **coração da experiência**. O FlowNC absorve o ciclo real do operador — Explorador do Windows → Bloco de Notas → área de trabalho do PC → tabelas/planilhas → calculadora — para que ele não precise de nenhuma outra ferramenta.

**Fluxo-alvo:**
1. Operador vive no **Explorador FlowNC** (navegação de pastas, feita para CNC): coluna esquerda de Favoritos/Recentes/árvore, breadcrumb, busca, lista de programas.
2. **Trilho lateral direito multi-funções** (expande o `.drawer-rail` existente, padrão VS Code activity bar; uma gaveta aberta por vez): **Editor 2D de acesso rápido** (substitui o Bloco de Notas; troca ágil de programa), **Calculadora simples**, **Tabelas & Parâmetros** (imagens salvas de tabelas + tabelas de parâmetros criadas no app).
3. Botão **"Preparar lote"** liga checkboxes contextuais + seletor de ponto zero `[G54][G55][G56][G57][+]` + CTA **"Enviar para Área de Trabalho"**.
4. **Área de Trabalho**: lista agrupada por ponto zero (cabeçalhos sticky — resolve a questão 1), drag & drop suave entre grupos, **sem compositor no topo** (todo o espaço central é da lista).
5. **Painel de configuração** = gaveta retrátil direita com **2 formatos**: **humanizado** (Ponto Zero · T/H · RPM · Refrigeração · G68, botões rápidos + "Replicar" por campo — estilo NC-Assistant do CIMCO) e **simples** (as 4 abas Substituir/Inserir/Renomear/Remover + modelos salvos, transplantadas do compositor).
6. Todas as funções existentes migram para gavetas retráteis no trilho direito (resolve a questão 2: gavetas alternáveis, uma por vez).

**Resoluções das questões §14:** (1) cabeçalhos sticky; (2) trilho de abas; (3) só campo RPM no mockup, M3/M4 anotado em `NOTAS-DS.md`; (4) botão "Preparar lote" + abas do trilho; (5) rótulo de refrigeração dinâmico; (7) Explorer NC = centro deste mockup.

**Mockup:** `01-MOCKUP-EXPLORER.html` (cópia do contrato canônico de 10/07/2026). O contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e o DS `03`/`04` **não são tocados**; componentes novos ficam listados em `NOTAS-DS.md` para catalogação após aprovação.

---

> **Atualização 10/07/2026:** as decisões sobre "Editor 2D × painel lateral" e "RPM/M3-M4" foram confirmadas nesta rodada e já estão incorporadas abaixo. Falta só a navegação por Ponto Zero — você pediu para ver as duas opções lado a lado antes de decidir; os mockups comparativos vêm no chat, logo após este documento.

---

## Como ler este documento

Três marcadores indicam a origem de cada decisão:

- ✅ **Decisão já aprovada** — veio de uma das 3 sessões anteriores e não foi contestada em nenhuma outra. Mantida como está.
- 🟡 **Conflito resolvido nesta curadoria** — as sessões diziam coisas diferentes ou incompletas sobre o mesmo ponto. Eu escolhi uma direção e explico o porquê. Reversível se você discordar.
- 🔴 **Questão em aberto** — não dá pra resolver sem uma escolha sua. Vem detalhada na seção 14, e as 3 mais importantes eu já transformei em perguntas rápidas no fim da conversa.

---

## 0. Sobre este documento e as fontes

Você me passou 3 documentos de sessões diferentes (Documento Mestre de Contexto, Briefing da Nova Proposta, Documento de Transferência de Contexto), um print do painel atual, um esboço do painel lateral, e o `04-DESIGN-SYSTEM.md` real do produto. As sessões foram escritas em momentos diferentes e **a mais recente (Doc. de Transferência de Contexto) contradiz uma decisão estrutural das duas primeiras** — isso é tratado na Seção 1, é o conflito mais importante do lote.

| # | Documento | O que definiu | Status nesta curadoria |
|---|---|---|---|
| 1 | Documento Mestre — Work Offset Workspace | Conceito de agrupar por Ponto Zero, gaveta por programa, sidebar de navegação por G54–G57 | Conceito de agrupamento **mantido**; mecanismo de gaveta **substituído** (ver Seção 1) |
| 2 | Briefing — Nova Proposta da Área de Trabalho | Detalha a gaveta (refrigeração M7/M8/M9, ferramenta T→H, RPM+M3/M4, rotação G68), modal de importação | Conteúdo funcional **mantido e migrado** para o painel lateral; parte do fluxo de importação incorporada |
| 3 | Documento de Transferência de Contexto | **Remove a gaveta inferior definitivamente**, introduz painel lateral direito, 3 regiões de tela, Explorer NC | **Vence o conflito estrutural** — é a decisão mais recente, e você confirmou agora que a ideia final é painel lateral |
| — | `04-DESIGN-SYSTEM.md` v4.0.0 | Fonte de verdade de tokens e componentes já implementados | Usado para ancorar todo o vocabulário visual abaixo |
| — | Imagem do painel atual (print) | Estado hoje em produção | Ponto de partida — o que muda e o que não muda |
| — | Esboço do painel lateral (imagem 2) | Intenção mais recente de interação: campos em grupo com ação "Replicar" por campo | Tratado como a referência **mais atual** — onde diverge dos dois primeiros documentos, ela prevalece (é posterior e é o que você indicou como direção final) |

---

## 1. Decisão arquitetural central — a gaveta sai, o painel lateral fica

### 1.1 O conflito
Os Documentos 1 e 2 descreviam uma **gaveta inferior por programa** (clique na seta → expande abaixo da linha, mostra os campos, fecha ao salvar). O Documento 3 diz textualmente: *"A gaveta inferior existente atualmente será completamente removida (...) esta decisão está definitivamente aprovada."* Ele a substitui por um **painel lateral direito único**, contextual, sempre no mesmo lugar.

### 1.2 Resolução
🟡 O painel lateral vence. Todo o conteúdo funcional da gaveta (Ponto Zero, Ferramenta, RPM, Refrigeração, Rotação) é **o mesmo**, só muda o *contêiner* onde ele vive. Isso significa:

- Nunca mais existem duas gavetas abertas ao mesmo tempo — só um programa "ativo" por vez, o painel lateral reflete quem está ativo.
- A lista central fica mais alta/estável, sem linhas que "empurram" as de baixo ao abrir — problema comum de gaveta inline em listas longas.
- Você ganha uma área permanente e previsível para configurar, em vez de conteúdo que aparece e desaparece dentro do fluxo do scroll.

### 1.3 Isso não é uma ideia nova pro seu produto — já existe precedente no seu DS
O padrão "painel desliza da direita, contextual, mesmo lugar sempre" **já está implementado e catalogado** no `04-DESIGN-SYSTEM.md`: o **Editor Deslizante (`.editwrap`)** do Editor 2D já faz exatamente isso (`§4.4`, ativado pela classe `.editing`). Recomendo que o novo painel de configuração **reaproveite a mesma anatomia e os mesmos tokens de motion** do `.editwrap` (entrada lateral, `--t` de transição, mesma lógica de largura) em vez de inventar um componente do zero. Isso também expõe uma questão real de arquitetura — ver Seção 6.5.

### 1.4 Por que isso é a escolha certa em termos de UX (não só "porque o doc mais novo disse")
O padrão resultante é conhecido como **master-detail em contexto**: uma lista à esquerda/centro e um painel de detalhe fixo ao lado, sem navegar de tela e sem modal — o exemplo clássico é um cliente de e-mail (lista de mensagens + painel de leitura). A vantagem sobre a gaveta inline é que o usuário nunca perde a posição na lista, e o painel pode manter estrutura fixa (cabeçalho fixo, rodapé fixo com ação) — isso é literalmente o padrão descrito por sistemas de design como o da ServiceNow para "contextual side panel": cabeçalho fixo, corpo com conteúdo, rodapé fixo com ações.

---

## 2. Arquitetura geral da tela

Sem mudança em relação ao Documento 3 — só destrinchando:

| Região | Conteúdo | Muda nesta proposta? |
|---|---|---|
| **Menu lateral esquerdo** | Navegação global do app (Edições em Lote, Editor NC, Verificador, Calculadoras...) | Não. Mantido como está hoje. |
| **Área central** | Lista de programas, agora agrupada por Ponto Zero | Sim — ganha agrupamento, perde a barra de abas Substituir/Inserir/Renomear/Remover do topo |
| **Painel lateral direito** | Toda a configuração — de programa individual ou de ação em lote | Novo — substitui a gaveta inferior e a barra superior de edição |

*(Fiz um diagrama da estrutura geral e dos 3 estados do painel — está no chat, fora deste arquivo.)*

---

## 3. Área Central — lista de programas

### 3.1 Agrupamento por Ponto Zero
✅ Mantido de todos os 3 documentos: a lista deixa de ser plana e passa a ser organizada por grupo (G54, G55, G56, G57, + novo). Grupos vazios continuam visíveis.

🔴 **O que não está resolvido:** os Documentos 1 e 2 desenhavam uma **sidebar dedicada** de navegação por Ponto Zero (abas verticais compactas, ~30% mais estreitas que a primeira versão, sincronizada com o scroll). O Documento 3 nunca reencaixa essa sidebar dentro da nova estrutura de 3 regiões — ele só fala do menu global à esquerda, que é outra coisa.

Minha leitura do esboço mais recente (a imagem que você mandou) é que o agrupamento aparece como **cabeçalho de seção dentro da própria lista** — `G54 (15 programas) ›` com contagem e chevron, no estilo acordeão — e não como uma coluna extra. Isso também é coerente com o próprio objetivo do Documento 3 de *aumentar a quantidade de programas visíveis por tela* ao remover a barra superior: adicionar uma segunda sidebar reintroduziria a perda de largura horizontal que essa remoção tentou resolver. É também um padrão consolidado (Gmail por categoria, macOS Finder "agrupar por", views agrupadas do Airtable/Notion).

**Proposta (cabeçalho de seção fixo/sticky):**
- Cabeçalho por grupo, com `position: sticky` no topo da área central enquanto o grupo estiver em viewport (substitui a sincronização scroll↔sidebar dos Docs 1/2 por algo mais simples: o próprio cabeçalho do grupo atual "gruda" no topo).
- Conteúdo do cabeçalho, herdado do Doc. 1: nome do ponto zero, contagem de programas, botão de import rápido (ícone pasta) direto para aquele grupo, chevron de colapsar/expandir.
- Navegação por teclado (seta cima/seta baixo) continua funcionando dentro da lista linear — não precisa de um componente de navegação à parte.

Isso é uma mudança de meio de implementação, não de conceito — mas como é uma reversão de um desenho bem detalhado nos Docs 1/2, **está entre as perguntas do fim** (pergunta 1).

### 3.2 Toolbar da área central
✅/🟡 O Documento 3 remove a barra de abas Substituir/Inserir/Renomear/Remover do topo. O que sobra ali precisa de um novo lar. Meu recorte, reaproveitando containers que **já existem no DS** (`.work-toolbar`, `.work-toolbar__actions` — cf. changelog 2.12.0):

`[Buscar programa...] [+ Adicionar programas] [⋮ Ações em lote ▾] [Limpar edições]`

- **Adicionar programas** — inalterado.
- **Ações em lote** — 🟡 novo ponto de entrada que eu proponho para as 4 ações que saíram do topo (Substituir/Inserir/Renomear/Remover). Ao clicar, abre o painel lateral no modo "Ação em lote" (Seção 6). É uma recomendação de baixo risco — se preferir outro ponto de entrada (por exemplo, dentro do próprio estado vazio do painel), é fácil de trocar depois.
- **Limpar edições** — já existe (2.12.0), mantido, com o modal de confirmação condicional que já está catalogado.

### 3.3 Importação de programas
🟡 Concilia Doc. 1 (botão de import por grupo, sem confirmação) com Doc. 2 (modal perguntando o grupo, pré-selecionado). Os dois fluxos não competem, atendem contextos diferentes:

| Caminho | Gatilho | Comportamento |
|---|---|---|
| Import rápido por grupo | Ícone de pasta no cabeçalho do grupo (Seção 3.1) | Vai direto para aquele grupo, sem diálogo |
| Import genérico | Botão "Adicionar programas" da toolbar | Abre modal perguntando o Ponto Zero de destino, pré-selecionado = grupo visível no momento (ou o último usado) |

### 3.4 Drag & drop
✅ Mantido dos Docs 1/2, sem alteração: arrastar do Windows para dentro de um grupo importa; arrastar entre grupos move; arrastar dentro do grupo reordena.

### 3.5 Programa ativo — destaque visual
✅ Do Doc. 3: só existe um programa ativo por vez. Ao clicar em outro, o painel lateral troca de conteúdo automaticamente, sem fechar e reabrir. Destaque: borda esquerda em `--brand-orange` + fundo levemente realçado — reaproveita a mesma lógica de `.exprow.open` já existente no DS, só troca o gatilho (era clique-no-chip-que-expande-embaixo, passa a ser clique-que-atualiza-o-painel-ao-lado).

### 3.6 Indicadores
✅ 100% mantidos como já estão implementados — não criar padrão novo. Isso já está bem coberto no seu DS: chips de 24px, 5 estados (pendente/aplicada/não encontrada/conflito/órfã), badges de conclusão (planejado/executado/parcial), overflow `+N`. Nada disso muda com a introdução do painel lateral.

---

## 4. Painel Lateral Direito — anatomia geral

### 4.1 Estrutura fixa (os 3 estados compartilham a mesma "casca")
Seguindo o padrão consolidado de contextual side panel (cabeçalho fixo → conteúdo rolável → rodapé fixo com ação primária):

```
┌─────────────────────────────┐
│ CABEÇALHO (sticky)          │  nome/título do contexto + fechar (x)
├─────────────────────────────┤
│                             │
│ CONTEÚDO (scroll)           │  muda conforme o estado (Seção 5 / 6)
│                             │
├─────────────────────────────┤
│ RODAPÉ (sticky)             │  ação primária (CTA laranja)
└─────────────────────────────┘
```

### 4.2 Os 3 estados do painel

| Estado | Quando aparece | Conteúdo |
|---|---|---|
| **Vazio / idle** | Nada selecionado, nenhuma ação em lote iniciada | Mensagem "Selecione um programa ou escolha uma ação." (texto do Doc. 3, mantido) |
| **Programa individual** | Clique em qualquer programa da lista | Informações + Configurações daquele programa (Seção 5) |
| **Ação em lote** | Clique em "Ações em lote" ou escolha de uma das 4 ações | Formulário da ação selecionada + contador de seleção (Seção 6) |

Regra herdada do Doc. 3, mantida: **nunca coexistem dois modos ao mesmo tempo.** Entrar em modo "Ação em lote" desmarca o programa individual ativo (e vice-versa).

### 4.3 Largura e comportamento em telas de 17"
O público-alvo declarado no Doc. 1 (Seção 6) é monitor comum de 17" / computador industrial — normalmente 1366×768 ou 1280×1024, a mesma faixa em que o DS já documenta compactação forçada da sidebar (`"Sidebar sem Scroll em 1366x768"`, §4.5). Menu global + lista central + painel lateral fixo como 3ª coluna é apertado nessa resolução.

🟡 Recomendação: painel lateral com **largura fixa reaproveitando a mesma medida já usada pelo `.editwrap`** (regra do próprio DS, §2: *"Repetir medidas existentes é regra; inventar novo número é exceção"*), e comportamento responsivo idêntico ao que o Editor 2D já resolve nessa faixa de resolução — ou seja, você não está resolvendo um problema novo, é o mesmo problema que o `.editwrap` já resolve hoje.

---

## 5. Painel Lateral — estado "Programa individual"

### 5.1 Cabeçalho
Nome do arquivo (`.mono`, já é o padrão de nome de programa no DS) + botão fechar. Se o programa tiver avisos pendentes, o `.warn-badge` já existente aparece aqui também (mesma lógica da linha da lista).

### 5.2 Bloco Informações
✅ Do Doc. 3: nome, tamanho, data de modificação, outras infos relevantes — somente leitura.

### 5.3 Bloco Configurações
🟡 A ordem dos campos segue o esboço mais recente (imagem 2), que reorganiza e enxuga a ordem original do Documento Mestre (que tinha Ferramenta e Compensação em duas linhas separadas antes do Ponto Zero). A imagem consolida Ferramenta+Compensação numa linha só — mais compacto, menos scroll dentro do painel, alinhado com a filosofia de "reduzir cliques e espaço" que todos os 3 documentos repetem.

**Ordem final proposta:**

1. **Ponto Zero** — botões segmentados quadrados e compactos `[G54][G55][G56][G57][+]`, sem dropdown (✅ Doc. 1). Ativo em laranja. Trocar aqui move o programa de grupo automaticamente ao salvar, **sem confirmação adicional** (✅ Doc. 1/3).
2. **Ferramenta & Compensação** — campos `T` e `H` lado a lado. Selecionar T preenche H automaticamente pelo mesmo número (T5 → H5); o operador pode depois editar ou remover H e T manualmente (✅ Doc. 2). 🟡 Simplifiquei o seletor de "grade T1–T20" do Doc. 2 para campo numérico direto com auto-preenchimento, que é o que o esboço mais recente mostra — mais rápido de operar com teclado/mouse do que escolher num grid de 20 botões, e ainda comporta adicionar ferramentas fora da faixa 1–20.
3. **RPM / Rotação Máxima** — campo numérico editável, com detecção automática do valor existente no programa. Se houver múltiplos RPM no mesmo arquivo, aviso de conflito, permitindo ainda assim fixar um valor único (✅ Doc. 2). ⚠️ **Ver conflito de M3/M4 abaixo — decisão pendente.**
4. **Refrigeração** — botões segmentados mutuamente exclusivos `M7 (ar comprimido) · M8 (fluido) · M9 (desligada)` (✅ Doc. 2, confirmado pela imagem). *Nota: no seu esboço o rótulo do bloco diz "(FLUIDO)" mas o botão ativo mostrado é M9 (desligada) — parece inconsistência do próprio rascunho, não uma decisão; vale conferir antes de implementar.*
5. **Rotação de Peça (G68)** — desligado por padrão; ao ativar, revela ângulo e sentido de rotação (✅ Doc. 2). O operador nunca vê G68 diretamente, só "ativar/ângulo/sentido" — o sistema traduz para o código correspondente ao comando (Fanuc na v1).

**Campo removido do escopo, confirmado nos 3 documentos:** Feed (F) e Safe Z ficam para uma fase futura, só se forem comprovadamente necessários em fábrica (✅ Doc. 1, Seção 17–18).

### 5.4 Ação "Replicar" por campo
🟡 O esboço mais recente mostra um link "Replicar" (ou "Replicar grupo") ao lado de cada bloco de configuração, e não um único botão genérico "Aplicar em todos" como os Docs 1/2 descreviam. Adoto essa versão por ser mais granular e mais segura — o operador replica só o campo que quer, no momento que quer, reduzindo o risco de sobrescrever configurações de outros campos por engano (esse é exatamente o tipo de cuidado que o próprio Doc. 2 pedia para a versão "aplicar em todos os pontos zero": *"essa interação ainda deverá ser estudada para evitar alterações acidentais"*).

- Escopo padrão do "Replicar": os demais programas do **mesmo grupo de Ponto Zero** visível no momento (herdado do Doc. 2).
- Escopo "replicar para todos os pontos zero": mantido como ideia futura, não desta fase — exige uma confirmação explícita quando for implementado, por segurança.
- **Reaproveitar o padrão de desfazer que seu próprio DS já documenta** (changelog 2.9.0 — snackbar "Desfazer" de 5s que desfaz exatamente a leva recém-aplicada). "Replicar" é essencialmente uma leva de edições em lote disparada a partir do painel individual — não precisa de mecanismo novo de undo, o que já existe serve.

### 5.5 Rodapé
✅ "Finalizar Setup" / "Salvar Configuração" (Doc. 1) — CTA laranja de 56px (`.cta`, o único no painel, reservado pela regra do DS §2.3 para a ação terminal). Ao salvar: painel permanece com o programa, indicadores aparecem na lista, e a seleção não se perde — segue o padrão já implementado de reset de seleção só depois de "Adicionar alterações"/"Executar" (2.9.0).

---

## 6. Painel Lateral — estado "Ação em lote"

### 6.1 Ponto de entrada
🟡 Minha recomendação (ver 3.2): botão "Ações em lote" na toolbar da área central. Ao clicar, abre um seletor (reaproveitando o componente `.tabs-wrap` que já existe — antes ficava fixo no topo, agora fica dentro do painel) com as 4 opções: **Substituir · Inserir · Renomear · Remover**.

### 6.2 Anatomia do formulário (Substituir como referência, igual ao painel atual)
```
Substituir | Inserir | Renomear | Remover   ← .tabs-wrap, agora dentro do painel

DE (código atual)     →     PARA (novo código)
[ex: G54 ▾]                 [ex: G55 ▾]

＋ Adicionar edição aos arquivos
```
Campos e lógica idênticos ao que já existe hoje no topo do painel (print enviado) — só o contêiner muda de lugar.

### 6.3 Checkboxes contextuais
✅ Do Doc. 3, decisão importante: os checkboxes da lista **não ficam visíveis permanentemente**. Só aparecem quando uma ação em lote está configurada e pronta para seleção. A área clicável do checkbox é maior que o quadrado em si, e nesse modo, clicar em qualquer parte da linha seleciona/deseleciona — nunca abre o painel individual (isso evita o erro clássico de "cliquei achando que ia marcar e abriu outra coisa").

⚠️ Vale uma ressalva de UX que vale a pena guardar: esconder controles de seleção por padrão só funciona bem se houver uma pista visual clara de que a ação em lote existe — é exatamente o papel do botão "Ações em lote" sempre visível na toolbar (ele *é* a affordance). Sem esse gatilho visível, esconder os checkboxes vira um recurso que ninguém acha.

### 6.4 Fluxo completo
```
Ações em lote → escolher Substituir/Inserir/Renomear/Remover
→ painel muda para o formulário
→ configurar DE/PARA (ou equivalente)
→ checkboxes aparecem na lista
→ selecionar programas
→ "Adicionar edição aos arquivos"
→ indicadores aparecem, seleção zera, snackbar de desfazer (5s)
```

### 6.5 🔴 Ponto de atenção arquitetural que nenhum dos 3 documentos resolve
O Documento 3 também planeja que o **Editor NC** (Editor 2D) abra "na lateral direita, sem trocar de tela" — e o DS confirma que isso já existe hoje via `.editwrap`. Ou seja: **o painel de configuração (este documento) e o Editor 2D vão disputar o mesmo espaço lateral direito.** Nenhuma das 3 sessões trata desse choque. É a pergunta 2 lá no fim — três caminhos possíveis, dou mais detalhe por lá.

---

## 7. Execução — sem alteração estrutural
✅ Mantido dos 3 documentos: "Executar" abre relatório, com checkboxes **por grupo de Ponto Zero** (não por programa — isso é uma seleção diferente da seleção em lote da Seção 6, os dois convivem em momentos diferentes do fluxo) para decidir quais grupos participam daquela execução. Depois de confirmar, programas continuam na área, só os indicadores pendentes somem, fica só o ✓ de concluído.

---

## 8. Tokens de design aplicados

| Token | Valor real (do seu DS) | Uso nesta proposta |
|---|---|---|
| `--brand-orange` / `--accent` | `#E85D04` | Única cor de ação: CTA do rodapé do painel, botão de Ponto Zero/Refrigeração ativo, indicador de programa ativo na lista |
| `--brand-orange-lt` | `#FF7A1E` | Estados hover dos elementos em laranja |
| `--brand-blue` | `#2E6BE6` | Estrutura, foco, informação neutra — nunca como ação |
| `--brand-blue-lt` | `#5AA0FF` | Apoio/realce de foco |
| Fundo App Claro | `#E8ECF4` | Fundo da tela (tema atual do painel, confirmado pelo print) |
| Espaçamento | `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64` | Todo o padding interno do painel e gaps entre blocos de configuração devem cair nessa escala — nenhum valor "no olho" |
| Raio | `2 · 4 · 8 · 14 · pill` | Botões segmentados (Ponto Zero/Refrigeração) em `pill` ou `8`; campos em `4` |
| Elevação | `0 / 1 (--shadow) / 2 (--shadow-2)` | Painel lateral usa elevação 1 (é um painel flutuante sobre a área central) |
| Motion | `--t-fast .12s · --t .18s · --t-slow .3s` | Entrada/saída do painel lateral reaproveita o mesmo timing do `.editwrap` |
| Altura CTA | `56px` | Botão "Finalizar Setup / Salvar Configuração" — único por tela |
| Altura botão padrão | `44px` | Botões dos blocos de configuração |
| Altura campo | `40px` | Campos numéricos (T, H, RPM, ângulo) |
| Largura campo padrão | `190px` | Referência para os campos do painel — não inventar largura nova |
| Tipografia UI | IBM Plex Sans (400/600/700) | Rótulos, botões |
| Tipografia código/número | IBM Plex Mono (500/600/700) | Nome de programa, valores de RPM/coordenadas |

**Componentes existentes a reaproveitar (nenhum componente novo do zero):**
`.editwrap` (mecânica do painel lateral) · `.tabs-wrap` (sub-navegação Substituir/Inserir/Renomear/Remover, agora dentro do painel) · `.work-toolbar` / `.work-toolbar__actions` (toolbar da área central) · `.chip` / `.aviso` / `.edited-mark` (indicadores, sem mudança) · `.cta` / `.cta.md` / `.ghost` (botões) · `.drawer-rail` / `.drawer-tab` (candidato a resolver o choque Editor×Painel da Seção 6.5, pergunta 2).

---

## 9. Estados, interações e microinterações

| Elemento | Trigger | Comportamento | Motion |
|---|---|---|---|
| Cabeçalho de grupo | Scroll entra na área do grupo | Fixa no topo (sticky) | — |
| Cabeçalho de grupo | Clique no chevron | Expande/colapsa a lista do grupo | `--t-fast`, respeitando `prefers-reduced-motion` |
| Painel lateral | Seleção de programa / início de ação em lote | Desliza da direita (ou troca de conteúdo se já aberto) | `--t`, mesma curva do `.editwrap` |
| Linha de programa | Clique (fora do modo seleção) | Vira "ativo", painel lateral atualiza | destaque `--t-fast` |
| Botão "Replicar" | Clique | Aplica a outros programas do grupo + snackbar "Desfazer" 5s | reaproveita `toast-slide-in` já catalogado |
| Checkbox contextual | Entrar em modo Ação em lote | Aparece na lista, área clicável ampliada | `--t-fast` |
| Botões segmentados (Ponto Zero / Refrigeração) | Clique | Ativo muda para laranja, anterior desmarca | instantâneo, sem transição decorativa |
| G68 (Rotação de peça) | Toggle ligado | Revela campos de ângulo/sentido | `slideDown`, igual ao padrão já usado em `.exprow-expand` |

---

## 10. Casos-limite

| Situação | Comportamento proposto |
|---|---|
| Grupo de Ponto Zero vazio | Continua visível, cabeçalho mostra "0 programas", sem placeholder chamativo |
| RPM com múltiplos valores no mesmo arquivo | Aviso de conflito inline no campo, operador ainda pode fixar um valor único (já coberto pelo padrão de aviso `.aviso.warn` existente) |
| Painel individual aberto + usuário inicia Ação em lote | Painel individual fecha, programa perde destaque de ativo, entra modo lote (regra da Seção 4.2) |
| Painel individual aberto + usuário abre Editor 2D no mesmo programa | 🔴 depende da resposta à pergunta 2 |
| Muitos avisos/chips em um programa | Já resolvido pelo overflow `+N` existente — nenhuma mudança |
| Tela em resolução baixa (17"/1366×768) | Painel lateral segue o mesmo comportamento responsivo já validado pelo `.editwrap` (Seção 4.3) |

---

## 11. Acessibilidade
✅ Segue os princípios já declarados no seu DS (§1 e §4.2), aplicados aqui:
- Botões segmentados (Ponto Zero, Refrigeração) usam `aria-pressed`, nunca dependem só da cor laranja para indicar "ativo" — combinar com contorno/peso de fonte.
- Navegação por teclado: setas cima/baixo movem entre programas da lista e atualizam o painel; `Tab` percorre os campos do painel na ordem visual; `Esc` fecha o painel e desmarca o ativo.
- Foco visível em todo elemento interativo via `--ring`, já é padrão do produto.
- Cabeçalho de grupo como `role="button"` com `aria-expanded`, seguindo o mesmo contrato do padrão de acordeão (WAI-ARIA Accordion Pattern).
- Contraste mínimo AA (4,5:1) em todos os textos e ícones do painel, consistente com o que o DS já audita automaticamente.

---

## 12. Explorer NC — backlog, fora do escopo desta rodada
O Documento 3 introduz o Explorer NC (ambiente separado de navegação de arquivos, tipo Explorador do Windows) como próxima fronteira do produto, mas o próprio documento já lista isso como "questão em aberto" e recomenda não aprofundar antes de validar a Área de Trabalho. Mantenho essa recomendação: o conteúdo já levantado (árvore de pastas, favoritos, recentes, integração com Editor NC) fica registrado aqui como backlog, sem detalhamento nesta especificação, para não misturar dois escopos de decisão.

---

## 13. Tabela-mestre de conflitos resolvidos nesta curadoria

| Conflito | Doc. 1/2 diziam | Doc. 3 / imagem mais recente dizia | Resolução aqui |
|---|---|---|---|
| Mecanismo de edição | Gaveta inline por linha | Painel lateral único, gaveta removida | Painel lateral vence (Seção 1) |
| Navegação por Ponto Zero | Sidebar dedicada compacta | Não resolvido | 🔴 Cabeçalhos sticky propostos, mas é pergunta (Seção 3.1) |
| "Aplicar em todos" | Botão único, escopo do grupo | Esboço mostra "Replicar" por campo | Replicar por campo vence (Seção 5.4) |
| Ferramenta/Compensação | Grid T1–T20 + H separado em 2 linhas | Esboço mostra T/H numérico numa linha | Campo numérico com auto-preenchimento vence (Seção 5.3) |
| RPM: direção do fuso | Doc. 1 remove M3/M4; Doc. 2 mantém M3/M4 | Esboço não mostra o campo (inconclusivo) | 🔴 Não resolvido, é pergunta (Seção 14) |
| Import de programas | Botão por grupo, sem modal (Doc.1) vs. modal com escolha de grupo (Doc.2) | — | Os dois convivem, contextos diferentes (Seção 3.3) |
| Checkboxes | Por grupo, na Execução (Doc.1) vs. por programa, contextual em Ação em lote (Doc.3) | — | Não é conflito real — são dois momentos distintos do fluxo, mantidos os dois (Seções 6.3 e 7) |
| Espaço lateral direito | Doc. 3 planeja Editor NC *e* painel de config, ambos "na lateral direita" | — | 🔴 Não resolvido, é pergunta (Seção 14) |

---

## 14. Questões em aberto — precisam da sua decisão

As 3 primeiras eu já transformei em perguntas rápidas logo depois deste documento. As demais ficam registradas aqui para quando quiser retomar.

1. **Navegação por Ponto Zero** — sidebar dedicada (Docs 1/2) ou cabeçalhos de seção sticky na lista central (proposta desta curadoria)? *(pergunta 1)*
2. **Espaço lateral direito compartilhado** entre painel de configuração e Editor 2D — fecham um pro outro abrir? Viram abas dentro do mesmo trilho (reaproveitando `.drawer-rail`/`.drawer-tab` já existente)? Editor abre por cima, temporário? *(pergunta 2)*
3. **RPM — M3/M4**: remover (Doc. 1) ou manter como campo (Doc. 2)? *(pergunta 3)*
4. Ponto de entrada de "Ações em lote" — toolbar da área central (minha recomendação) ou dentro do estado vazio do painel lateral?
5. Rótulo do bloco de Refrigeração no esboço diz "(FLUIDO)" mas mostra M9 ativo — confirmar se é inconsistência do rascunho.
6. "Replicar para todos os pontos zero" (não só o grupo atual) — vale desenhar já a confirmação de segurança, ou fica mesmo para depois?
7. Arquitetura completa do Explorer NC — fora de escopo por ora (Seção 12), mas fica registrado que ainda precisa de uma rodada dedicada.

---

## 15. Referências de UX usadas como ponto de partida
- **Master-detail em contexto** (padrão clássico tipo cliente de e-mail: lista + painel de detalhe fixo, sem modal, sem trocar de tela) — base conceitual do painel lateral.
- **Contextual side panel** (cabeçalho fixo, conteúdo rolável, rodapé fixo com ação) — referência de anatomia usada na Seção 4.
- **Padrão de acordeão / sticky section headers** (agrupamento por categoria sem gastar uma coluna extra) — base da proposta da Seção 3.1.
- **Boas práticas de bulk-edit** (seleção contextual só quando há uma affordance visível clara; ação bruta de "aplicar tudo" tende a ser mais arriscada que ações granulares com desfazer) — base da Seção 5.4 e do alerta da Seção 6.3.

---

## 16. Próximos passos sugeridos
1. Responder as 3 perguntas rápidas (ou ajustar minhas recomendações).
2. Com isso fechado, criar o mockup funcional em HTML (conforme já previsto no Briefing original), numa cópia isolada do painel atual — nada disso toca o painel aprovado em produção.
3. Validar o mockup com fluxo real de operador antes de qualquer implementação em Python/PySide6.
