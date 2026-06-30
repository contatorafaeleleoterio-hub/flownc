# FlowNC — Editor de Código CNC (Editor 2D)
### Especificação de Design & Interação · v1 · 27/06/2026
> Documento **só de design e interação** (não de implementação). Serve de base para construir o mockup navegável. Consolida: pesquisa de mercado (`FlowNC_Editor_CNC_Planejamento_v1.md`) + entrevista de refino com o Mestre (8 decisões) + propostas de melhoria.
> Fidelidade obrigatória ao contrato visual `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e ao Design System `docs/_canonico/03-DESIGN-SYSTEM.html`. Herda rail, tema e identidade FlowNC.

---

## 1. O que é esta tela (em uma frase)
Uma página de **edição completa de programas G-code**, estilo IDE leve, com **paleta de snippets clicáveis** à esquerda, **lista de programas compartilhada com o Lote** à direita e uma **barra-guia** no rodapé que narra cada ação. Objetivo do usuário: **abrir → corrigir/criar → salvar → puxar na máquina, muito rápido e sem erro.**

Convive com o **editor simples** que já existe na lateral do painel Lote: aquele continua para *verificações rápidas*; **este Editor 2D é para edição robusta, criar do zero ou partir de um programa existente.**

---

## 2. Decisões travadas na entrevista (fonte de verdade)

| # | Tema | Decisão |
|---|------|---------|
| D1 | Paleta de snippets | **Painel fixo ao lado** (não flyout). Ícones de família trocam o conteúdo de uma coluna fixa entre paleta e editor. Nunca tapa o código, nunca fecha sozinho. Busca no topo. |
| D2 | Inserção (base) | **Clique insere no ponto do cursor + botão "substituir seleção"** quando há texto selecionado. |
| D3 | Inserção (avançada) | **Cursor inteligente** confirmado (ver §6): clicar em cima de um código = modo *substituir*; andar até espaço vazio = modo *inserir*; encontrar outro código = volta a *substituir*; **Enter aplica**. |
| D4 | Painel direito | **Lista de programas compartilhada** com o Lote (mesma "área de trabalho"). Aba reduzida, só infos básicas, programas empilhados, navegação direta entre eles. Feedback visual na linha (editado / precisa salvar). |
| D5 | Sincronização Lote↔Editor | **Tempo real de estado**: editar aqui marca o programa no Lote ("editado / precisa salvar"). **Gravação no disco é explícita** (salvar), permitindo desfazer. |
| D6 | Barra-guia | **Barra fixa no rodapé** do editor: discreta, sempre visível, histórico de ~3 linhas empurrando para baixo. Narra o estado/ação e dá dicas. |
| D7 | Editor simples do Lote | **Mantido** — é para conferência rápida. Os dois coexistem com papéis distintos. |
| D8 | Escopo do mockup | **Visão completa (todas as fases)** desenhada, ainda que implementada por etapas. |
| — | Dialeto | **Fanuc é o foco.** Seletor presente; Haas/Siemens/Mazak visíveis como "em breve" (desabilitados). |
| — | Snippets | **Editáveis (CRUD)** — biblioteca "Meus snippets" gerenciável pelo usuário. |

---

## 3. Anatomia da tela (4 zonas + rodapé)

```
┌──────┬───────────────┬────────────────────────────┬──────────────────┐
│      │  ② PALETA      │   ③ EDITOR (centro)         │ ④ PROGRAMAS      │
│  ①   │  [busca......] │ [Fanuc▾] O1000.nc  ● editado│ (compartilhada)  │
│ RAIL │  ┌──┐ Código G │ ┌────────────────────────┐ │ ▸ O1000  ● edit. │
│ Flow │  │G │ Código M │ │ 1  %                    │ │ ▸ O1001          │
│  NC  │  │M │ Ciclos   │ │ 2  O1000               │ │ ▸ O1002  ◌ aberto│
│      │  │⟳ │ Cabeçalho│ │ 3  G90 G17 G40 G49 G80 │ │ ▸ O1003          │
│      │  │⌂ │ Sub-rot. │ │ 4  G54                 │ │                  │
│      │  │★ │ Meus     │ │ 5  ...                 │ │ [+ novo do zero] │
│      │  └──┘ snippets │ └────────────────────────┘ │                  │
│      │                │                            │                  │
├──────┴───────────────┴────────────────────────────┴──────────────────┤
│ ⑤ BARRA-GUIA   ⌨ "Substituir G80 → ? · Enter aplica · Esc cancela"     │
│                (histórico de ~3 linhas, mais recente embaixo)          │
└───────────────────────────────────────────────────────────────────────┘
   ①        ②                  ③                        ④
```

### ① Rail FlowNC (herdado)
Sem mudança. Apenas adiciona/realça o item de navegação **"Editor"**. Mesma logo, mesmos tokens.

### ② Paleta de snippets (coluna fixa) — D1
- **Tira estreita de ícones** de família, colada à esquerda da paleta: Código G · Código M · Ciclos fixos · Cabeçalho · Sub-rotinas · ★ Meus snippets.
- **Campo de busca no topo** = busca **global** (varre todas as famílias; ao digitar, ignora a família selecionada e mostra resultados de tudo).
- **Lista de snippets** abaixo: cada item mostra **título curto + prévia de 1 linha** do código. Item tem ação de inserir (clique) e um menu "⋯" (editar/duplicar/excluir — CRUD).
- Família selecionada fica destacada. Trocar de família **troca o conteúdo da mesma coluna** (não abre nada flutuante).
- Estado vazio de "Meus snippets": convite "Crie seu primeiro snippet" + botão.

### ③ Editor (centro) — área principal
- **Topo do editor:** seletor de dialeto `[Fanuc ▾]` (demais "em breve", desabilitados) · nome do arquivo `O1000.nc` · indicador de estado **● editado / ✓ salvo** · ações rápidas (ver §5).
- **Corpo:** numeração de linha, *syntax highlight* Fanuc, cursor, seleção. Linha atual destacada.
- **Sem painel de docs fixo no MVP**; significado do G/M-code aparece por **hover/tooltip** (Fase 2) e, opcionalmente, na barra-guia.

### ④ Lista de programas (direita, compartilhada) — D4/D5
- É a **mesma "área de trabalho" do Lote** — mesma pasta, mesma seleção. Não é uma lista paralela.
- **Versão reduzida:** só o essencial por linha — nome do programa + **status visual**:
  - `◌ aberto` (sendo visto agora)
  - `● editado / precisa salvar` (mudou, ainda não gravado)
  - `✓ salvo` (em disco)
- **Navegação:** clicar num programa abre-o no editor central (troca o conteúdo). Programas empilhados, um abaixo do outro.
- **Botão "＋ novo do zero"** e **"＋ a partir deste"** (duplica o selecionado como base).
- Esse mesmo status (`● editado`) **aparece no painel Lote em tempo real** — é o elo de D5.

### ⑤ Barra-guia (rodapé) — D6
- Faixa **baixa e discreta**, largura do editor, sempre visível.
- Mostra as **últimas ~3 mensagens**, a mais recente embaixo, as antigas sobem e somem (estilo histórico/console suave).
- **Não é decorativa:** ela *narra o que está acontecendo e o que fazer a seguir*. Exemplos de mensagens em §7.
- Tom: instrução curta, verbo no início, atalho ao final. Sem jargão.

---

## 4. Fluxos principais (jornadas)

### F1 — Correção relâmpago ("clique, salva, puxa na máquina")
1. Usuário está no **Lote**, vê um programa, clica → abre no **Editor 2D**.
2. Clica em cima do código errado (ex.: `G80`). Cursor entra em **modo substituir** (barra-guia avisa).
3. Digita o certo / escolhe um snippet → **Enter** aplica. Estado vira **● editado**.
4. **Salvar rápido** (botão ou `Ctrl+S`) → grava em disco, status vira **✓ salvo**, e o Lote some o aviso.
5. (Opcional) **"Enviar à máquina"** se esse atalho existir no fluxo — processo contínuo, poucos cliques.

### F2 — Criar do zero
1. Lista da direita → **＋ novo do zero**. Editor abre vazio (ou com cabeçalho-padrão via snippet).
2. Monta o programa clicando snippets da paleta (Cabeçalho → T/M06 → ciclos → G28...).
3. Salvar → entra na área de trabalho/lista.

### F3 — Partir de um existente
1. Seleciona programa → **＋ a partir deste** (duplica como rascunho com novo nome).
2. Edita e salva como novo.

### F4 — Editar aqui e voltar ao Lote (sincronização)
1. Edita `O1000` (não salva). Volta ao Lote.
2. No Lote, `O1000` aparece marcado **● editado / precisa salvar** + aviso sutil.
3. Usuário pode voltar ao Editor e salvar; nada é gravado sem ação explícita (D5).

### F5 — Gerenciar "Meus snippets" (CRUD)
- Criar: a partir de seleção no editor ("salvar como snippet") **ou** botão na família ★.
- Editar / duplicar / excluir via menu "⋯" do item. Confirmação só em excluir.

---

## 5. Ações essenciais do dia a dia (sempre à mão)
Estas precisam estar **visíveis e rápidas** (barra de ação do editor + atalhos):
- **Salvar** (`Ctrl+S`) — grava em disco; feedback imediato no status.
- **Desfazer / Refazer** (`Ctrl+Z` / `Ctrl+Y`) — rede de segurança; obrigatório.
- **Substituir seleção** — aparece quando há texto selecionado (D2).
- **Inserir snippet** — clique na paleta.
- **(Avaliar) Enviar à máquina / abrir pasta** — atalho final do fluxo F1.
- **Buscar/Substituir** no código (`Ctrl+F` / `Ctrl+H`) — Fase 2, mas reservar o lugar no mockup.

---

## 6. O "cursor inteligente" (interação-chave) — D3

A lógica que o Mestre descreveu, formalizada para o mockup. **Princípio: editar um pedaço da linha, não a linha inteira.** O usuário cola/troca *em um ponto* da linha.

**Comportamento ao navegar com o cursor pelo código:**
- Cursor **em cima de um token de código** (ex.: `G80`, `M06`, `T01`) → **MODO SUBSTITUIR**. O token fica realçado. Barra-guia: *"Substituir `G80` — digite o novo ou escolha um snippet · Enter aplica · Esc cancela."*
- Cursor **anda para o lado e cai em espaço vazio** entre tokens → **MODO INSERIR**. Mostra um ponto de inserção (caret). Barra-guia: *"Inserir aqui — digite ou escolha um snippet · Enter aplica."*
- Continua andando e **encontra o próximo token** → volta a **MODO SUBSTITUIR** daquele token.
- **Enter** confirma a ação do modo atual; **Esc** cancela e volta ao texto.

**Por que isso é bom (e seguro):** o usuário não precisa decidir "inserir vs substituir" antes — o editor *diz* o que vai acontecer conforme ele se move, e a barra-guia confirma em palavras. Reduz erro de quem não é técnico.

**Camadas de uso (para não confundir iniciante):**
- **Base (D2):** clique posiciona; com texto selecionado aparece **botão "Substituir seleção"**. Funciona sem entender o cursor inteligente.
- **Avançado (D3):** o cursor inteligente é o *modo natural* de mexer ponto-a-ponto. A barra-guia ensina enquanto a pessoa usa.

> **A validar no mockup:** marcação visual do token em "substituir" (fundo/contorno) vs. caret de "inserir". Manter consistente com o highlight de sintaxe para não poluir.

---

## 7. Barra-guia — biblioteca de mensagens (exemplos)
Padrão de boas práticas (status bar instrutiva, à la IDEs). Mensagens curtas, acionáveis:

| Situação | Mensagem |
|----------|----------|
| Clicou num snippet na paleta | "`G81` selecionado — clique no código onde inserir, ou Enter para colar no cursor." |
| Cursor sobre um token | "Substituir `G80` — digite o novo ou escolha um snippet · Enter aplica · Esc cancela." |
| Cursor em espaço vazio | "Inserir aqui — Enter aplica · ← → para mover o ponto." |
| Aplicou alteração | "✓ `G80` substituído por `G81`. Ctrl+Z desfaz." |
| Tem mudança não salva | "Programa editado — Ctrl+S para salvar e atualizar o Lote." |
| Salvou | "✓ Salvo. O Lote já reflete a versão nova." |
| Dialeto bloqueado | "Haas chega em breve — por enquanto a edição é Fanuc." |

Regra: **a mais recente embaixo**, as anteriores sobem (até 3 visíveis) e desaparecem.

---

## 8. Estados que o mockup precisa mostrar (D8 — visão completa)
1. **Editor com programa aberto** (estado normal, Fanuc, highlight).
2. **Estado vazio** (nenhum programa aberto) — convite a abrir do Lote ou criar do zero.
3. **Editando, não salvo** (● editado, status, aviso refletido na lista direita).
4. **Cursor inteligente** — frame em modo *substituir* e frame em modo *inserir* (com barra-guia correspondente).
5. **Paleta — busca ativa** (resultados globais) e **família "Meus snippets" vazia**.
6. **CRUD de snippet** — criar/editar (modal ou painel) e confirmação de excluir.
7. **Dialeto** — seletor aberto mostrando Fanuc ativo e demais "em breve".
8. **Sincronização** — recorte do painel Lote mostrando o programa marcado **● editado**.
9. **(Prévia de fases futuras)** — hover-doc de um G-code; barra de busca/substituir no código; renumeração. Desenhar como *placeholders reconhecíveis*, sem detalhar.

---

## 9. Propostas de melhoria (além da pesquisa)
1. **Painel fixo > flyout** (já adotado em D1): elimina o atrito do balão que fecha sozinho — crítico porque o gesto principal é "clicar pra inserir".
2. **Barra-guia como professora silenciosa:** transforma um público não-técnico em usuário confiante sem manual. É barata de desenhar e alto impacto.
3. **Status unificado de 3 estados** (`◌ aberto / ● editado / ✓ salvo`) repetido idêntico no Editor e no Lote — uma só "linguagem visual" de estado em todo o app.
4. **"＋ a partir deste"** ao lado de "novo do zero": cobre o fluxo real de partir de um programa parecido (muito comum no chão de fábrica).
5. **Salvar explícito + desfazer sempre visível:** segurança real para "clicar, salvar e puxar na máquina" sem medo de estragar o original.
6. **Não duplicar busca:** uma só busca (no topo da paleta) é *global* de snippets; a busca *no código* é a `Ctrl+F` separada — papéis distintos, sem confusão.

---

## 10. Fora de escopo deste documento
- Implementação (PySide6, modelo de dados, sync real, parser/linter).
- Gramática técnica dos snippets (validar contra manual Fanuc antes de publicar — risco de alucinação).
- Backplot/simulação (Fase 4 da pesquisa) — não desenhar agora além de menção.

---

## 11. Próximo passo
Aprovar este descritivo → gerar o **mockup navegável** (estados do §8), fiel ao contrato visual + Design System.

*FlowNC · Editor 2D · Especificação de Design & Interação · v1 · 27/06/2026*
