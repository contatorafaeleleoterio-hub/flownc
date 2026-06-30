# ITEM 01 — Performance (lentidão geral)

**Status:** pendente (plano revisado e completo) · **Tipo:** técnico/UI · **Prioridade:** 1 (base) · **Depende de:** —
**Revisado em 30/06/2026** após auditoria de código (leitura de `web_bridge.py`, contrato `01`, `web_shell.py`, `FlowNC.spec`, `core/file_handler.py`).

---

## Objetivo
Eliminar a lentidão na abertura do editor, os travamentos de tela e a demora ao listar pastas com muitos programas — **sem trocar a tecnologia base** (QWebEngine permanece).

## Meta (critério de conclusão)
Editor abre arquivo grande sem travar (alvo: **< ~300 ms**); marcar/criar edição instantâneo com centenas de arquivos; listar pasta grande sem engasgo. **Testes verdes, sem regressão.**

---

## Causa raiz (validada no código)

1. **Listeners por nó no editor.** `renderEditor2D` (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`:2489) reconstrói o arquivo inteiro e prega **um `addEventListener` por `.tok` e por `.eline`** (linhas 2505–2515). Arquivo grande ⇒ dezenas de milhares de nós + ouvintes de uma vez, síncrono → abertura lenta e trava.
2. **Releitura de disco nas EDIÇÕES (não na seleção).** `_rebuild_derived`→`_scan_lote` (`flownc/ui/web_bridge.py`:634-649) lê **todos** os programas a cada `createEdit`/`removeEdit`/`importPrograms`/`removeProgramEdit`. **Correção da auditoria:** marcar checkbox (`selectProgram`, `web_bridge.py`:217) **não** lê disco — só `_recompute_summary`. O custo de marcar está no round-trip de estado inteiro + `renderFiles` total, não em I/O.
3. **I/O na thread da GUI.** Os `@Slot` da bridge rodam na thread principal (`web_shell.py`:46-49); `openEditor`/`_scan_lote`/`publish` leem arquivos **bloqueando a UI** — é a provável "trava na tela" em pastas grandes.
4. **`renderFiles` redesenha a lista inteira** a cada interação (`01`:2075, `container.innerHTML=''`) e a cada `render` de estado (`01`:1713).

**Veredito:** manter QWebEngine. A lentidão vem dos pontos acima, todos corrigíveis.

---

## Plano de execução (ordem revisada — baratas primeiro, CodeMirror condicional)

### Passo 1 — Medir baseline com fixtures reais (pré-requisito)
Gerar 1 G-code grande (~2.000+ linhas) e 1 pasta de ~500 programas (no scratchpad). Instrumentar `performance.now()` (abrir editor, `renderFiles`) e `time.perf_counter()` (`openEditor`, `_scan_lote`, `publish`). Registrar os números num baseline. *Sem baseline não se mede ganho.*

### Passo 2 — Correções baratas PRIMEIRO + re-medir (gate de decisão)
- (a) trocar os listeners por-nó de `renderEditor2D` (2505-2515) por **um listener delegado** no container (`closest('.tok')`/`.eline`);
- (b) **cache de leitura no Python** guardando o par `(texto, EncodingInfo)`, com invalidação explícita em `saveEditor`/`publish`/rename e por `mtime`;
- (c) **leitura preguiçosa** — `_scan_lote`/edições lendo só os programas **no escopo** (`no_escopo`/`lote_scan`), não todos.
- **Gate:** re-medir. **Se atingir a meta (<300 ms), CodeMirror vira opcional** — decidir com o Mestre se ainda compensa.

### Passo 3 — (Condicional) Adotar CodeMirror 6
Só se o passo 2 não bastar. Bundle único offline **IIFE** (compatível com `file://`) em `flownc/assets/vendor/` + adicionar ao `FlowNC.spec`. **Reimplementar a UX guiada** (clicar token→substituir `selectToken`; clicar linha→inserir `selectLine2D`; cursor; `undoStack2D`; ir-para-linha) e o realce por famílias mapeado aos tokens do DS, mantendo `GC[id]` em `\n` sincronizado para `saveEditor`. Conferir fidelidade item a item contra o contrato `01` + DS.

### Passo 4 — Otimizar lista e round-trip de estado
Renderização incremental/virtualizada de `renderFiles`/`renderImporter` (não reconstruir tudo a cada clique); avaliar devolver **deltas** em vez de `getState()` inteiro (`web_bridge.py`:139).

### Passo 5 — Medir depois + validar + documentar
Comparar com o baseline; pytest no venv `flownc/.venv` + smoke `qa_agent_test.py`; QA manual do Editor 2D (token/linha/desfazer/salvar/encoding). Documentar o ganho e o que ficou para itens futuros.

---

## Auditoria — lacunas, suposições, riscos e pontos cegos

### 1. LACUNAS (o que faltava no plano original)
1. **Como medir não estava definido** — sem fixture nem instrumentação; resolvido no Passo 1.
2. **O editor manual também é a superfície de interação** — trocar por CodeMirror exige reimplementar a UX guiada (token/linha/cursor/`undoStack2D`), não é "trocar o desenho".
3. **Sincronização do cache JS `GC` ↔ disco** — `GC[f.id]` (`01`:1587/2493) alimenta a detecção de conflito do compositor (2202, 2214); após `publish()` (`web_bridge.py`:527) fica velho. Cache precisa invalidar `GC` e o cache Python.
4. **Sem cobertura de teste do editor JS** — só pytest Python + smoke. Definir QA manual + asserts no smoke.
5. **Invalidação do cache de leitura** — regra: chave=path; invalidar em `saveEditor`, `publish`, rename (`web_bridge.py`:615) e por divergência de `mtime`.
6. **Empacotamento do CodeMirror sem build** — `.spec` (7-17) não tem vendor JS; CM6 é ES modules → precisa bundle único e toolchain Node (não previsto).

### 2. SUPOSIÇÕES (precisavam validação)
1. **"Cada clique relê tudo" é parcial** — marcar não lê disco (ver Causa #2).
2. **CodeMirror não resolve sozinho a trava** — I/O segue na thread da GUI (`web_shell.py`:46-49).
3. **O gargalo do editor pode ser os listeners, não a virtualização** — listener delegado talvez já bata a meta (por isso é o Passo 2a).
4. **CM6 sob `file://`** (`web_shell.py`:51) — módulos ES costumam esbarrar em CORS no QWebEngine; pode forçar IIFE ou `qrc:`.
5. **Coloração por famílias em CM não é trivial** — `hl2D`/`hlGC` (2287-2298) é realce regex próprio; vira highlighter custom no CM.

### 3. RISCOS (prob. × impacto)
1. **Regressão da UX guiada do Editor 2D** — alta × alto (maior fatia de esforço/risco do Passo 3).
2. **Quebra de `openEditor`/`saveEditor`** — média × alto: `saveEditor` (`web_bridge.py`:474) depende de `GC[id]` em `\n` e reconverte para `info.eol`; o cache **tem** de guardar `(texto, EncodingInfo)`.
3. **Bundle CM offline no EXE** — média × médio: erro só aparece no EXE (não em dev).
4. **Infidelidade visual ao contrato/DS** — média × médio: gutter/tema/IBM Plex Mono/linha atual precisam bater pixel-a-pixel.
5. **Cache servindo conteúdo velho** após publish/rename — média × alto: erro silencioso de dados (pior que lentidão).
6. **Cobertura de teste fina** — média × médio: regressão só no QA manual.

### 4. PONTOS CEGOS (não considerados antes)
1. **Threading do QWebEngine** — toda regra Python roda na thread da GUI; ganho real em pastas grandes pode exigir `QThreadPool`/worker ou leitura preguiçosa (Passo 2c).
2. **Leitura preguiçosa vs. eager** — `_scan_lote` lê todos mesmo que a edição mire poucos; ler só o escopo é ganho maior que cachear tudo.
3. **`renderFiles` redesenha a lista inteira** a cada seleção (`01`:2075/2146) — engasga independente do editor (Passo 4).
4. **Round-trip de estado inteiro a cada clique** — cada `@Slot` devolve `getState()` completo (`web_bridge.py`:139); JSON gigante serializado/parseado a cada clique → considerar deltas.
5. **Encoding de G-code** — `read_file` cobre utf-8/16/cp1252/latin-1+BOM+EOL; cache e save têm de preservar o `EncodingInfo`.
6. **`undoStack2D` cresce sem teto** (`01`:2658) — avaliar poda/limite.
7. **Mudança externa do arquivo** (outro app) — `GC` e cache ficam velhos sem checagem de `mtime`.

---

## Mudança central desta revisão
Inverter a ordem: **provar as correções baratas e medir antes** de assumir a troca por CodeMirror — que carrega a maior parte do risco/esforço por ser também a superfície de interação do Editor 2D. **CodeMirror passa a ser passo condicional, não premissa** (decisão final no gate do Passo 2).

## Processo
DS (tokens de cores do editor) → contrato `01` (área do editor) → app/empacotamento. Conferir fidelidade item a item.

## Arquivos-chave
- Editor/UI: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (`renderEditor2D` 2489, `renderFiles` 2075, `toggleEditor2D` 2749, `GC` 1587)
- Ponte: `flownc/ui/web_bridge.py` (`_scan_lote` 634, `openEditor` 461, `saveEditor` 474, `publish` 527) · shell: `flownc/ui/web_shell.py`
- Núcleo: `flownc/core/file_handler.py` (`read_file` → `(texto, EncodingInfo)`)
- Build: `flownc/FlowNC.spec` · Testes: `flownc/tests/` (`test_web_bridge.py`, `qa_agent_test.py`)
