# Refatoração do Painel — Índice e Análise (2026-06-29)

> **Status desta sessão:** apenas **mapeamento e clareza**. Nada foi alterado no código.
> Cada item abaixo tem um **plano isolado** próprio (arquivos `ITEM-0X-*.md` nesta pasta),
> a ser detalhado e executado **um por vez**, com aprovação do Mestre a cada etapa.

## Como este conjunto está organizado (decisão de processo)
Modelo **híbrido** (boa prática p/ este projeto, que usa OpenSpec uma-mudança-por-vez):
- **Este índice** = mapa geral, análise, ordem/prioridade, dependências e status.
- **Um arquivo por item** = plano isolado; o agente abre só o do item que vai atacar.
- Processo de cada item visual: **DS (`03`/`04`) → contrato (`01-PAINEL-CONTRATO-VISUAL.html`) → app (`flownc/`)**, conferindo fidelidade item a item, com pausa para aprovação.

---

## A. Análise de performance (a "lentidão geral")

Sintomas relatados pelo Mestre: editor demora a abrir; às vezes **trava numa tela** sem responder; abrir pasta com **muitos programas** demora a listar. O Mestre pediu diagnóstico e, se fosse limitação de tecnologia, decidir a troca.

**Causa raiz (validada no código — auditoria 30/06/2026):**

1. **Listeners por nó no editor.** `renderEditor2D` (contrato `01`, ~linha 2489) reconstrói o arquivo inteiro e **prega um `addEventListener` em cada `.tok` e cada `.eline`** (~2505–2515). Programa de 2.000 linhas ⇒ dezenas de milhares de nós + ouvintes de uma vez, **síncrono** → editor lento e travamento.
2. **Releitura de disco nas EDIÇÕES — não na seleção.** `_rebuild_derived` → `_scan_lote` (`web_bridge.py`:634-649) relê **todos** os programas a cada `createEdit`/`removeEdit`/`importPrograms`/`removeProgramEdit`, sem cache. **Correção:** marcar checkbox (`selectProgram`, `web_bridge.py`:217) **não** lê disco — só `_recompute_summary`. O custo de marcar está no round-trip de estado inteiro + `renderFiles` total, não em I/O.
3. **I/O na thread da GUI.** Os `@Slot` da bridge rodam na thread principal (`web_shell.py`:46-49); ler arquivos em `openEditor`/`_scan_lote`/`publish` **bloqueia a UI** — provável "trava na tela" em pastas grandes.
4. **Lista redesenhada inteira** (`renderFiles`/`renderImporter`, `01`:2075) a cada interação e a cada `render` de estado.

**Veredito:** **NÃO trocar a tecnologia (QWebEngine).** O motor é pesado só pra iniciar/empacotar (~559 MB), mas a lentidão **durante o uso** vem dos pontos acima, todos corrigíveis.

**Solução recomendada (ordem revisada — baratas primeiro, CodeMirror condicional):**
- **Medir baseline** com fixtures reais (G-code grande + pasta ~500) antes de tudo.
- **Correções baratas primeiro + re-medir:** (a) **listener delegado** único no editor (mata o gargalo dos ouvintes por nó); (b) **cache de leitura** no Python guardando `(texto, EncodingInfo)`, com invalidação em save/publish/rename e por `mtime`; (c) **leitura preguiçosa** — ler só os programas no escopo da edição, não todos.
- **CodeMirror 6 = passo condicional**, só se as correções baratas não baterem a meta. (Gratuito, MIT, offline; bundle **IIFE** por causa do `file://`.) Atenção: o Editor 2D atual é também a **superfície de interação** (clicar token→substituir, clicar linha→inserir, `undoStack2D`) — trocar exige reimplementar essa UX, é a maior fatia de risco.
- **Lista de programas:** renderização incremental/virtualizada; avaliar deltas em vez de `getState()` inteiro.
- **Medir depois** p/ provar o ganho.

> Detalhe completo da auditoria em `C:\Users\USUARIO\.claude\plans\auditoria-e-refinamento-wise-rocket.md`.

---

## B. Mapa dos itens (ordem sugerida + dependências)

| # | Item | Tipo | Plano | Status |
|---|------|------|-------|--------|
| 1 | **Performance** (baseline → correções baratas: listener delegado + cache Python + leitura preguiçosa → CodeMirror 6 condicional → lista virtualizada → medir) | Técnico/UI | `ITEM-01-performance.md` | pendente (plano revisado) |
| 2 | **Bug de seleção** (desmarcar continua "editando") + auditoria de estado | Bugfix | `ITEM-02-bug-selecao.md` | pendente (plano revisado) |
| 3 | **Reset automático após executar** (zera edições + indicadores) | Comportamento | `ITEM-03-reset-pos-execucao.md` | pendente (plano revisado) |
| 4 | **Botão "Limpar edições"** (reset manual completo) | UI+Comportamento | `ITEM-04-limpar-edicoes.md` | pendente (plano revisado) |
| 5 | **Coluna "Editado"** (indicador ✓ discreto por programa) | UI | `ITEM-05-coluna-editado.md` | pendente (plano revisado) |
| 6 | **Acesso rápido a modelos salvos** (popover) + botão salvar acende | UI/UX | `ITEM-06-modelos-salvos.md` | pendente (plano revisado) |
| 7 | **Config inicial** — 5 máquinas MAQ-01..05 + semear biblioteca de snippets | Dados/Backend | `ITEM-07-config-inicial.md` | pendente (plano revisado) |
| 8 | **Seletor de comando** (Fanuc/Siemens/...) real, ligado à biblioteca/regras por máquina | Backend+UI | `ITEM-08-seletor-comando.md` | pendente (plano revisado) |
| 9 | **Menu do usuário** — remover "Rafael", estado neutro (pré-login) | UI | `ITEM-09-menu-usuario.md` | pendente (plano revisado) |

**Ordem recomendada:** começar pelo **1 (performance)** e **2 (bug de seleção)** — são a base e o conserto que melhora todo o resto. Depois 3→4→5 (estado/indicadores andam juntos), 6 (UX modelos), 7→8 (dados e comando, 8 depende de 7), 9 (rápido, independente).

**Dependências:** 4 reaproveita o reset do 3. 8 depende de 7 (biblioteca por máquina semeada). 5 e 3/4 compartilham a noção de "programa editado".

---

## C. Decisões já fechadas (não rediscutir)
- **Item 6 (UX):** ícone de **salvar** = salvar (acende em laranja quando há texto digitado); **abrir modelos salvos** = botão separado com ícone de **marcador/estrela** → popover. Botões de salvar atuais permanecem.
- **Item 8 (comando):** "comando" = controle/linguagem da máquina (Fanuc, Siemens, Haas, Mazak). Define quais códigos existem, regras de inserção e o **significado** de cada código (mesmo código pode mudar de função entre comandos). Amarrar ao **perfil de máquina** já existente (cada máquina guarda seu comando + sua biblioteca). Hoje existe só um menu visual ("Fanuc" ativo, demais "Em breve", contrato ~linha 2994) — tornar real.
- **Performance:** manter QWebEngine. CodeMirror 6 deixou de ser premissa → vira **condicional** (só se as correções baratas + medição não baterem a meta). Decisão final da troca depende do gate de re-medição (ver `ITEM-01`).

---

## D. Orientações para o próximo agente
1. **Leia primeiro:** `CLAUDE.md` + `docs/_canonico/02-CONTEXTO-FLOWNC.md` + `HANDOFF.md` + **este índice**.
2. **Trabalhe um item por vez.** Abra só o `ITEM-0X-*.md` do item escolhido; detalhe o plano dele (se ainda for stub) antes de codar.
3. **Regra de ouro visual:** toda mudança de UI nasce no **DS** → depois **contrato `01`** → depois **app**. Nada de "port aproximado". Conferir fidelidade item a item.
4. **Pausar a cada etapa** e esperar "pode seguir" do Mestre (override do Mestre).
5. **UI real = HTML no QWebEngine.** Corrigir UI = editar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`; lógica de backend em `flownc/ui/web_bridge.py`.
6. **Verificar sem regressão:** rodar os testes pelo venv `flownc/.venv` (PySide6 6.11.1); QA real via `flownc/tests/qa_agent_test.py`.
7. **Atualize o status** na tabela B e o `HANDOFF.md` ao fim de cada item.

## E. Arquivos-chave (referência rápida)
- UI/contrato: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- Ponte Python: `flownc/ui/web_bridge.py` · shell: `flownc/ui/web_shell.py`
- Núcleo: `flownc/core/` (`inplace_save.py`, `matcher.py`, `library_store.py`, `machine_store.py`)
- DS: `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04-DESIGN-SYSTEM.md`, `05-MAPA-ELEMENTOS.md`)
- Caminhos/perfil de máquina: `flownc/app_paths.py`, `flownc/core/machine_store.py`
