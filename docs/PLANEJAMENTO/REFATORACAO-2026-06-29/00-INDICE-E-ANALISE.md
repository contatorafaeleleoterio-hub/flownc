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

## B. Mapa dos itens — **ORDEM DE EXECUÇÃO** (por dependência/risco)

> O número do arquivo (`ITEM-0N`) é o **ID estável** — não muda. A coluna **Ordem** abaixo é a **sequência de execução**. Execute de cima para baixo.

| Ordem | ID (arquivo) | Item | Tipo | Fase | Status |
|---|---|------|------|------|--------|
| **1** | `ITEM-07` | **Config inicial** — 5 máquinas MAQ-01..05 + campo `command` + biblioteca semeada | Dados/Backend | A — Fundação | pendente (plano revisado) |
| **2** | `ITEM-08` | **Seletor de comando** real (Fase 1: persistir `command` no perfil; Fanuc ligado) | Backend+UI | A — Fundação | pendente (plano revisado) |
| **3** | `ITEM-02` | **Bug de seleção** (desmarcar continua "editando") + auditoria de estado | Bugfix | B — Estado | pendente (plano revisado) |
| **4** | `ITEM-03` | **Reset automático após executar** — cria `_reset_edits()` | Comportamento | B — Estado | pendente (plano revisado) |
| **5** | `ITEM-04` | **Botão "Limpar edições"** — reusa `_reset_edits()` | UI+Comportamento | B — Estado | pendente (plano revisado) |
| **6** | `ITEM-05` | **Marca "Editado"** (✓ discreto, derivado de chips) | UI | C — UI/UX | pendente (plano revisado) |
| **7** | `ITEM-06` | **Modelos salvos** (popover + salvar acende) + persistência por máquina | UI/UX | C — UI/UX | pendente (plano revisado) |
| **8** | `ITEM-09` | **Menu do usuário** — estado neutro (pré-login) | UI | C — UI/UX | pendente (plano revisado) |
| **9** | `ITEM-01` | **Performance** (baseline → correções baratas → pesado condicional) | Técnico/UI | D — Perf | pendente (plano revisado) |

**Por que esta ordem:**
- **Fase A (fundação de dados, sem UI): 07 → 08.** O ITEM-07 cria as 5 máquinas e o campo `command`; o ITEM-08 (Fase 1) **depende** desse campo. Backend primeiro reduz retrabalho.
- **Fase B (estado/comportamento): 02 → 03 → 04.** O ITEM-02 corrige o estado base; o ITEM-03 cria `_reset_edits()`; o ITEM-04 **reusa** essa função. Ordem dura.
- **Fase C (UI/UX): 05 → 06 → 09.** O ITEM-05 deriva da noção "editado" (chips) já estável após B; o ITEM-06 usa o store de máquina da Fase A para persistir modelos; o ITEM-09 é UI rápida e independente (pode ir a qualquer momento da Fase C).
- **Fase D (performance): 01 por último.** Medir baseline e otimizar **depois** que o HTML/bridge pararam de mudar — senão a medição vira alvo móvel. A parte pesada (CodeMirror/virtualização) é condicional ao gate de medição.

**Dependências duras:** `ITEM-08` ⟵ `ITEM-07` (campo `command`); `ITEM-04` ⟵ `ITEM-03` (`_reset_edits()`); `ITEM-06` (persistência) ⟵ `ITEM-07` (store por máquina); `ITEM-05` ⟵ `ITEM-03/04` (noção "editado" estável).

---

## C. Decisões já fechadas (não rediscutir)
- **Item 6 (UX):** ícone de **salvar** = salvar (acende em laranja quando há texto digitado); **abrir modelos salvos** = botão separado com ícone de **marcador/estrela** → popover. Botões de salvar atuais permanecem.
- **Item 8 (comando):** "comando" = controle/linguagem da máquina (Fanuc, Siemens, Haas, Mazak). Define quais códigos existem, regras de inserção e o **significado** de cada código (mesmo código pode mudar de função entre comandos). Amarrar ao **perfil de máquina** já existente (cada máquina guarda seu comando + sua biblioteca). Hoje existe só um menu visual ("Fanuc" ativo, demais "Em breve", contrato ~linha 2994) — tornar real.
- **Performance:** manter QWebEngine. CodeMirror 6 deixou de ser premissa → vira **condicional** (só se as correções baratas + medição não baterem a meta). Decisão final da troca depende do gate de re-medição (ver `ITEM-01`).

---

## D. Orientações para o próximo agente
1. **Leia primeiro:** `CLAUDE.md` + `docs/_canonico/02-CONTEXTO-FLOWNC.md` + `HANDOFF.md` + **este índice**.
2. **Siga a ORDEM DE EXECUÇÃO da seção B (1→9).** Comece pela **Ordem 1 = `ITEM-07`**. Não pule fases: a Fase A (07, 08) é fundação de dados e desbloqueia as demais. Abra só o `ITEM` da vez; o plano já está revisado e completo (não é mais stub).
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
