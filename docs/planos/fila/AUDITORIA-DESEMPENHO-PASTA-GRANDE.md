# Auditoria de desempenho — PLANO-DESEMPENHO-PASTA-GRANDE.md

> **Origem:** pedido do Mestre (31/07/2026) para auditoria cética do plano de desempenho "pasta
> grande" (`docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md`, item 4 da `FILA.md`), escrito por
> outro agente e aprovado rápido. Duas missões: (1) rasgar o diagnóstico do plano onde a evidência
> não sustenta, (2) medir territórios que o plano nunca tocou (partida do app, publish/conferir,
> memória, rede, QWebChannel).
> **Protocolo seguido:** `docs/operacional/PROTOCOLO-DE-DESEMPENHO.md` — medir, não achar: toda
> causa sai CONFIRMADA (com número/código) ou HIPÓTESE.
> **Status:** Missão 1 e Missão 2 **concluídas por leitura** (achados abaixo, com `arquivo:linha`,
> vários já contam com Explore agents em paralelo + greps próprios). Fase 2 — rodar a bancada
> estendida e fechar os números que ainda são HIPÓTESE/`[medir]` — **não executada ainda**. Este
> documento é o plano de execução para a próxima sessão continuar; a saída final continua sendo
> `_sessao/AUDITORIA-DESEMPENHO.md` (pedida no escopo original), a escrever na Etapa 10 abaixo.
> **Regra que não muda:** nenhuma mudança em código de produção, nem agora nem na Fase 2 — só
> `tools/bench_pasta_grande.py` (estender) e arquivos dentro de `_sessao/`.

---

## MISSÃO 1 — Erros do plano (achados já confirmados por leitura)

### 1. Etapa 6b (paralelizar `_scan_lote`) — diagnóstico majoritariamente CONFIRMADO, mas incompleto

O plano atribui os 37,48s parede / 2,36s CPU de "criar edição em 2000" 100% a "espera de disco
serial". Verificado linha a linha (`web_bridge.py` `createEdit:692`→`_rebuild_derived:1274`→
`_scan_lote:1248`→`_texto_cacheado:1226`→`file_handler.read_file:47`):

- **CONFIRMADO**: cada um dos 2.000 arquivos tem o **conteúdo** lido do disco exatamente 1 vez
  por chamada (não há releitura redundante do mesmo arquivo). `stat()` = 2 por arquivo
  (`_texto_cacheado:1233` + `read_file:51`, independentes) → bate com os 4.000 do plano.
- **CONFIRMADO**: nenhum lock/mutex, nenhum `.emit()` de sinal Qt dentro do loop por-arquivo (os
  9 `.emit(` do arquivo inteiro — L239,259,275,278,296,618,858,1156,1157 — nenhum dentro de
  `_scan_lote`/`_rebuild_derived`/`createEdit`). **Refuta explicitamente a hipótese de sinal Qt**
  cogitada no pedido original.
- **CONFIRMADO, mas não é o gargalo medido**: `_aplicar_swap` (`ui/lote_scan.py:108-116`) É
  realmente O(k×n) — fatiamento+concatenação por ocorrência, não `str.replace`. Mas é 100% CPU
  (soma no orçamento de 2,36s, não no gap de 35s) — **não explica** a lentidão medida, porque o
  corpus de teste tem poucas ocorrências por arquivo (CPU baixo o confirma). É um bug real e
  **independente**, que o `ThreadPoolExecutor` da etapa 6b **não ataca** (I/O paralelo não acelera
  CPU sob GIL) — risco real em arquivo CAM de produção com muitas ocorrências do código trocado,
  que a bancada atual não estressa (ver Missão 2 #4).
- **NÃO CONFIRMADO / faltando no plano**: `_rebuild_derived` reprocessa **todas** as edições
  acumuladas contra **todos** os programas a cada chamada (sem estado incremental) →
  O(N×E) por chamada de `createEdit`, O(N×E²) cumulativo numa sessão de E edições. O benchmark
  atual só testa E=1. Editar em lote é o produto — sessões reais empilham várias edições. A meta
  "≤5s / <500ms aquecido" da etapa 6b pode não se sustentar em E=5 ou E=10.
- **Achado de enquadramento**: os 37,48s muito provavelmente são o custo de **cache frio** (1ª
  chamada após importar). Com o mesmo mtime, uma 2ª chamada é quase grátis em I/O (só stat, cache
  bate por `_text_cache`). O plano não declara essa distinção — importa porque muda a leitura de
  "cada createEdit custa 37s" para "só o primeiro, os seguintes são baratos".
- **HIPÓTESE (não decidível só por código)**: overhead de sistema por `open()` (NTFS/antivírus)
  em vez de throughput puro de bytes — ~17,5ms de "não-CPU" por arquivo é compatível com hook de
  AV por leitura. Não muda a solução recomendada (paralelizar ainda ajuda, pois cada
  `read_bytes()`/`stat()` solta o GIL), mas muda a magnitude esperada do ganho.

**Veredito:** manter a paralelização como correção nº1 da etapa 6b. Adicionar ao escopo: (a)
corrigir `_aplicar_swap` para O(n) (join de partes, não fatiamento+concat) — é barato e
independente; (b) testar E=1,2,5,10 antes de fechar a etapa; (c) registrar no plano que o número
é de cache frio, não de regime permanente.

### 2. Etapa 5 (watcher em vez de poll total) — a alegação de rede é HIPÓTESE herdada, e a etapa tem inconsistência interna

- **HIPÓTESE, não CONFIRMADA** (e o pedido pedia para provar): "SMB não notifica" não é invenção
  deste plano — é crença herdada, repetida em 3 documentos de planejamento
  (`docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md:57`,
  `docs/PLANEJAMENTO/PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md:121,203`) — inclusive fundou o
  desenho híbrido atual do `folder_monitor.py`. **Nunca vi teste, log ou ticket citado** em
  nenhum dos três. Rotular como HIPÓTESE HERDADA no relatório final, não CONFIRMADA.
- **Achado mais importante que a alegação de rede**: `folder_monitor.py:142-157` já vigia **só o
  diretório** (nunca por-arquivo) — mudança de **conteúdo** de arquivo já depende 100% do
  polling hoje, local ou rede. A etapa 5 não elimina polling, só reduz o escopo dele (pasta
  inteira → arquivos da área). O texto do plano deveria dizer isso explicitamente, não deixar
  implícito.
- **Erro concreto**: a etapa 5 (linha 121) diz `QTimer` de **5s**; a seção de Riscos (linha 209)
  fala em manter um poll de segurança de **30s**. **Os dois números nunca são reconciliados** — é
  inconsistência dentro do mesmo documento, não nuance.
- **Gap de verificação**: a seção "Verificação" do plano (linhas 200-203) só prevê testar edição
  externa **local**; nenhum teste — nem manual, nem simulado — contra pasta de rede, apesar de a
  seção de Riscos nomear isso como o único risco de regressão da etapa.

**Veredito:** manter a etapa 5, mas (a) reescrever o texto para não prometer "acaba o polling",
(b) resolver 5s vs 30s antes de implementar, (c) acrescentar um teste — mesmo que só um monkeypatch
de latência artificial em `stat`/`iterdir` na bancada — porque simular SMB de verdade é caro, mas
simular latência não é (ver Fase 2, Etapa 1).

### 3. Etapa 3 (remover a gaveta do contrato visual) — lista de remoção incompleta, risco de `ReferenceError`

Grep dedicado em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e em
`flownc/tests/test_web_bridge.py`:

- O plano lista para remoção: `renderImporter`, `_impFiltered`, `toggleImport`,
  `selectVisibleImports`, `addImportedToWorkspace`, `_openImportDrawer` + CSS/markup. **Faltam
  na lista**: `openImporter()` (`:2595`), `pickFolderIntoDrawer()` (`:2613`), `repickFolder()`
  (`:2626`), a variável `rememberedFolder` (`:2022`, populada em **todo** `render()` via
  `:2109-2110`, não só dentro da gaveta), e o branch de auto-abrir a gaveta dentro do próprio
  `render()` (`:2096-2104`, dispara quando `loadingFolder` termina). Todas essas peças **chamam
  função que a etapa 3 apaga** — se a remoção for só a lista literal do plano, sobra
  `ReferenceError` em runtime.
- `openImporter()` tem **3 pontos de entrada na UI**, não "o botão" (singular, como o plano
  escreve): `:1555` (CTA), `:1568` (botão fantasma "Abrir os programas da pasta lembrada" — uma
  affordance própria, distinta do "Acesso rápido" que o plano já lista para sair), `:1737` (aba
  da gaveta na rail).
- **Regressão real não nomeada pelo plano**: hoje, se o usuário já importou uma pasta antes,
  reabrir a gaveta mostra os arquivos na hora, **sem reabrir o diálogo do Windows**
  (`openImporter():2596-2601`, via `rememberedFolder`). Depois da etapa 3, **todo** clique em
  "adicionar" reabre o seletor nativo do zero — mais cliques, troca de janela. O plano só nomeia
  a perda do selo "Na área" como custo; esta perda de atalho é maior e não está no texto.
- Testes: o plano cita "**pelo menos** `test_pick_folder_popula_gaveta_nao_area`" (já hedgeando
  incompleteza). Contagem real: **5 testes** tocam superfície só-gaveta em
  `test_web_bridge.py` — `test_pick_folder_popula_gaveta_nao_area:33`,
  `test_pick_folder_cancelado_nao_altera_estado:65`, `test_import_programs_move_so_os_marcados:78`,
  `test_quick_access_folders_global_temporario:575`,
  `test_folder_changed_merges_import_folder_sem_limpar_area:599`.

**Veredito:** a decisão de tirar a gaveta continua certa (validada por número desde a etapa 1).
Mas a etapa 3 precisa de uma lista de remoção completa (as 4 funções + variável + branch de
`render()` acima) e uma decisão explícita do Mestre sobre o atalho "pasta lembrada sem diálogo"
— perder, ou recriar via `addPrograms` lembrando o último diretório (a etapa 4 já abre o diálogo
"na última pasta usada", o que é parecido mas não idêntico a pular o diálogo).

### 4. Ordem — falta baseline das novas frentes ANTES da etapa 2 começar

O plano só tem baseline (`_sessao/bench/antes.json`) para o caminho gaveta/importar/criar-edição.
Nenhuma das frentes da Missão 2 abaixo (partida, publish, memória) tem número "antes". Se a etapa
11 (medição final) só comparar com `antes.json` como está hoje, qualquer regressão ou ganho nessas
frentes fica invisível — o plano não vai saber se piorou ou melhorou algo que nunca mediu. Isso não
é reordenar as etapas 2-11 entre si (essa ordem está certa: matar o travamento da listagem antes
do resto), é inserir "estender a bancada + rodar baseline das frentes novas" **antes** da etapa 2,
não depois da etapa 11.

---

## MISSÃO 2 — Oportunidades novas (ranking preliminar; números finais vêm da Fase 2)

Ranqueado por impacto suspeito × facilidade de confirmar/corrigir. Onde já dá para confirmar só
por código, está confirmado; onde depende de medir, está marcado **[medir]** (ver Fase 2).

| # | Achado | Evidência | Status |
|---|---|---|---|
| 1 | `codemirror.bundle.js` (384K) carregado **eager e bloqueante** — `document.write` dentro do `<head>` do contrato, incondicional, mesmo que o usuário nunca abra o Editor 2D | `01-PAINEL-CONTRATO-VISUAL.html:1197-1205`; bundle real em `flownc/assets/js/codemirror.bundle.js` | CONFIRMADO por código; custo em ms **[medir — Etapa 6]** |
| 2 | `beta_guard` faz `fsync` + reescreve `flownc_meta.json` **toda vez que o app abre**, mesmo sem mudança | `beta_guard.py:86-89` chamado por `record_run:157` a cada boot (`main.py:173`) | CONFIRMADO; custo **[medir — Etapa 6]** |
| 3 | `ensure_machine_store_initialized()` chamado **2x** no boot — leitura+parse completo de `index.json` em dobro | `ui/web_bridge.py:171` e `:77`→`:172` (`state=None` no boot real) | CONFIRMADO; custo **[medir — Etapa 6]** |
| 4 | `_aplicar_swap` O(k×n) — quadrático em nº de ocorrências, não pego pelo benchmark atual (arquivos sintéticos pequenos, poucas ocorrências) | `ui/lote_scan.py:108-116` | CONFIRMADO o algoritmo; magnitude real **[medir — Etapa 5]** |
| 5 | `publish()`/`salvar_no_lugar` — território **inteiramente não medido**: por arquivo alterado = read + encode + write temp + `flush`+`fsync` + reread completo + 2× SHA-256 | `ui/web_bridge.py:889-935` (loop), `core/inplace_save.py:44-97`, `_write_bytes_atomic` (`file_handler.py:114-127`) | CONFIRMADO o caminho; custo com N alto **[medir — Etapa 3, prioridade alta: é o botão "Publicar"]** |
| 6 | Duas caches sobrepostas sem teto guardando basicamente o mesmo conteúdo 2x (bruto vs. normalizado) | `_text_cache` (`web_bridge.py:186`, por instância) + `_read_cache` (`file_handler.py:38`, global de processo) | CONFIRMADO; refina a etapa 8 do plano — cortar redundância, não só limitar cada um |
| 7 | Fila de bug-report sem teto, retry a cada 10min pela vida do processo — risco de disco em máquina de chão de fábrica sem internet (já houve bloqueio 403 real, `02-CONTEXTO-FLOWNC.md:365`) | `core/bug_report.py` (add/flush), timer em `web_bridge.py:197` | CONFIRMADO; fora do radar do plano |
| 8 | 27 de 38 `@Slot` (71%) despejam o `_state` inteiro no mínimo 1x — mais amplo que os exemplos da causa 3 do plano | grep completo em `web_bridge.py` | CONFIRMADO |
| 9 | Bug de "render duplo" **já existe hoje** — `setMachineCommand` emite `stateChanged` **e** retorna `getState()` — exatamente o antipadrão #4 do próprio protocolo | `web_bridge.py:618-619` | CONFIRMADO; fix trivial, não está em nenhuma etapa do plano |
| 10 | Bancada mede só o custo Python de `json.dumps`; o marshaling real do QWebChannel (QVariant do Qt + `JSON.parse` do lado JS) nunca é exercitado | `tools/bench_pasta_grande.py` — zero `QWebEngineView`/`loadFinished`/`runJavaScript` no arquivo | CONFIRMADO gap de método; **[medir — Etapa 8, Node disponível]** |
| 11 | Arquivos `.nc` reais no repo (4-167 bytes) são **menores** que o arquivo sintético da bancada (1270 bytes) — nenhum dos dois se aproxima de um programa CAM real (centenas de KB) | Glob + leitura de `_descarte/exemplo_lote/PECA01.nc` | CONFIRMADO — a bancada inteira roda com arquivo pouco realista, subestima #4 e #5 |
| 12 | `createEdit` faz `getState()`→`json.loads`→seta 1 chave→`json.dumps` de novo — 3 passadas em vez de 1 | `web_bridge.py:716-718` | CONFIRMADO; CPU pequeno, fix trivial |
| 13 | `folder_monitor.iterdir()` (poll) sem try/except — se a rede cair no meio do poll, `OSError` sobe sem tratamento (diferente da alegação "watcher não avisa": aqui é o **poll** que pode explodir) | `folder_monitor.py:100-121` (só o `stat()` por arquivo em `_build_snapshot:159-165` está protegido) | CONFIRMADO |
| 14 | Sessão de E edições acumuladas: O(N×E) por `createEdit`, O(N×E²) cumulativo | `_rebuild_derived:1274` reprocessa tudo a cada chamada | CONFIRMADO o algoritmo; magnitude **[medir — Etapa 4]** |

### HIPÓTESE sem evidência de código (declarar como tal, não descartar)
- "SMB não notifica" (item da etapa 5) — sem teste no repo, só citação repetida entre docs de plano.
- Overhead de `open()` por antivírus/NTFS explicando os ~17,5ms/arquivo não-CPU da etapa 6b.

### D) Medido e está OK — não mexer
- UI Qt legada (`main_window.py`+`screens/`+`editor_panel.py`+`components/`+`modals/`, 5.893
  linhas/254K) **embarca no .exe** (confirmado via `build/FlowNC/PYZ-00.toc`) só porque
  `main.py:194` importa dentro do branch `FLOWNC_WEB_UI=="0"` (PyInstaller inclui os dois lados
  estaticamente) — **mas não é importado em runtime no caminho real** (`FLOWNC_WEB_UI` padrão).
  254K em 572M de exe (dominado 94% por PySide6/Chromium) é irrelevante pra performance; importa
  só pra higiene de manutenção, não entra numa auditoria de desempenho como prioridade.
- `core.verifier`/`replacer`/`replacement_plan`/`preset_store`/`batch` — confirmado **ausentes**
  do `.exe` (não aparecem no `PYZ-00.toc`; só `cli.py`/testes os importam). Zero custo, zero ação.
- `ui.components.compositor_v4` (+ `rail`/`top_bar`/`action_button`/`file_row` via
  `__init__.py:8-11`) **não é código morto** — é usado no caminho real
  (`web_bridge.py:26`, `lote_scan.py:19`). Não confundir com a UI legada acima.
- `_escopos_das_edicoes` (`web_bridge.py:1214-1224`) — já O(E), já otimizado (docstring registra
  que substituiu versão O(N×E)). Não mexer.
- Nenhum lock/mutex/sinal-Qt-por-arquivo no caminho `createEdit`/`publish` — a hipótese de
  contenção de thread está descartada por leitura direta.
- Zero uso de `@lru_cache`/`functools.cache` em código da aplicação (só em dependências de
  terceiros) — nada surpreendente escondido aí.
- `_quick_access_folders` já tem teto explícito (5 itens, `web_bridge.py:1196`) — não é leak.
- Setup do `QWebEngineView`/`QWebChannel` em si (`web_shell.py`) é simples e padrão — sem
  `QWebEngineProfile` custom, sem flag de GPU — nada de errado na fiação, só no tamanho do payload
  que ela carrega (item 8 acima).
- `history_store`/crescimento sem teto do histórico — real, mas só existe na **UI Qt legada**
  (`main_window.py`); a bridge web (caminho que o plano mexe) hoje não persiste histórico nenhum
  — fora do escopo de uma auditoria de desempenho do caminho novo.

---

## Fase 2 — Etapas de execução (para a próxima sessão)

Checagens de ambiente já feitas (só leitura, 31/07/2026): **`psutil` não está instalado** (não
está em requirements/pyproject, não está em `flownc/.venv/Lib/site-packages`) — medir memória via
`ctypes`, não pedir dependência nova. **Node 24.18.0 disponível** nesta máquina — dá pra medir
`JSON.parse` de verdade, não precisa virar gap documentado.

Tudo dentro de `tools/bench_pasta_grande.py` (estender, não criar script novo — regra do
protocolo) + o relatório final em `_sessao/`. Ordem obrigatória 1→10 (cada etapa reusa a anterior).

1. **Latência de rede simulada + protótipo de leitura paralela** — novo bloco no bench, contexto
   manager `latencia_artificial(min_s=0.005, max_s=0.015)` que troca `os.stat`/`Path.stat`/
   `Path.read_bytes` por versões com `time.sleep` aleatório antes de delegar ao original (mesmo
   padrão liga/desliga de `ContadorDeDisco`, linha 57-109 do arquivo atual). Mais
   `_ler_textos_paralelo(paths, workers=8)` — **protótipo só de medição**, comentário explícito
   "não é a implementação final, só mede o teto de ganho do ThreadPoolExecutor da etapa 6b do
   plano", reimplementando o miolo de `_scan_lote` (`web_bridge.py:1256-1271`) com
   `concurrent.futures.ThreadPoolExecutor`. Não toca `web_bridge.py`. — *intermediário*

2. **`gerar_pasta` com tamanho configurável** — novos parâmetros `linhas_corpo: int = 60` (hoje
   fixo em 60, `bench_pasta_grande.py:140`) e `ocorrencias_extra: int = 0` (insere o token
   trocável — ex. `G54` — a cada K linhas do corpo, pra estressar `_aplicar_swap` de propósito).
   Novo argumento CLI `--linhas-corpo`. Default preserva 100% o comportamento atual (60 linhas,
   ~1270 bytes) — os cenários já existentes não mudam de número. — *pequeno*

3. **Cenários publish/runCheck** — em `rodar()`, dentro do loop `for quantos in (200,
   len(caminhos))` (linha 204), logo após medir `"criar edicao em {quantos}"` (linha 227-229):
   medir `bridge.runCheck` **primeiro** (não consome os edits) e só depois `bridge.publish`
   (consome/reseta os edits — `publish()` limpa `self._edits` em sucesso, confirmado nos testes
   `test_publish_resets_edits_on_success`) — ordem importa, comentar o porquê no código. Cobre o
   território #5 da Missão 2 (maior prioridade: é o botão real de gravar, nunca medido). — *pequeno*

4. **Multi-edição acumulada** — nova função `cenarios_multi_edicao(bridge, caminhos)`: lista fixa
   de pares find/destino que existem no `_MODELO` (`G54`/`G55`, `S1200`/`S1305`, `F300`/`F305`,
   `M8`/`M08`, `M5`/`M05` — cuidado para não colidir entre si), cria E=1,2,5,10 edições em
   sequência sobre o mesmo N=2000, uma linha `"criar edicao #E (acumulada, 2000)"` por chamada de
   `createEdit`. Confirma ou refuta o O(N×E) por chamada achado na Missão 1 (item 14) — se o tempo
   por chamada crescer com E, está confirmado. — *intermediário*

5. **Arquivo grande** — reroda as etapas 3 e 4 (publish/runCheck/swap/multi-edição) usando
   `gerar_pasta(..., linhas_corpo=4000, ocorrencias_extra=50)` (≈200-300KB por arquivo, dezenas de
   ocorrências do token trocado) — mede o impacto real de `_aplicar_swap` (Missão 2 #4) fora do
   regime "poucas ocorrências" que hoje mascara o bug, e o custo real de `salvar_no_lugar` com
   arquivo maior (fsync + reread + SHA-256 escalam com bytes). — *pequeno, reusa 1-4*

6. **Partida do app** — nova função `medir_partida()`, atrás de `--startup`: cronometra
   `ensure_seed()` (`core/seed.py:44`), `beta_guard.check()` + `beta_guard.record_run()`
   (`core/beta_guard.py:98,157`), `ensure_machine_store_initialized()` chamada 1x isolada e depois
   2x em sequência (isola o custo exato da chamada duplicada achada em `web_bridge.py:77,171`),
   construção de `FlowNCBridge()`. Reporta também, sem cronometrar (só `Path.stat().st_size`), o
   tamanho de `flownc/assets/js/codemirror.bundle.js`. Independente de N — roda mesmo com
   `--n 1`. — *intermediário*

7. **Memória** — função `rss_mb()` via `ctypes.windll.psapi.GetProcessMemoryInfo` lendo
   `WorkingSetSize` (Windows, stdlib puro, sem dependência nova). Amostra em 4 pontos: antes de
   qualquer cenário, depois de importar 2000, depois das 10 edições acumuladas (etapa 4), depois
   de publicar (etapa 3) — suficiente pra ver a curva sem precisar simular 1h de uso real. — *pequeno*

8. **`JSON.parse` real via Node** — Node confirmado disponível. Função `medir_json_parse(payload:
   str)`: escreve o payload num arquivo temp, roda via `subprocess.run` um one-liner Node que
   cronometra `JSON.parse` do conteúdo, captura o ms pela saída. Aplicar no maior payload gerado
   (criar edição em 2000 ≈ 653KB). Se `shutil.which("node")` não achar nada (outra máquina),
   pular com aviso no relatório — não é obrigatório pro resto da bancada rodar. — *pequeno*

9. **Rodar tudo, salvar baseline** — `flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py
   --n 2000 --startup --json _sessao/bench/antes-completo.json` (as flags novas do passo 1-8
   ligadas por padrão dentro de `rodar()`, sem precisar decorar 6 argumentos separados). Isto vira
   o baseline das frentes que a Missão 2 abriu — falta hoje mesmo pra comparação futura (Missão 1,
   item 4). — *pequeno*

10. **Escrever `_sessao/AUDITORIA-DESEMPENHO.md`** — 4 seções pedidas pelo Mestre:
    - **A) Veredito em 5 linhas** — escrito por último, depois de tudo consolidado.
    - **B) Erros do plano** — conteúdo já pronto na Missão 1 acima (4 itens com evidência +
      "o que fazer em vez disso"); só copiar e formatar.
    - **C) Oportunidades novas ranqueadas por ganho medido ÷ esforço** — a tabela da Missão 2
      acima, com os `[medir]` substituídos pelos números reais das etapas 1-9.
    - **D) O que foi medido e está OK** — conteúdo já pronto acima; só copiar.
    — *pequeno*

## Verificação

- Cada cenário novo produz `ms`/`cpu_ms`/`stat`/`json_kb` (ou equivalente) no mesmo formato dos
  cenários existentes — `imprimir()`/`--comparar` (`bench_pasta_grande.py:239-261`) continuam
  funcionando sem mudar.
- Defaults de `gerar_pasta`/`--n` preservados — rodar sem flags novas reproduz exatamente os
  números de `_sessao/bench/antes.json` (regressão zero na bancada existente).
- Nenhum arquivo de produção tocado — só `tools/bench_pasta_grande.py` e `_sessao/*`. `publish()`
  grava nos arquivos `.nc` sintéticos dentro do `tempfile.mkdtemp()` da própria bancada (limpo por
  `shutil.rmtree` no fim), nunca em dado real.
- `ruff check tools/bench_pasta_grande.py` verde ao final (só este arquivo muda, não precisa rodar
  a suíte inteira do projeto).
- Etapa 8 (Node) degrada com aviso, não quebra o resto, se rodar numa máquina sem Node.
