# Editor 2D — LEIA PRIMEIRO (handoff para implementação)
### 28/06/2026 · entrada para a próxima sessão

> **Para o próximo agente.** O design e a interação do **Editor 2D** estão **desenhados e APROVADOS** pelo Mestre via mockups navegáveis (nesta pasta `docs/PLANEJAMENTO/`). A próxima fase é **IMPLEMENTAR**. Leia este doc primeiro; ele resume tudo e aponta os arquivos.

---

## 1. Estado atual
- ✅ Design + interação do Editor 2D 100% aprovados (mockups navegáveis).
- ✅ Conteúdo Fanuc real extraído (snippets da paleta).
- ⏳ Falta: (a) promover os componentes novos ao **Design System canônico**, (b) integrar a tela + a coreografia no **contrato `01`**, (c) implementar no **app Python**.

## 2. Arquivos desta pasta (o que abrir)
- ★ **`EDITOR-2D-LOTE-GAVETA.html`** — **MOCKUP FINAL APROVADO**. Mostra a interação completa **Lote ⇄ Editor 2D** (a coreografia da gaveta). É a referência viva de layout + comportamento.
- `EDITOR-2D-MOCKUP.html` — editor isolado (versão "clean"); referência anterior, **superada** pela integração acima, mas útil pro editor em si.
- `EDITOR-2D-BRIEF-MOCKUP.md` — brief autossuficiente: contexto do produto + **mapa de componentes do DS por nome de classe**.
- `EDITOR-2D-BIBLIOTECA-FANUC.md` — **conteúdo real dos snippets** (G/M/ciclos/cabeçalho/sub-rotinas), **fresamento** (sem torno), do manual Fanuc.
- `EDITOR-2D-ESPEC-DESIGN.md` — espec de design/interação original (decisões D1–D8).
- `EDITOR-2D-REFINO.md` — achados/decisões do refino.

## 3. Decisões travadas (NÃO reabrir)
- **Nome:** "Editor 2D" (editor de código CNC, não editor de texto comum).
- **Layout clean:** editor protagonista no **centro**; **programas à esquerda**; **paleta = tira de ícones à direita** que abre o painel ao clicar (fica **fixa até fechar** — resolve o "balão que some sozinho").
- **Edição:** padrões validados, **sempre dá pra digitar**; clicar num **token** = modo *substituir* (realce no próprio token); cursor inteligente é **apoio opcional**. Escolher um snippet **substitui o token selecionado** ou **insere na linha** (modo inserir).
- **Paleta:** famílias **G · M · Ciclos · Cabeçalho · Sub-rotinas · ★ Meus snippets** (esta nasce vazia, CRUD do usuário). Conteúdo = biblioteca Fanuc (fresamento). Busca **global**. **Família ativa = azul estrutural (nunca laranja).**
- **Dialeto:** Fanuc ativo; Haas/Siemens/Mazak **desabilitados "em breve"**.
- **Escopo:** **sem "enviar à máquina"**; só "abrir pasta".
- **★ Coreografia Lote ⇄ Editor 2D (aprovada):** a **caneta ✎** na linha do programa abre o Editor 2D como **gaveta dentro do Lote**:
  1. o **compositor** (Substituir/Inserir/Renomear/Remover) **sobe e some** (menos poluição);
  2. a **lista de programas sobe e estreita** pra coluna da esquerda;
  3. o **editor entra deslizando da direita**;
  4. o **indicador laranja do MENU desce** de "Edições em Lote" → **"Editor 2D"**.
  **Voltar** (mesma caneta = toggle / **← Voltar** / **✕** / clicar "Edições em Lote" no menu / **Esc**) **reverte tudo** na ordem inversa. Transição suave (~0,32s, `cubic-bezier(.4,0,.2,1)`).
- **Edições montadas:** viram **fichas coloridas** na linha do programa; quando a lista estreita (editando), **colapsam para letra + cor**: **S** substituir (laranja) · **I** inserir (verde) · **R** renomear (azul) · **X** remover (vermelho).
- **(Ideia futura, NÃO implementada):** busca/ação rápida **Ctrl+K**.

## 4. Componentes NOVOS a promover ao Design System (`03` HTML + `04` md, com changelog)
> O DS é a **fonte da verdade**. Antes de codar no app, oficializar estes no DS, seguindo as regras de marca: **laranja=ação, azul/slate=estrutura, só tokens existentes, estado por forma+texto, foco anel azul, acessibilidade (role/teclado/alvo)**. Autorizado pelo Mestre.
1. **Barra-guia** (rodapé instrutivo): 1 linha + histórico; estados dica / substituir / inserir / sucesso / bloqueado.
2. **Tira de ícones de ferramenta** (tool-rail / paleta colapsável): ativo = **azul estrutural**.
3. **Item de snippet** (título + preview mono 1 linha + menu ⋯ CRUD) + **painel de snippets** deslizante.
4. **Realce a nível de TOKEN** (`.tok.hit`, laranja translúcido) + **caret de inserção** (azul) — o cursor inteligente. (Hoje o DS só tem realce de **linha** `.eline.hit`.)
5. **Ficha-letra de edição** (chip de edição que colapsa para **letra+cor**) — reusa as cores `.chip.sub/.ins/.ren/.rem` do DS.
6. **Indicador de menu deslizante** (o laranja que desliza entre itens do rail).

> **Já existe no DS (reusar, não recriar):** `.sbnav` (rail), `.editor-shell/.gutter/.ecode/.eline` + sintaxe `.nc-*`, `.strip/.striprow/.sdot` (faixa de arquivos), botões, `.select`, `.findbar`, badge/pill, toast, modal, estado vazio, menu de contexto, `.chip.*`.

## 5. Próximos passos (ordem)
1. **DS canônico:** adicionar os 6 componentes ao `docs/_canonico/03-DESIGN-SYSTEM.html` (CSS + demo) e refletir em `04-DESIGN-SYSTEM.md`; **bump de versão + changelog**.
2. **Contrato `01-PAINEL-CONTRATO-VISUAL.html`:** integrar a tela Editor 2D + a coreografia da gaveta. **Âncoras já existentes no contrato:**
   - `goScreen()` + telas `.screen` (há um **`sc-editor` stub** pronto pra receber).
   - A **caneta por linha já existe**: `btn-edit` → hoje chama `openEditor(fi)` que abre o **"Editar rápido"**. **Trocar** para abrir o **Editor 2D (gaveta)** e **aposentar o "Editar rápido"**.
   - O rail já tem o item **"Editor 2D"**.
3. **App Python (QWebEngine):** o contrato HTML **é a UI real** (`flownc/ui/web_shell.py` + `web_bridge.py`). Ligar: lista de programas **compartilhada com o Lote**, **salvar/desfazer reais** (`flownc/core/inplace_save.py`), **realce de sintaxe** por famílias, **paleta lendo a biblioteca Fanuc** (semear as **bases Operacionais**: Substituir + Inserir bloco), **vigia de alteração externa**.

## 6. Regras inegociáveis
- Fidelidade total ao contrato `01` + DS `03`/`04`; nada "no olho" — **só tokens**.
- **Laranja = só ação** (exceções que já são contrato: sintaxe `.nc-m`, estados `.striprow.active`/`.eline.current`).
- Estado por **forma + texto**, não só cor; foco = anel azul.
- **Conteúdo Fanuc só da biblioteca** (`EDITOR-2D-BIBLIOTECA-FANUC.md`) — **não inventar** códigos.

## 7. Como ver / testar
- **Mockup:** abrir `EDITOR-2D-LOTE-GAVETA.html` no navegador (fontes e logo carregam pelos caminhos relativos do projeto).
- **App:** comandos de teste em `CONTRIBUTING.md` (venv `flownc/.venv`, PySide6 6.11.1).

*FlowNC · Editor 2D · Handoff de implementação · 28/06/2026*
