# FlowNC — Editor 2D · BRIEF DE CONSTRUÇÃO DO MOCKUP
### Handoff para agente sem acesso ao sistema · v1 · 27/06/2026

> **Para quem vai construir:** você recebeu **4 coisas** e só precisa delas:
> 1. **Este brief** (o que construir + como mapear no Design System);
> 2. **`01-PAINEL-CONTRATO-VISUAL.html`** — o **contrato visual** do app (layout, rail, tokens em uso, componentes do Lote já prontos);
> 3. **`03-DESIGN-SYSTEM.html`** — o **Design System** (tokens, componentes-base, e os componentes de editor já existentes);
> 4. **`EDITOR-2D-BIBLIOTECA-FANUC.md`** — o **conteúdo real dos snippets** da paleta (códigos G/M, ciclos, cabeçalhos), já validado do manual Fanuc. Use estes textos nos itens da paleta.
>
> **Entregável:** um **mockup navegável** (HTML) da nova tela **Editor 2D**, **fiel** ao contrato + DS. Não há acesso ao código nem a outros docs — tudo que você precisa está aqui dentro e nesses 2 HTMLs. Reaproveite ao máximo o que já existe nos HTMLs; **não reinvente** componentes nem inventos novos números.

---

## 0. Resumo em uma frase
Uma tela de **edição de programas G-code** (estilo IDE leve, foco indústria CNC): **paleta de snippets** à esquerda, **editor** no centro, **faixa de programas** à direita e uma **barra-guia** no rodapé que narra cada ação — para o operador **abrir → corrigir/criar → salvar → abrir a pasta**, rápido e sem erro.

---

## 1. Contexto do produto (o mínimo que você precisa saber)
- **FlowNC** é um app **desktop Windows, offline**, para **preparar e verificar programas CNC** (arquivos de texto G-code, ex.: `O1000.NC`). Hoje ele já tem a tela **Lote** (edição em massa de vários programas) e o **Verificador**.
- **Usuário:** operador/preparador/programador de CNC de chão de fábrica, em **português do Brasil**, **geralmente não-técnico em informática**. A interface tem que ser **óbvia, calma e à prova de erro**.
- **O Editor 2D é uma tela nova.** Nome é **"Editor 2D"** (decisão do dono): é um **editor de código para a indústria CNC**, não um "bloco de notas". Ele convive com o editor individual que já existe ao lado do Lote (aquele é p/ conferência rápida); **o Editor 2D é para edição robusta, criar do zero ou partir de um programa existente.**
- **Fonte de verdade dos arquivos = o PC do programador.** O app **não envia nada para a máquina** e **não faz backup**. Gravar é **explícito** (botão Salvar) e reversível (Desfazer).

---

## 2. Regras inegociáveis de design (valem para tudo)
1. **Fidelidade total** ao contrato (`01`) + Design System (`03`). Nada "no olho": **toda medida/cor/raio sai de token** do DS. Se algo já existe nos HTMLs, **reuse 1:1** (mesmas classes), não recrie.
2. **Laranja = só AÇÃO** (`--accent #E85D04`). Estrutura, seleção, foco e apoio = **azul/slate**. Foco de teclado = **anel azul `--ring`**.
   - **Exceções que já são contrato (não mexer):** a sintaxe usa laranja em **códigos M** (`.nc-m`); a faixa de arquivos usa laranja em `.striprow.active`/`.dirty`; a linha atual `.eline.current` tem uma barra laranja inset. Isso **é contrato** — **não recriar nem "corrigir"**. A regra "laranja só ação" vale para **elementos NOVOS** que você criar (seleção de família na paleta, caret de inserção, barra-guia): esses são **azul/slate, nunca laranja novo**.
3. **Estado lido por forma + texto/ícone, não só cor** (acessibilidade).
4. **Tela de trabalho = largura cheia.** O Editor 2D **NÃO** respeita o `--maxw 1240` (igual à área de trabalho do Lote). Ocupa a largura toda.
5. **Tema claro = o tema do contrato.** Tema escuro, se fizer, é **camada aditiva** (não obrigatório no mockup).

---

## 3. Decisões travadas (gate aprovado pelo dono — 27/06/2026)
- **Nome:** **"Editor 2D"** (mantido).
- **Edição:** seguir **padrões já validados** de editores; **sempre é possível digitar** (clicar e digitar em qualquer ponto = inserir; selecionar e digitar/colar = substituir). Por cima disso, um **apoio opcional** ("cursor inteligente") realça o trecho sob o cursor e a barra-guia narra — **sem nunca bloquear a digitação normal**.
- **Paleta (conteúdo):** já extraído e validado do manual Fanuc em **`EDITOR-2D-BIBLIOTECA-FANUC.md`** (entregue junto). **Use os textos de lá** nos itens da paleta (famílias: Código G · Código M · Ciclos fixos · Cabeçalho · Sub-rotinas). **Não acrescente códigos fora dessa biblioteca** (risco de erro técnico). A família **★ Meus snippets** nasce vazia (CRUD do usuário).
- **Escopo:** **sem "enviar à máquina"**; o atalho final é só **"abrir pasta"**.

---

## 4. Anatomia da tela (4 zonas + rodapé) e larguras
```
┌──────┬───────────────┬────────────────────────────┬──────────────────┐
│  ①   │  ② PALETA      │   ③ EDITOR (centro)         │ ④ PROGRAMAS      │
│ RAIL │  [busca......] │ [Fanuc▾] O1000.NC  ● editado│ (faixa reduzida) │
│ Flow │  famílias|lista│ gutter + código + realce    │ .strip/.striprow │
│  NC  │  + Meus snip.  │                             │ + novo / + deste │
├──────┴───────────────┴────────────────────────────┴──────────────────┤
│ ⑤ BARRA-GUIA  ⌨ "Substituir G80 → ? · Enter aplica · Esc cancela"      │
└───────────────────────────────────────────────────────────────────────┘
```
**Larguras (por token / fixas):**
- **① Rail:** `--sidebar-w 232px` (expandido) / `60px` (colapsado). **Reaproveite o rail do contrato `01` como está** (já traz a logo oficial — **não recrie a logo**). Realce o item **"Editor"** como ativo.
- **② Paleta:** **~280px** fixos.
- **③ Editor:** **resto do espaço** (flex, cresce).
- **④ Faixa de programas:** **~240px** (largura de *faixa de arquivos* — **não** a `--sidepanel-w` grande do Lote, que é do editor individual).
- **Topo:** `--h-top 54px`. **Rodapé/barra-guia:** referência `--h-bottom 72px`.

**Responsivo (breakpoints do contrato 1500 / 1280 / 1080):**
- **≤1280px:** a **Faixa ④** vira **escondível** (botão/toggle "Programas").
- **≤1080px:** a **Paleta ②** **colapsa em um ícone de busca** (expande sob demanda).

---

## 5. Mapa de componentes do Design System (o coração — onde achar cada peça nos HTMLs)

| Zona / elemento | Use ISTO (classe · arquivo) | Observação |
|---|---|---|
| **① Rail** | rail do contrato · `01` | item **"Editor"** ativo; logo oficial já vem no `01` |
| **② Busca da paleta** | campo de **busca** do DS · `03` (campo 40px) | foco = `--ring` |
| **② Tira de famílias** | ícones nomeados / sigla mono + **menu de contexto** (⋯) · `03` | **família selecionada = azul/slate**, nunca laranja |
| **② Lista de snippets** | linhas de lista (hover/sel/foco) **ou** cartão genérico · `03` · ação inserir = **botão fantasma 34px** | preview de 1 linha em **`--mono`** |
| **② Vazio "Meus snippets"** | **Estado vazio** do DS (ícone+título+apoio+CTA) · `03` | o CTA é o único laranja local |
| **③ Editor (corpo)** | **`.editor-shell` + `.gutter` + `.ecode` + `.eline`** · `03` (linhas ~672–693) | numeração no gutter; mono |
| **③ Sintaxe Fanuc** | **`.nc-g`** (G=azul) · **`.nc-m`** (M=laranja) · **`.nc-coord`** (X/Y/Z=verde) · **`.nc-param`** (F/S/T/H=dourado) · **`.nc-comment`** (cinza itálico) · `03` | cores semânticas já definidas |
| **③ Realce "substituir"** | **`.eline.hit`** (laranja translúcido) · `03` | **já É** o realce do trecho a trocar → resolve o "a validar" da espec |
| **③ Linha atual** | **`.eline.current`** (azul + barra inset) · `03` | contrato (tem laranja inset — manter) |
| **③ Topo do editor** | **dialeto** = select + opções **desabilitadas "em breve"** · nome do arquivo em `--mono` · status = badge/pill · `03` | *dirty* espelha o `.sdot` |
| **③ Ações** | **Salvar** = CTA/secundário · **Desfazer/Refazer** = botão-ícone 34px · **"Substituir seleção"** = secundário (só aparece com texto selecionado) · `03` | alturas e foco do DS |
| **④ Faixa de programas** | **`.strip` + `.striprow` + `.sdot`** · `03` (linhas ~688–694) | **match exato** da zona ④ |
| **④ Status do programa** | **`.striprow.active`** = aberto/atual · **`.striprow.dirty`** (ponto `.sdot` laranja) = editado/precisa salvar · `.striprow` normal = salvo · `03` | **sem glifos ◌/●/✓ novos** — usar essas classes |
| **④ + novo / + a partir deste** | **botões fantasma** · `03` (FAB foi descontinuado) | — |
| **Busca/Substituir no código** | **`.findbar`** já existente · `01`/`03` | reservar o lugar (Ctrl+F/H), Fase 2 |
| **Aviso (arquivo mudou fora)** | padrão de **banner inline** do DS · `03` | ver §6 |
| **Confirmar salvo** | **toast** (variante sucesso) + ação **Desfazer** · `03` | — |
| **CRUD de snippet** | **modal/dialog shell** (com `--scrim`) · `03` | confirmação só ao excluir |
| **⑤ Barra-guia** | **NÃO existe no DS — construir** (ver §7) | componente novo; tokens do DS |

> **Dica:** abra o `03` e procure as âncoras de demo: a **"Faixa lateral de arquivos"** (`.strip`/`.striprow`) e o **"Editor monoespaçado"** (`.editor-shell`) já estão montados lado a lado lá — copie a estrutura.

---

## 6. Interações (comportamento de cada parte)
- **Editar (padrão validado):** o editor é um editor de texto real — clicar posiciona o cursor e **digitar insere**; **selecionar + digitar/colar substitui**; aparece o botão **"Substituir seleção"** quando há seleção. Isso funciona sem o usuário entender nada de "modos".
- **Apoio opcional ("cursor inteligente"):** quando o cursor está **sobre um código** (ex.: `G80`), realça o trecho (`.eline.hit`) e a barra-guia diz *"Substituir G80…"*; quando está em **espaço vazio**, mostra um **caret de inserção (azul/slate)** e diz *"Inserir aqui…"*. **Enter** aplica, **Esc** cancela. **Nunca bloqueia** a digitação normal. (No mockup, mostre 1 frame de cada.)
- **Paleta:** famílias (Código G · Código M · Ciclos fixos · Cabeçalho · Sub-rotinas · ★ Meus snippets). **Busca no topo = global** (varre todas as famílias). Clicar num item **insere no cursor**; com seleção, **substitui**. Cada item = título curto + preview de 1 linha; menu **"⋯"** com editar/duplicar/excluir (só "Meus snippets"). **Conteúdo = biblioteca Fanuc real** (`EDITOR-2D-BIBLIOTECA-FANUC.md`).
- **Salvar / Desfazer:** **Salvar (Ctrl+S)** grava em disco → status vira **salvo** + **toast sucesso com Desfazer**. **Desfazer/Refazer (Ctrl+Z/Y)** sempre à mão. Ao editar e não salvar, o programa fica **`.dirty`** na faixa — e esse mesmo estado **aparece no Lote em tempo real** (mostre um recorte).
- **Dialeto:** `[Fanuc ▾]` ativo; **Haas/Siemens/Mazak visíveis porém desabilitados** com "em breve" (padrão do produto p/ funções futuras).
- **Abrir pasta:** atalho final do fluxo (substitui "enviar à máquina", que foi removido).
- **Vigia externa:** se o arquivo mudar fora do app, mostrar **banner** avisando + opção recarregar.

---

## 7. Barra-guia ⑤ — especificação do componente novo (construir do zero, com tokens do DS)
> **Não existe no DS ainda.** Construa a partir dos tokens. **Marcada como dependência a oficializar no DS** (sob autorização do dono) antes de ir ao app — no mockup, já desenhe.

- **Posição/forma:** faixa no **rodapé do editor (zona ③)**, largura do editor, **discreta e sempre visível**. Referência de altura = `--h-bottom 72px`.
- **Repouso = 1 linha** ativa proeminente (ícone à esquerda + mensagem). O **histórico** das últimas ~2–3 mensagens fica **expansível** (hover/clique) ou desbotado acima — **o padrão em repouso é 1 linha** (economiza espaço). *(Mais leve que "3 linhas fixas" — segue boas práticas de status bar de IDE.)*
- **Estilo:** fundo `--surface-2`/`--zone`; texto `--tx-2` (ativa `--tx-1`); fonte `--sans` (instrução), código inline em `--mono`; **sem laranja** (estrutural); transições `--t`. **Forma+texto**, não só cor.
- **Tom:** instrução curta, **verbo no início, atalho no fim**, sem jargão.

**Biblioteca de mensagens (use estas):**
| Situação | Mensagem |
|---|---|
| Clicou um snippet na paleta | "`G81` selecionado — clique onde inserir, ou Enter para colar no cursor." |
| Cursor sobre um código | "Substituir `G80` — digite o novo ou escolha um snippet · Enter aplica · Esc cancela." |
| Cursor em espaço vazio | "Inserir aqui — Enter aplica · ← → move o ponto." |
| Aplicou alteração | "✓ `G80` substituído por `G81`. Ctrl+Z desfaz." |
| Tem mudança não salva | "Programa editado — Ctrl+S para salvar e atualizar o Lote." |
| Salvou | "✓ Salvo. O Lote já reflete a versão nova." |
| Dialeto bloqueado | "Haas chega em breve — por enquanto a edição é Fanuc." |

---

## 8. Estados que o mockup precisa mostrar
1. **Editor com programa aberto** (normal: Fanuc, sintaxe, linha atual).
2. **Estado vazio** (nenhum programa) — "Estado vazio" do DS, CTA "abrir do Lote" / "novo do zero" (pode espelhar o `await-import` do Lote, que está no `01`/`03`).
3. **Editando, não salvo** (`.dirty` na faixa ④ + status no topo ③ + barra-guia "editado").
4. **Apoio de edição** — frame com **token realçado** (`.eline.hit`) + barra-guia "substituir"; frame com **caret de inserção (azul)** + barra-guia "inserir".
5. **Paleta** — **busca ativa** (resultados globais) e família **"Meus snippets" vazia** (Estado vazio).
6. **CRUD de snippet** — criar/editar (modal shell) + confirmação de excluir.
7. **Dialeto** — select aberto (Fanuc ativo, demais "em breve").
8. **Sincronização** — recorte do **Lote** com o programa marcado `.dirty`.
9. **Prévia de fases futuras (placeholders reconhecíveis):** `.findbar` (busca/substituir no código), hover-doc de um G-code, renumeração — só esboço, sem detalhar.

---

## 9. O que NÃO fazer
- **Não inventar códigos Fanuc** — usar só os textos de `EDITOR-2D-BIBLIOTECA-FANUC.md` (já validados do manual); não acrescentar nada fora dela.
- **Não criar laranja novo** para seleção/estado (laranja só ação; exceções de sintaxe/contrato listadas no §2).
- **Não recriar nem alterar a aparência** dos componentes do contrato (faixa, editor, findbar, rail, logo) — **reusar 1:1**.
- **Não desenhar backplot/simulação** (é fase futura).
- **Não incluir "enviar à máquina"**.
- **Não usar medidas "no olho"** — só tokens do DS.

---

## 10. Checklist de aceite do mockup
- [ ] Tela em **largura cheia** (não capou em `--maxw`); 4 zonas + barra-guia presentes.
- [ ] **Faixa ④** = `.strip`/`.striprow`/`.sdot`; status por `.active`/`.dirty` (**sem** glifos novos).
- [ ] **Editor ③** = `.editor-shell`/`.gutter`/`.ecode`/`.eline` + sintaxe `.nc-*`; "substituir" = `.eline.hit`; linha atual = `.eline.current`.
- [ ] **Nenhum laranja novo** para seleção/estado; **foco `--ring`** em tudo navegável.
- [ ] Larguras por token; **colapso 1280 (faixa) / 1080 (paleta)** funcionando.
- [ ] **Barra-guia**: 1 linha + histórico expansível, estrutural, com as mensagens do §7.
- [ ] **Todos os estados do §8** renderizados.
- [ ] Placeholders Fanuc **rotulados**; sem "enviar à máquina"; sem backplot.
- [ ] Tema claro = contrato (escuro, se houver, = camada aditiva).

---

## Apêndice A — Achados que originaram este brief (rationale, não obrigatório ler)
Refino sobre a espec original `EDITOR-2D-ESPEC-DESIGN.md` (que **não** precisa ser entregue ao builder):
- **E1** Estados inventados `◌/●/✓` → usar `.striprow.active/.dirty/.sdot` (já no DS).
- **E2** Origem da paleta → **manual Fanuc**, já extraído para `EDITOR-2D-BIBLIOTECA-FANUC.md` + "Meus snippets" (vazia).
- **E3** Editor/faixa/realce **já existem** no DS → reusar; `.eline.hit` resolve o realce de "substituir".
- **E4** 4 colunas não cabem em `--maxw` → tela full-width; Paleta 280 / Faixa 240 / colapsos 1280·1080.
- **E5** Barra-guia não está no DS → construir (§7) e marcar como dependência a oficializar.
- **E6** (mais perigoso) contrato mistura laranja em `.active`/`.current` → manter (é contrato); **nada novo em laranja**.
- **E7** "Enviar à máquina" contraria o produto → **removido**; só "abrir pasta".
- **E8** "Cursor inteligente" era um *modo* (contra "lugares, não modos") → vira **apoio opcional**; digitar sempre funciona.
- **E9** Nome → **mantido "Editor 2D"** (decisão do dono).
- **Lacunas** preenchidas: medidas por token; foco/teclado; vigia externa; tema escuro; lista com muitos programas (rolagem/busca).
- **Melhorias** (CIMCO Edit, Predator NC Editor, VS Code/JetBrains): barra de status enxuta; inserção em camadas; paleta busca+categorias+preview; find/replace reservado; desfazer pós-save.

*FlowNC · Editor 2D · Brief de Construção do Mockup · v1 · 27/06/2026*
