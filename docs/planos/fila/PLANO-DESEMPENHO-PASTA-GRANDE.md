status: pronto

# Plano — Desempenho do FlowNC com pastas grandes (2.000+ programas)

> **Origem:** sessão de 31/07/2026, aberta pelo Mestre com o sintoma "o sistema disponível para download está
> lento ao ler uma pasta com mais de 2.000 arquivos, totalmente inviável de operar".
> **Protocolo seguido:** `docs/operacional/PROTOCOLO-DE-DESEMPENHO.md`.
> **Status:** refinamento (disambiguate → atomize → resilience → validate) concluído em 01/08/2026 — plano
> pronto para execução por qualquer agente, a partir da etapa 1.1. Etapa 1 (baseline) já concluída em
> 31/07/2026; etapas 1.1 em diante aguardam "pode seguir" do Mestre para começar a execução real.
> **Decisões do Mestre já tomadas:** (a) remover a gaveta de importação e usar o seletor nativo do Windows;
> (b) cortar `runVerify`, `undoLastSave` e `ping`; (c) acrescentar a etapa 6b.
> **01/08/2026 — desambiguado com achados de `AUDITORIA-DESEMPENHO-PASTA-GRANDE.md` (Missões 1 e 2), seguindo
> `PLANO-REVISAO-DESEMPENHO-PASTA-GRANDE.md`:** etapa 3 ganhou lista de remoção completa + decisão pendente
> sobre o atalho "pasta lembrada"; etapa 5 reconciliou 5s(foco)/30s(sem foco) e rebaixou "SMB não notifica" a
> hipótese herdada; etapa 6b ganhou o fix de `_aplicar_swap` e o critério de teste E=1,2,5,10; entrou a etapa
> 1.1 (bancada estendida, antes da etapa 2); etapas 8-9 refinadas com achados da Missão 2; entraram as etapas
> 12 (partida enxuta) e **13 (decisão nova do Mestre: manter só "substituir", remover as ações
> remover/renomear/inserir)**. Decisão sobre o atalho da gaveta (etapa 3): **recriar** via `reimportLastFolder()`
> — escopo mínimo, sem reabrir a listagem da gaveta (ver etapa 3). Sem pendências abertas.
> **01/08/2026 — atomizado (`/plan-atomize`):** cada etapa quebrada em sub-passos numerados (N.M) com 1 verbo +
> 1 critério de conclusão mensurável cada. Numeração das etapas-mãe (1 a 13) preservada.
> **01/08/2026 — resiliência (`/plan-resilience`):** cada etapa ganhou "Se falhar" (fallback ou parada segura)
> e "Verificar antes de avançar". Marcadas `[CRÍTICO]`: **2 e 3** (par indivisível — app quebrado entre elas),
> **5** (regressão silenciosa de detecção), **6b** (mexe no conteúdo que vai para o arquivo do cliente) e
> **13** (remove funcionalidade do produto, difícil de reverter).

## Contexto

O FlowNC publicado fica inviável ao abrir uma pasta com 2.000+ programas. O diagnóstico (só leitura) confirmou
4 causas — e **as 3 maiores estão todas na gaveta de importação**, a tela que lista os programas da pasta para
o usuário escolher:

| # | Causa | Evidência | Custo com 2.000 arquivos |
|---|---|---|---|
| 1 | Polling varre a pasta inteira a cada 2 s **na thread da interface** | `core/folder_monitor.py:44` + `:110` + `:163` | ~4.000 syscalls a cada 2 s, para sempre, mesmo parado |
| 2 | Abrir a pasta varre **3 vezes**, ~5 `stat()` por arquivo | `web_bridge.py:272` → `:293` → `folder_monitor.py:92` → `web_bridge.py:1145` | ~10.000 syscalls, ~6.000 travando a UI, + 2 renders |
| 3 | A listagem da pasta mora no estado global e é reserializada em **todo** clique | `web_bridge.py:201` `getState()`; todo `@Slot` faz `return self.getState()` | ~400 KB de JSON por clique de caixinha |
| 4 | Listas sem virtualização: `innerHTML` de N linhas por interação | `01-...html:2640` `renderImporter`, `:2764` `renderFiles` | 2.000 nós DOM reconstruídos a cada clique na gaveta |

**Decisão do Mestre (31/07/2026): tirar a gaveta.** O usuário escolhe os programas no seletor nativo do Windows
e eles caem direto na área de trabalho. Isso não é contorno — é a correção certa: mata as causas 1, 2, 3 e
metade da 4 pela raiz, em vez de otimizar uma tela que duplica o Explorer.

**Achado que muda o custo do trabalho:** esse caminho **já existe e já está testado** —
`addPrograms()` (`flownc/ui/web_bridge.py:298-322`) abre `QFileDialog.getOpenFileNames` com filtro de extensões
CNC, multi-seleção, e joga os arquivos direto em `state["programs"]`. A gaveta é código paralelo redundante.
O trabalho é majoritariamente **remoção**, não construção.

**Meta medida:** abrir/importar 200 programas ≤ 300 ms · CPU em repouso ~0% · clique de caixinha < 16 ms ·
JSON por clique de ~400 KB → < 20 KB.

---

## Baseline medido (etapa 1 — CONCLUÍDA, 31/07/2026)

`tools/bench_pasta_grande.py --n 2000` · resultado bruto em `_sessao/bench/antes.json`:

| Cenário | ms | CPU ms | `stat()` | JSON |
|---|---:|---:|---:|---:|
| Abrir a pasta (2.000) | 710 | 641 | **10.003** (= 5 por arquivo) | 392 KB |
| Importar 200 pela gaveta | 86 | 94 | 200 | 430 KB |
| Marcar caixinha **com a gaveta aberta** | 5,2 | 0 | 0 | **430 KB** |
| App **parado** por 10 s | 10.005 | **797** | **20.015** | — |
| Importar 200 pelo seletor nativo | 18,5 | 16 | 200 | 47 KB |
| Marcar caixinha (área com 200, sem gaveta) | 0,6 | 0 | 0 | **47 KB** |
| Criar edição com 200 na área | 1.141 | 328 | 400 | 73 KB |
| Importar 2.000 pelo seletor nativo | 424 | 250 | 2.000 | 391 KB |
| Criar edição com 2.000 na área | **37.482** | 2.359 | 4.000 | 653 KB |

As causas 1, 2 e 3 saíram confirmadas com número exato. O seletor nativo já é **4,6× mais leve** que a gaveta
para o mesmo trabalho (18,5 ms × 86 ms) e corta o payload do clique de 430 KB para 47 KB — a decisão do Mestre
está validada pela medição, não só pelo raciocínio.

**Achado novo da medição:** criar uma edição com 2.000 programas na área **trava a janela por 37,5 s**. Só
2,4 s são cálculo; o resto é ler os 2.000 arquivos do disco de forma síncrona na thread da interface
(`web_bridge.py:1248` `_scan_lote` ← `_rebuild_derived:1274` ← `createEdit:693`). Isso **sobrevive à remoção da
gaveta** e vira o pior gargalo restante → etapa 6b, acrescentada a pedido do Mestre.

---

## O que sai e o que entra

**Sai (backend):** `pickFolder` + `_async_load_folder` + `_on_folder_loaded_main_thread` (a varredura tripla),
`importFolder` do estado (o payload de 400 KB), `importPrograms`, `_import_paths`, `_load_import_folder`,
`getQuickAccessFolders` / `openQuickAccessFolder` (o "Acesso rápido" só servia para reabrir a gaveta).

**Sai (contrato HTML):** `renderImporter`, `_impFiltered`, `toggleImport`, `selectVisibleImports`,
`addImportedToWorkspace`, `_openImportDrawer` e o CSS/markup do painel de importação.

**Entra:** o botão "Adicionar Programas ao Editor" passa a chamar `addPrograms()` direto. O seletor nativo já
dá de graça o que a gaveta fazia à mão — busca por nome, ordenar por data/nome/tamanho, Ctrl+A, pré-visualização,
navegar entre pastas — e é virtualizado pelo próprio Windows, então 2.000 arquivos não custam nada.

**O que a gaveta fazia e o nativo não faz:** mostrar o selo "Na área" nos arquivos já importados. Mitigação:
`addPrograms` já ignora duplicados (`web_bridge.py:312`); basta o toast dizer "12 adicionados · 3 já estavam na área".

---

## Custos honestos (nomeados, não bloqueantes)

1. **O vídeo de vendas mostra a gaveta.** `docs/site/LP_v4/LP_v4_roteiro-video.md:102-106` (cena 1) filma
   "Adicionar Programas" → painel deslizando → `#imp-list` com 30 arquivos → "Selecionar visíveis". O VIDEO-01
   está embedado na LP. A cena 1 precisa ser refeita (editar `docs/site/LP_v4/VIDEO-01/demo-video01.html` +
   `auto-player.js` e re-renderizar por `gerar_final.ps1`). **Não faz parte deste plano** — é etapa separada, a
   decidir depois de a otimização estar de pé. A "gaveta inline" do roteiro (linha 134) é outra coisa (expansão
   do chip na linha) e **continua existindo**.
2. **Arrastar-e-soltar não existe hoje na UI web.** O drop só está na lista Qt legada
   (`ui/components/program_list_v4.py:550-562`), que sai no Gate 7. Fazer drag-and-drop no QWebEngine é trabalho
   novo de verdade — fora do plano até o Mestre pedir.
3. **O gargalo se desloca, não some.** Se o usuário der Ctrl+A em 2.000 arquivos no seletor nativo, os 2.000
   entram na área de trabalho e o `renderFiles` (`01-...html:2764`) sem virtualização volta a travar. Por isso as
   etapas 4 e 6 abaixo são obrigatórias, não opcionais.
4. **`publish()` é território não medido até a etapa 1.1 rodar.** Por arquivo alterado: read + encode + write
   temp + `flush`+`fsync` + reread completo + 2× SHA-256 (`web_bridge.py:889-935`, `core/inplace_save.py:44-97`,
   `_write_bytes_atomic` em `file_handler.py:114-127`). É o botão "Publicar" de verdade — se o número da 1.1 for
   ruim, vira etapa nova com gate do Mestre, não uma correção silenciosa aqui.
5. **Fila de bug-report sem teto.** `core/bug_report.py` reenvia a cada 10 min pela vida do processo, sem limite
   de disco — risco em máquina de chão de fábrica sem internet (já houve bloqueio 403 real,
   `02-CONTEXTO-FLOWNC.md:365`). Nomeado, fora do caminho quente deste plano.
6. **71% dos `@Slot` (27 de 38) despejam o `_state` inteiro** — mais amplo que os exemplos da causa 3 original;
   já coberto pela mitigação da causa 3 (contador de revisão da etapa 6), sem etapa extra.

---

## Etapas

Cada etapa abaixo tem sub-passos atômicos: 1 verbo de ação, 1 alvo (arquivo\:linha quando aplicável), 1 critério
de conclusão mensurável. Um passo só conta como concluído quando o critério dele bate — não antes.

**Parada segura (vale para todas as etapas de código).** Antes de começar qualquer etapa: `git status` limpo e
um commit de referência anotado. Se a etapa falhar e não for consertável em ≤2 tentativas: `git checkout --` nos
arquivos daquela etapa (ou `git revert` se já commitado), rodar `pytest`+`ruff`+`mypy` para confirmar que
voltou ao verde, reportar ao Mestre com o erro exato e **parar** — nunca commitar quebrado, nunca "seguir para
a próxima etapa e voltar depois". `[CRÍTICO]` marca etapa que, se sair errada, quebra o app para o usuário ou
apaga comportamento sem volta fácil — nessas, o reporte ao Mestre é obrigatório antes de avançar, mesmo dando
tudo certo.

1. ~~**Bancada de medição (baseline)** — `tools/bench_pasta_grande.py`.~~ **CONCLUÍDA** — ver a tabela acima;
   baseline em `_sessao/bench/antes.json`. Reusar com `--json depois.json --comparar antes.json`. — *pequeno*

### 1.1 — Estender a bancada + baseline das frentes novas (`tools/bench_pasta_grande.py`)
Rodar **antes** de tocar em qualquer arquivo de produção (etapa 2 em diante). Fonte dos 10 passos:
`AUDITORIA-DESEMPENHO-PASTA-GRANDE.md`, seção "Fase 2 — Etapas de execução". Sem baseline destas frentes, a
etapa 11 (medição final) não detecta regressão nem ganho nelas.

- **1.1.1** Criar em `tools/bench_pasta_grande.py` o context manager `latencia_artificial(min_s=0.005, max_s=0.015)`
  que substitui `os.stat`/`Path.stat`/`Path.read_bytes` por versões com `time.sleep` aleatório antes de
  delegar ao original (mesmo padrão liga/desliga de `ContadorDeDisco`). **Critério:** função existe, é
  importável, e um teste manual dentro do bloco `with latencia_artificial():` mostra `Path.stat()` mais lento
  que fora do bloco.
- **1.1.2** Criar `_ler_textos_paralelo(paths, workers=8)` em `tools/bench_pasta_grande.py`, reimplementando o
  miolo de `_scan_lote` (`web_bridge.py:1256-1271`) com `concurrent.futures.ThreadPoolExecutor` — protótipo só
  de medição, não altera `web_bridge.py`. **Critério:** para a mesma lista de paths, `_ler_textos_paralelo`
  retorna o mesmo dict `{path: texto}` que a leitura sequencial já usada na bancada.
- **1.1.3** Adicionar os parâmetros `linhas_corpo: int = 60` e `ocorrencias_extra: int = 0` à função
  `gerar_pasta()` (hoje fixo em 60, `bench_pasta_grande.py:140`) e a flag CLI `--linhas-corpo`. **Critério:**
  rodar `tools/bench_pasta_grande.py --n 2000` sem a flag nova produz exatamente os mesmos números de
  `_sessao/bench/antes.json` (regressão zero).
- **1.1.4** Dentro de `rodar()`, no loop `for quantos in (200, len(caminhos))` (linha 204), logo após medir
  "criar edicao em {quantos}", chamar e medir `bridge.runCheck` (não consome os edits) e, na sequência,
  `bridge.publish` (consome/reseta os edits). **Critério:** a saída da bancada lista `ms`/`cpu_ms` para
  `runCheck` e `publish` nos dois tamanhos (200 e N total).
- **1.1.5** Criar `cenarios_multi_edicao(bridge, caminhos)` que cria E=1, 2, 5 e 10 edições em sequência sobre
  N=2000, imprimindo uma linha `"criar edicao #E (acumulada, 2000)"` por chamada de `createEdit`. **Critério:**
  a saída tem 4 linhas (E=1,2,5,10), cada uma com `ms`/`cpu_ms` própria.
- **1.1.6** Rodar os cenários das etapas 1.1.4 e 1.1.5 usando `gerar_pasta(..., linhas_corpo=4000,
  ocorrencias_extra=50)` (arquivo grande, ~200-300 KB, dezenas de ocorrências do token trocado). **Critério:**
  a saída da bancada tem uma seção separada rotulada "arquivo grande" com os mesmos cenários.
- **1.1.7** Criar `medir_partida()`, ativada pela flag `--startup`, que cronometra `ensure_seed()`,
  `beta_guard.check()` + `beta_guard.record_run()`, `ensure_machine_store_initialized()` chamada 1× isolada e
  depois 2× em sequência, e a construção de `FlowNCBridge()`; reporta também (sem cronometrar) o tamanho em
  bytes de `flownc/assets/js/codemirror.bundle.js`. **Critério:** `python tools/bench_pasta_grande.py --n 1
  --startup` imprime todos esses números sem erro.
- **1.1.8** Criar `rss_mb()` usando `ctypes.windll.psapi.GetProcessMemoryInfo` (`WorkingSetSize`) e amostrar em
  4 pontos: antes de qualquer cenário, depois de importar 2000, depois de 10 edições acumuladas (1.1.5), depois
  de publicar (1.1.4). **Critério:** a saída da bancada lista 4 valores de RSS em MB, em ordem crescente ou
  decrescente coerente com o que cada ponto faz.
- **1.1.9** Criar `medir_json_parse(payload: str)` que escreve o payload num arquivo temporário e roda via
  `subprocess.run` um one-liner Node que cronometra `JSON.parse`, aplicado ao maior payload gerado (criar
  edição em 2000, ≈653 KB). Se `shutil.which("node")` não achar nada, pular com aviso no relatório em vez de
  falhar. **Critério:** com Node disponível, a saída mostra ms de `JSON.parse`; sem Node, a bancada termina sem
  erro e imprime o aviso.
- **1.1.10** Rodar `flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py --n 2000 --startup --json
  _sessao/bench/antes-completo.json` com todas as flags novas ligadas por padrão dentro de `rodar()`.
  **Critério:** o arquivo `_sessao/bench/antes-completo.json` existe e contém todos os cenários novos (1.1.1 a
  1.1.9) além dos já existentes em `antes.json`.
- **1.1.11** Escrever `_sessao/AUDITORIA-DESEMPENHO.md` com 4 seções: A) veredito em 5 linhas (escrito por
  último), B) erros do plano (copiar da Missão 1 da auditoria), C) oportunidades novas ranqueadas com os
  números reais de 1.1.1-1.1.10 substituindo os `[medir]`, D) o que foi medido e está OK (copiar da auditoria).
  **Critério:** o arquivo existe com as 4 seções tituladas A/B/C/D preenchidas, nenhum `[medir]` restante.
- **Verificação 1.1:** `ruff check tools/bench_pasta_grande.py` sai verde; `git status` mostra alteração
  **só** em `tools/bench_pasta_grande.py` e `_sessao/`; rodar sem as flags novas reproduz
  `_sessao/bench/antes.json` sem diferença.
- **Se falhar:** esta etapa não toca produção — falha aqui é barata. Sub-passo que não fechar (ex.: Node
  ausente em 1.1.9, `ctypes` recusando em 1.1.8) **degrada com aviso** e a bancada segue: registrar no relatório
  "não medido: <motivo>" e continuar. Exceção: se **1.1.3 quebrar a regressão zero** (números divergindo de
  `antes.json`), parar — a bancada perdeu comparabilidade e todo o resto do plano depende dela; consertar antes
  de seguir. Se `bridge.publish` (1.1.4) escrever fora do `tempfile.mkdtemp()` da bancada, abortar na hora.
- **Verificar antes de avançar para a etapa 2:** `_sessao/bench/antes-completo.json` existe, tem os cenários
  novos, e o número de "criar edicao em 2000" bate com os 37,5 s do baseline (±20%) — se não bater, a máquina
  ou o corpus mudou e o baseline não serve de comparação. — *intermediário*

### 2 — Remover a gaveta: backend (`flownc/ui/web_bridge.py`) **[CRÍTICO]**
> **Dependência dura: as etapas 2 e 3 são uma unidade.** Com a 2 pronta e a 3 não, o contrato HTML ainda chama
> slots que não existem mais → app quebrado na mão do usuário. Não commitar a 2 sozinha, não gerar build entre
> as duas, não encerrar sessão com a 2 aplicada e a 3 pendente. Se a sessão precisar acabar no meio:
> `git stash -u` das duas juntas ou reverter a 2.
- **2.1** Remover os slots `pickFolder`, `_async_load_folder`, `_on_folder_loaded_main_thread`. **Critério:**
  `grep -n "def pickFolder\|_async_load_folder\|_on_folder_loaded_main_thread" flownc/ui/web_bridge.py` não
  retorna nenhuma linha.
- **2.2** Remover `importFolder`, `importPrograms`, `_import_paths`, `_load_import_folder`. **Critério:**
  `grep` pelos 4 nomes em `flownc/ui/web_bridge.py` não retorna nenhuma linha.
- **2.3** Remover `getQuickAccessFolders`, `openQuickAccessFolder`. **Critério:** `grep` pelos 2 nomes em
  `flownc/ui/web_bridge.py` não retorna nenhuma linha.
- **2.4** Remover a chave `importFolder` de `initial_web_state` (`:98`). **Critério:** a chave `"importFolder"`
  não aparece mais no dicionário retornado por `initial_web_state`.
- **2.5** Editar `_on_folder_changed` (`:1128`) para não remontar mais a listagem da pasta e passar a só
  atualizar `mod`/`size`/`type` dos programas já presentes na área. **Critério:** a função não referencia mais
  `importFolder` nem nenhum dos nomes removidos em 2.1-2.3.
- **2.6** Remover os 5 testes órfãos de `flownc/tests/test_web_bridge.py`: `test_pick_folder_popula_gaveta_nao_area`,
  `test_pick_folder_cancelado_nao_altera_estado`, `test_import_programs_move_so_os_marcados`,
  `test_quick_access_folders_global_temporario`, `test_folder_changed_merges_import_folder_sem_limpar_area`.
  **Critério:** `grep` pelos 5 nomes em `flownc/tests/test_web_bridge.py` não retorna nenhuma linha.
- **2.7** Rodar `pytest flownc/tests/test_web_bridge.py`, `ruff check flownc/ui/web_bridge.py`, `mypy
  flownc/ui/web_bridge.py`. **Critério:** os 3 comandos terminam sem erro (saída verde).
- **Se falhar:** o modo de falha esperado é remoção em excesso — apagar algo que o caminho novo ainda usa
  (`addPrograms`, `loadingFolder`, `folderSync`, `_program_from_path`). Sintoma: `NameError`/`AttributeError`
  no pytest. Conserto: restaurar só o símbolo faltante (`git diff` mostra o que saiu), não reverter a etapa
  inteira. Se pytest continuar vermelho após 2 tentativas, `git checkout -- flownc/ui/web_bridge.py
  flownc/tests/` e reportar ao Mestre com o traceback.
- **Verificar antes de avançar para a etapa 3:** os 3 comandos de 2.7 verdes **e** `grep -rn
  "pickFolder\|importPrograms\|getQuickAccessFolders\|_import_paths" flownc/` retornando zero linhas fora do
  contrato HTML (o HTML ainda tem as chamadas — é exatamente isso que a etapa 3 vai limpar). — *intermediário*

### 3 — Remover a gaveta: contrato visual (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`) **[CRÍTICO]**
> Remove uma tela inteira de um **contrato protegido** e é a metade visível do par 2+3 (ver aviso na etapa 2).
> Erro aqui aparece direto na cara do usuário como tela quebrada ou botão morto.
- **3.1** Remover as funções `renderImporter`, `_impFiltered`, `toggleImport`, `selectVisibleImports`,
  `addImportedToWorkspace`, `_openImportDrawer`, `pickFolderIntoDrawer()` (`:2613`), `repickFolder()` (`:2626`).
  **Critério:** `grep` pelos 8 nomes no arquivo não retorna nenhuma linha.
- **3.2** Remover a variável `rememberedFolder` (`:2022`) e as 2 linhas que a populam dentro de `render()`
  (`:2109-2110`). **Critério:** `grep -n "rememberedFolder"` no arquivo não retorna nenhuma linha.
- **3.3** Remover o branch de auto-abrir a gaveta dentro de `render()` (`:2096-2104`). **Critério:** o corpo de
  `render()` não contém mais nenhuma chamada a `openImporter()` nem verificação de `loadingFolder` que dispare
  abertura automática de painel.
- **3.4** Remover o markup e o CSS do painel de importação (a gaveta em si). **Critério:** nenhum elemento com
  `id`/classe referente a `importer`/`imp-list`/painel de importação sobra no HTML; carregar o contrato num
  navegador não mostra mais o painel.
- **3.5** Trocar os 2 pontos de entrada que sobram — CTA (`:1555`) e aba da rail (`:1737`) — para chamar
  `addPrograms()` direto no `onclick`, em vez de `openImporter()`. **Critério:** `grep -n "openImporter()"` no
  arquivo retorna só a ocorrência do botão fantasma tratado em 3.6 (ou zero, se 3.6 também remover a função e
  substituir por `reimportLastFolder()`).
- **3.6** Criar o slot `reimportLastFolder()` em `flownc/ui/web_bridge.py`: ler a pasta guardada (persistida
  junto com a "última pasta usada" da etapa 4) via `os.scandir()`, filtrar por extensão CNC, chamar o mesmo
  caminho de dedup que `addPrograms()` usa (`:312`), sem abrir `QFileDialog`. Se a pasta não existir mais, cair
  para o comportamento normal (abrir o diálogo) e emitir um toast de aviso. **Critério:** chamar
  `bridge.reimportLastFolder()` com uma pasta válida adiciona os arquivos ao estado sem qualquer chamada a
  `QFileDialog`; chamar com pasta inexistente não lança exceção e aciona o fallback.
- **3.7** Ligar o botão fantasma "Abrir os programas da pasta lembrada" (`:1568`) a `reimportLastFolder()` em
  vez de `openImporter()`. **Critério:** esse é o único ponto de entrada da UI que chama `reimportLastFolder()`;
  os outros 2 (3.5) continuam chamando `addPrograms()`.
- **3.8** Ajustar o estado vazio da área de trabalho para apontar direto ao seletor nativo (texto/CTA), sem
  menção à gaveta. **Critério:** com a área vazia, o único caminho visível de entrada é o CTA que chama
  `addPrograms()`.
- **3.9** Criar 3 testes para `reimportLastFolder()` em `flownc/tests/test_web_bridge.py`: pasta válida (adiciona
  arquivos, sem diálogo), pasta inexistente (cai para o diálogo, sem erro), sem `rememberedFolder` salvo (mesmo
  fallback). **Critério:** os 3 testes existem e passam em `pytest flownc/tests/test_web_bridge.py`.
- **3.10** Rodar `PROTOCOLO-DE-REVISAO-VISUAL.md` nas áreas tocadas (estado vazio, CTA, botão fantasma, aba da
  rail). **Critério:** app e contrato batem pixel a pixel nessas áreas (altura, espaçamento, estados).
- **Se falhar:** modo de falha nº1 é `ReferenceError` no console do QWebEngine — sobrou chamada para função
  apagada. Conserto: abrir o console (não adivinhar), ler o nome que falta, e ou remover a chamada órfã ou
  religá-la ao destino novo (`addPrograms`/`reimportLastFolder`). Modo nº2 é CSS: apagar regra compartilhada
  com outra tela e desalinhar o painel restante — conserto é restaurar a regra, **nunca escrever CSS novo**
  (regra do plano: esta etapa é só remoção). Se o app não abrir ou a revisão visual reprovar após 2 tentativas:
  `git checkout -- docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, reverter também a etapa 2 (par indivisível)
  e reportar ao Mestre.
- **Verificar antes de avançar para a etapa 4 [CRÍTICO — gate manual, não só automático]:** abrir o app real
  (`FLOWNC_WEB_UI` padrão), com console aberto, e percorrer os 3 caminhos: (a) CTA da área vazia → seletor
  nativo abre e importa; (b) aba da rail → seletor nativo abre; (c) botão "pasta lembrada" → importa sem
  diálogo. **Zero erro no console** nos 3. Mais `pytest flownc/tests/` verde e os 3 testes novos de 3.9
  passando. Reportar ao Mestre com o resultado dos 3 caminhos antes de seguir. — *intermediário*

### 4 — `addPrograms` pronto para N alto (`web_bridge.py:298`)
- **4.1** Trocar o argumento de pasta inicial do `QFileDialog.getOpenFileNames` de `""` (`:305`) para a última
  pasta usada (persistida em disco/estado). **Critério:** chamar `addPrograms()` duas vezes seguidas abre o
  diálogo na mesma pasta da 1ª chamada.
- **4.2** Trocar `_program_from_path` por arquivo (1 `stat()` cada, na thread da UI) por uma função que lê os
  metadados em lote. **Critério:** importar 200 arquivos gera no máximo 1 `stat()` por arquivo (não mais que
  200 no total, medido pela bancada).
- **4.3** Acima de ~300 arquivos selecionados, mover a leitura em lote para uma thread, reaproveitando o overlay
  `loadingFolder` já existente (`01-...html:2092`). **Critério:** importar 2000 arquivos não bloqueia a
  interface (overlay aparece e a janela responde a cliques) e termina com um único `stateChanged` no fim.
- **Se falhar:** 4.3 é o sub-passo arriscado (thread + estado compartilhado). Modos de falha: overlay que
  nunca some (thread morre sem sinalizar), lista duplicada (dois `stateChanged`), ou crash por tocar objeto Qt
  fora da thread principal. **Fallback aceitável e suficiente:** manter a leitura síncrona (só 4.1 + 4.2, que
  já cortam a maior parte dos `stat()`) e registrar no plano que 4.3 ficou pendente — a meta de importação já
  passa sem thread na maioria dos casos. Não insistir em thread quebrada: reportar e seguir.
- **Verificar antes de avançar para a etapa 5:** rodar a bancada e confirmar "importar 2000 pelo seletor
  nativo" ≤ o número do baseline (424 ms) e no máximo 1 `stat()` por arquivo; `pytest`+`ruff`+`mypy` verdes.
  — *intermediário*

### 5 — Monitor enxuto (`core/folder_monitor.py`) **[CRÍTICO]**
> Única etapa que pode **regredir comportamento silenciosamente**: se o watcher não avisar, o usuário não vê
> erro — vê uma lista desatualizada e confia nela. Num editor de G-code isso é pior que travar.
- **5.1** Parar de tirar snapshot da pasta inteira; vigiar só as pastas-pai dos programas **importados** via
  `QFileSystemWatcher`. **Critério:** com 2000 arquivos numa pasta não importada, o app parado por 10 s não
  gera syscalls de `stat`/`iterdir` sobre essa pasta (medido pela bancada `ContadorDeDisco`).
- **5.2** Criar um `QTimer` que confere `mtime`/`size` só dos arquivos que estão na área (dezenas), a 5 s com a
  janela em foco e degradando para 30 s sem foco. **Critério:** editar um arquivo da área por fora do app
  atualiza a linha correspondente em até 5 s com a janela em foco, e em até 30 s com a janela sem foco.
- **5.3** Adicionar `try/except OSError` em torno do `iterdir()` do poll (`folder_monitor.py:100-121`).
  **Critério:** simular `OSError` no `iterdir()` (monkeypatch em teste) não derruba o poll nem lança exceção
  não tratada.
- **5.4** Criar `core/cnc_files.py` com a lista de extensões CNC e `_is_cnc_file` unificadas, substituindo as 3
  cópias (`web_bridge.py:30`, `folder_monitor.py:19`, `program_list_v4._CNC_EXTS`) e as 2 cópias de
  `_is_cnc_file`. **Critério:** `grep` pelas listas de extensão antigas nos 3 arquivos originais não retorna
  nenhuma linha; todos os 3 importam de `core/cnc_files.py`.
- **5.5** Trocar a checagem de arquivo por extensão para usar `os.scandir()` (1 syscall por arquivo) em vez do
  padrão anterior (3 syscalls). **Critério:** a bancada mede 1 syscall por arquivo checado no caminho do
  monitor, não 3.
- **5.6** Criar, em `tools/bench_pasta_grande.py`, um teste com **latência simulada** (usando
  `latencia_artificial` de 1.1.1) sobre `stat`/`iterdir` no caminho do monitor. **Critério:** o teste roda sem
  erro e reporta o tempo do poll sob latência simulada.
- **5.7** Rodar `pytest flownc/tests/`, `ruff check flownc/core/folder_monitor.py flownc/core/cnc_files.py`,
  `mypy` nos 2 arquivos. **Critério:** os 3 comandos terminam sem erro.
- **Se falhar:** o poll de segurança **é** o fallback embutido — se o `QFileSystemWatcher` não notificar (caso
  da hipótese herdada do SMB), o timer de 5 s/30 s ainda pega a mudança. Por isso 5.1 e 5.2 andam juntas:
  **proibido** entregar o watcher sem o poll da área, mesmo que os testes locais passem sem ele. Se a
  unificação de extensões (5.4) quebrar outro módulo, restaurar a constante no módulo afetado importando de
  `cnc_files.py` — não duplicar a lista de volta. Se a detecção regredir e não fechar em 2 tentativas: reverter
  `folder_monitor.py` para o polling anterior (mais custoso, mas correto) e reportar — **listagem correta
  ganha de listagem rápida**, sem exceção.
- **Verificar antes de avançar para a etapa 6 [CRÍTICO — gate manual]:** com o app aberto e 20 programas na
  área, editar 1 arquivo por fora (bloco de notas) e apagar outro; confirmar que as duas linhas atualizam
  sozinhas dentro de 5 s (janela em foco). Repetir com a janela minimizada e conferir em até 30 s. Mais:
  bancada mostrando o app parado 10 s com **~0 syscalls** sobre pasta não importada (baseline: 20.015).
  Reportar os dois resultados ao Mestre antes de seguir. — *intermediário*

### 6 — Lista da área de trabalho virtualizada (`01-...html:2760` `renderFiles`)
> **Regra obrigatória (a partir de 01/08/2026 — as etapas 2/3/5 pularam isso e o Mestre corrigiu):**
> **nunca editar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` direto.** Antes de tocar o contrato,
> usar/atualizar a cópia de trabalho `docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/
> SUGESTAO-ETAPA-06-LISTA-VIRTUALIZADA.html` (já existe, cópia fiel pós-gaveta), mostrar ao Mestre e
> só aplicar no `01` oficial depois do "sim" explícito — `PROTOCOLO-DE-MELHORIAS.md §3A`. Vale para
> esta etapa e para qualquer etapa seguinte (6b, 7, 13) que também toque o contrato. Ver `LESSONS.md`
> 2026-08-01 e `DECISOES-DA-SESSAO.md` na mesma pasta.
- **6.1** Reescrever `renderFiles` para desenhar só as linhas visíveis, reaproveitando o padrão de janela
  virtual já validado em `_paintEditorWindow` (`:4690`). **Critério:** com 2000 programas na área, o DOM da
  lista contém só as linhas visíveis + margem de scroll (não 2000 nós), medido inspecionando o DOM no
  navegador.
- **6.2** Ajustar `ajustaOverflow` (`:2872`) para medir só as linhas visíveis, não a lista inteira. **Critério:**
  `ajustaOverflow` não itera sobre `state.programs` completo quando a lista tem 2000 itens.
- **6.3** Preservar o caminho rápido `_selOnly` (`:2119`), trocando `JSON.stringify(state.programs)` por um
  contador de revisão vindo do Python. **Critério:** marcar/desmarcar uma caixinha com 2000 programas na área
  não serializa a lista inteira (medido pelo tamanho do JSON transmitido pela bancada, meta < 20 KB).
- **Se falhar:** virtualização erra de 3 jeitos conhecidos — linha em branco no meio do scroll (altura de item
  calculada errada), seleção que "pula" ao rolar (índice do DOM confundido com índice do dado), e scroll que
  não chega no fim (altura total do espaçador errada). Nos 3, o conserto é comparar com
  `_paintEditorWindow` (`:4690`), que já resolve isso — **copiar o padrão, não inventar outro**. Se o contador
  de revisão (6.3) der estado velho na tela, voltar `_selOnly` para o `JSON.stringify` anterior e manter só
  6.1+6.2: ainda entrega o ganho principal (DOM), perde só o do payload.
- **Verificar antes de avançar para a 6b:** com 2000 na área — rolar do topo ao fim sem linha em branco;
  marcar 5 itens espalhados, rolar, e confirmar que **os mesmos 5** continuam marcados; "selecionar todos" e
  conferir a contagem = 2000. Bancada: clique de caixinha < 16 ms e JSON < 20 KB. — *avançado*

### 6b — Destravar a criação de edição em lote (`web_bridge.py:1248` `_scan_lote`) **[CRÍTICO]**
> Mexe no caminho que **lê o conteúdo dos programas** — o dado que vira edição publicada no arquivo do cliente.
> Erro aqui não é lentidão: é conteúdo trocado. Além disso, o `PROTOCOLO-DE-DESEMPENHO.md:69` registra que a
> tentação de "tornar assíncrono" já quebrou a suíte uma vez.
Contexto: 37,5 s de janela congelada com 2000 programas na 1ª chamada de `createEdit` (cache frio); chamadas
seguintes com o mesmo `mtime` já batem em `_texto_cacheado` (`:1226`) e são baratas.
- **6b.1** Trocar a leitura sequencial de `_scan_lote` por `ThreadPoolExecutor` (~8 workers). **Critério:**
  criar edição em 2000 programas (cache frio) leva ≤ 5 s de parede (medido pela bancada).
- **6b.2** Criar uma thread que aquece `_texto_cacheado` logo após importar, limitada aos programas da área e
  cancelável ao trocar de pasta. **Critério:** a 1ª chamada de `createEdit` após esperar a thread de aquecimento
  terminar leva < 500 ms.
- **6b.3** Corrigir `_aplicar_swap` (`ui/lote_scan.py:108-116`) de fatiamento+concatenação por ocorrência
  (O(k×n)) para construção via lista de partes + `"".join()` (O(n)). **Critério:** rodar a bancada com arquivo
  grande (`linhas_corpo=4000, ocorrencias_extra=50`, de 1.1.6) mostra tempo de CPU de `_aplicar_swap` crescendo
  linearmente com o número de ocorrências, não quadraticamente.
- **6b.4** Rodar a bancada de multi-edição (1.1.5) com E=1, 2, 5, 10 sobre N=2000 e comparar o tempo por chamada
  de `createEdit`. **Critério:** se o tempo por chamada não crescer mais que linearmente com E e a meta "≤5 s
  cache frio / <500 ms aquecido" se sustenta em E=10, a etapa fecha; se não bater, reportar ao Mestre e não
  prosseguir sozinho.
- **6b.5** Rodar `pytest flownc/tests/`, `ruff check flownc/ui/web_bridge.py flownc/ui/lote_scan.py`, `mypy` nos
  2 arquivos — confirmando que `createEdit`, `runCheck` e `publish` continuam com a mesma assinatura síncrona.
  **Critério:** os 3 comandos terminam sem erro; diff dos 2 arquivos não muda nenhuma assinatura pública.
- **Se falhar:** cada sub-passo tem fallback próprio e **independente** — não é tudo ou nada.
  · 6b.1 (paralelo): se der resultado inconsistente ou exceção engolida dentro do executor, voltar ao
  sequencial e ficar só com 6b.2+6b.3. Regra: `ThreadPoolExecutor` só lê arquivo; **nada** de tocar `_state`
  ou emitir sinal Qt de dentro do worker.
  · 6b.2 (aquecer cache): se a thread de aquecimento brigar com troca de pasta (texto de pasta antiga
  entrando na nova), desligar o aquecimento — é otimização de conforto, não de correção.
  · 6b.3 (`_aplicar_swap`): se o join der resultado diferente do fatiamento, **reverter na hora** — este é o
  ponto onde um bug corrompe o G-code do cliente.
  · 6b.4: se a meta não bater em E=10, **não escalar sozinho** (nada de tornar `createEdit` assíncrono, nada de
  cache global novo): reportar o número ao Mestre e parar a etapa.
  Limite duro: se `pytest` ficar vermelho, reverter os 2 arquivos e reportar — jamais ajustar o teste para
  passar.
- **Verificar antes de avançar para a etapa 7 [CRÍTICO — correção antes de velocidade]:** pegar 5 arquivos
  reais, criar uma edição de substituição, publicar, e comparar o resultado **byte a byte** com o resultado da
  mesma operação no build anterior (ou com o esperado escrito à mão). Idênticos = pode seguir; qualquer
  divergência = reverter 6b inteira. Só depois olhar o número da bancada (≤5 s frio / <500 ms aquecido).
  — *intermediário*

### 7 — Cortes autorizados
> **7.1 toca o contrato visual — regra da etapa 6 vale aqui também:** cópia de trabalho primeiro
> (`docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/`), aprovação do Mestre, só depois o `01`
> oficial. Não editar `01-PAINEL-CONTRATO-VISUAL.html` direto.
- **7.1** Remover `runVerify` (`:970`), `_codes_das_edicoes` (`:1002`), o ramo `state.verify`/`renderVerify`
  (`:2184`)/`openVerifier` (`:2196`) do contrato e do backend. **Critério:** `grep` pelos 5 nomes nos 2 arquivos
  não retorna nenhuma linha.
- **7.2** Remover `undoLastSave` (`:1075`). **Critério:** `grep -n "undoLastSave"` em `web_bridge.py` não
  retorna nenhuma linha.
- **7.3** Remover `ping` (`:205`). **Critério:** `grep -n "def ping"` em `web_bridge.py` não retorna nenhuma
  linha.
- **7.4** Remover `core/batch.py`. **Critério:** o arquivo não existe mais e `grep -rn "core.batch\|from .batch"`
  no projeto não retorna nenhuma linha fora de `flownc/tests/`.
- **Se falhar:** único risco é remover algo que a CLI (`flownc/cli.py`) ainda usa — a auditoria confirmou que
  `core/batch.py` só é importado por `cli.py`/testes, mas **conferir com grep antes de apagar**, não confiar na
  lista. Se `pytest` acusar import quebrado, restaurar o arquivo (`git checkout --`) e reduzir o corte ao que
  sobrar seguro. Remoção é sempre 100% reversível por git: nunca é motivo para parar o plano.
- **Verificar antes de avançar para a etapa 8:** `pytest flownc/tests/` verde, app abre sem erro no console, e
  o menu que continha "Verificar" não deixou item morto/clicável na UI. — *pequeno*

### 8 — Caches sem redundância e com teto
- **8.1** Cortar a redundância entre `_read_cache` (`core/file_handler.py:38`) e `_text_cache`
  (`web_bridge.py:186`) — escolher 1 fonte de verdade para o texto normalizado, o outro passa a reaproveitar
  essa fonte em vez de guardar cópia própria. **Critério:** o mesmo arquivo lido 2× não aparece armazenado em
  2 estruturas de cache diferentes (verificar por instrumentação/teste).
- **8.2** Transformar a cache restante num LRU com teto (200 arquivos / 64 MB). **Critério:** ler
  sequencialmente mais de 200 arquivos diferentes mantém o tamanho da cache abaixo do teto (medido por
  contagem de entradas/soma de bytes num teste).
- **8.3** Rodar `pytest flownc/tests/test_file_handler.py flownc/tests/test_web_bridge.py`. **Critério:** verde.
- **Se falhar:** cache é onde bug vira dado errado. Dois modos: (a) invalidação frouxa — arquivo mudou no disco
  e o app serve texto velho; (b) LRU despejando entrada ainda em uso no meio de uma edição. Teste obrigatório
  para (a): ler arquivo → alterar por fora → ler de novo → **tem que vir o conteúdo novo** (a chave por
  `mtime_ns` que já existe garante isso; se 8.1 quebrar essa chave, reverter). Se a unificação de 8.1 ficar
  arriscada, **entregar só 8.2** (teto nos dois caches como estão) — resolve o risco de memória, que é o
  objetivo real; a redundância é higiene, pode ficar para depois.
- **Verificar antes de avançar para a etapa 9:** o teste de invalidação acima passando + memória sob controle
  na bancada (RSS de 1.1.8 não cresce indefinidamente ao ler 500 arquivos). — *pequeno*

### 9 — Micro-ineficiências
- **9.1** Unificar as 2 chamadas de `track_renomeacoes` por rebuild (`web_bridge.py:1282` e `lote_scan.py:270`)
  em 1 só, cada uma com seu próprio `destino.exists()` em disco. **Nota de ordem:** na "Ordem" do plano, a
  etapa 9 roda **antes** da 13 — `track_renomeacoes` ainda existe neste ponto, aplicar a correção normalmente
  (a etapa 13.3 remove a função inteira depois; não há conflito). **Critério:** `destino.exists()` é chamado no
  máximo 1× por arquivo por rebuild (medido por contagem de chamadas num teste ou log).
- **9.2** Fazer `getFanucManual` (`:1012`) cachear o conteúdo do manual em vez de reler a cada chamada.
  **Critério:** chamar `getFanucManual` 2× seguidas produz só 1 leitura de disco (medido por contagem de I/O
  num teste).
- **9.3** Corrigir `setMachineCommand` (`:618-619`) para emitir `stateChanged` **ou** retornar `getState()`, não
  os dois. **Critério:** chamar `setMachineCommand` dispara exatamente 1 render no lado JS (não 2).
- **9.4** Corrigir `createEdit` (`:716-718`) para 1 única passada (evitar `getState()` → `json.loads` → set →
  `json.dumps`). **Critério:** o corpo de `createEdit` não contém mais `json.loads(self.getState())` seguido de
  `json.dumps` separado — usa a estrutura em memória direto.
- **Se falhar:** os 4 sub-passos são **independentes** — falhar um não bloqueia os outros; reverter só o que
  falhou e seguir. O único com risco de comportamento é 9.3: se cortar o `stateChanged` errado, a tela para de
  atualizar ao trocar de máquina (sintoma: escolher a máquina e nada mudar na UI). Nesse caso, manter o
  `stateChanged` e cortar o `return getState()` — não o contrário. Ganho pequeno não justifica risco: qualquer
  sub-passo que dê trabalho acima do trivial, pular e anotar.
- **Verificar antes de avançar para a etapa 10:** `pytest`+`ruff`+`mypy` verdes; trocar de máquina no app
  atualiza a UI exatamente 1 vez (não zero, não duas). — *pequeno*

### 10 — Sincronizar docs
> **Nota de ordem:** na "Ordem" do plano, a etapa 10 roda **antes** da 13 — nesta etapa só existem as remoções
> das etapas 2, 3 e 7 (a gaveta e os cortes autorizados). As remoções da etapa 13 (remover/renomear/inserir)
> ainda não aconteceram; essa parte da sincronia de docs é feita dentro da própria etapa 13 (sub-passo 13.5),
> não aqui.
- **10.1** Editar `docs/_canonico/12-FUNCOES-DO-SISTEMA.md`: remover as funções cortadas nas etapas 2, 3 e 7
  (lista completa: ver o que sai em "O que sai e o que entra" + os 4 nomes da etapa 7) e reescrever o item #11
  "Importar programas" para descrever o fluxo novo (seletor nativo + `reimportLastFolder`). **Critério:**
  `grep` pelos nomes das funções removidas nessas 3 etapas, no doc, não retorna nenhuma linha; o item #11
  descreve `addPrograms`/`reimportLastFolder`, não a gaveta.
- **10.2** Editar `docs/_canonico/02-CONTEXTO-FLOWNC.md` com o novo fluxo de entrada de programas. **Critério:**
  o doc menciona o seletor nativo como fluxo de importação, sem referência à gaveta.
- **10.3** Registrar em `docs/_canonico/08-DECISOES.md` a decisão de 31/07/2026 (tirar a gaveta) com o motivo.
  **Critério:** a decisão aparece no doc, com data e motivo. (A decisão da etapa 13 é registrada separadamente
  em 13.5, quando a etapa 13 rodar.)
- **Se falhar:** etapa de doc não quebra software — não há parada segura a acionar. O risco real é **doc
  mentindo**: descrever função que não existe mais ou fluxo que mudou. Se surgir dúvida sobre o que ficou de
  fato no código, conferir por grep no código, não pela memória da sessão. Aplicar a regra "varra os irmãos":
  o mesmo nome removido pode aparecer em outros docs além dos 3 listados — grep no repo inteiro antes de dar
  por encerrado.
- **Verificar antes de avançar para a etapa 11:** `grep -rn` pelos nomes das funções removidas nas etapas 2, 3
  e 7 (não a 13, ainda pendente) em `docs/_canonico/` retorna zero linhas. — *pequeno*

### 11 — Medição final
- **11.1** Rodar `tools/bench_pasta_grande.py --n 2000 --startup --json _sessao/bench/depois.json --comparar
  _sessao/bench/antes-completo.json`. **Critério:** o arquivo `_sessao/bench/depois.json` existe e o comparativo
  é impresso sem erro.
- **11.2** Registrar o ganho medido no `HANDOFF.md`. **Critério:** `HANDOFF.md` contém os números antes/depois
  das metas da etapa (abrir/importar 200 ≤300 ms, CPU em repouso ~0%, clique <16 ms, JSON <20 KB).
- **Se falhar (alguma meta não bateu):** **não maquiar o número e não sair otimizando por conta própria.**
  Registrar o valor real, apontar qual etapa era responsável por aquela meta, e levar ao Mestre a decisão de
  investir mais ou aceitar. Se algum cenário ficou **pior** que o baseline, isso é regressão: identificar a
  etapa culpada pelo histórico de medições intermediárias (por isso o plano manda medir depois da 5 e da 6b) e
  reverter só ela.
- **Verificar antes de avançar para a etapa 12:** tabela antes/depois completa no `HANDOFF.md`, sem cenário
  faltando e sem número pior que o baseline não explicado. — *pequeno*

### 12 — Partida enxuta (condicionada ao número de `--startup`, etapa 1.1.7)
> O número de referência para 12.3 está registrado em `_sessao/AUDITORIA-DESEMPENHO.md` (seção C, escrita em
> 1.1.11) e em `_sessao/bench/antes-completo.json` (cenário de `medir_partida()`/tamanho do
> `codemirror.bundle.js`) — consultar esses 2 arquivos, não remedir do zero.
- **12.1** Editar `beta_guard.py:86-89` (`record_run:157`) para não reescrever `flownc_meta.json` quando o
  conteúdo não mudou. **Critério:** chamar `record_run()` 2× seguidas sem mudança de estado gera 1 `fsync`, não
  2 (medido por contagem de I/O num teste).
- **12.2** Cortar `ensure_machine_store_initialized()` de 2 chamadas no boot (`web_bridge.py:77` e `:171`→`:172`)
  para 1. **Critério:** `grep -n "ensure_machine_store_initialized"` em `web_bridge.py` retorna 1 chamada, não 2.
- **12.3** Se a medição de 1.1.7 mostrar custo relevante do `codemirror.bundle.js` (384 KB), fazer lazy-load em
  vez de `document.write` incondicional no `<head>` (`01-...html:1197-1205`). Se o custo não for relevante,
  pular este sub-passo e registrar a decisão. **Critério:** ou o bundle carrega só quando o Editor 2D abre
  (medido por network trace), ou há uma linha no plano/HANDOFF justificando por que não valeu a pena.
- **Se falhar:** 12.1 mexe no `beta_guard`, que **controla o acesso ao beta** — se a lógica de "não reescrever"
  errar, o app pode contar execuções errado ou travar o usuário fora do produto. Teste obrigatório antes de
  aceitar: abrir o app 3× seguidas e confirmar que a contagem de execuções sobe corretamente. Na dúvida,
  **não mexer** — o ganho é de milissegundos no boot e o risco é bloquear cliente. 12.3 é o mais arriscado
  visualmente (lazy-load pode fazer o Editor 2D abrir sem realce de sintaxe na 1ª vez): se acontecer, reverter
  para o carregamento eager — 384 KB local não justifica bug visível.
- **Verificar antes de avançar para a etapa 13:** abrir o app 3× seguidas sem erro, com o beta_guard contando
  certo; se 12.3 foi aplicado, abrir o Editor 2D e confirmar realce de sintaxe funcionando na primeira
  abertura. — *pequeno*

### 13 — Só "substituir" (decisão do Mestre, 01/08/2026) **[CRÍTICO]**
> Não é otimização: é **remoção de funcionalidade do produto**. Reverter depois custa muito mais que reverter
> código (usuário que usava "renomear" perde a função; docs, vídeo e copy passam a descrever algo inexistente).
> Confirmar a decisão com o Mestre uma última vez antes do primeiro `git rm` — só esta etapa exige isso.
> **13.2 toca o contrato visual — regra da etapa 6 vale aqui também:** cópia de trabalho primeiro
> (`docs/PLANEJAMENTO/DESEMPENHO-PASTA-GRANDE-2026-08-01/`), aprovação do Mestre, só depois o `01`
> oficial. Não editar `01-PAINEL-CONTRATO-VISUAL.html` direto.
- **13.1** Rodar `grep -rn "remover\|renomear\|inserir"` restrito ao caminho de edição (`web_bridge.py`,
  `lote_scan.py`, `01-PAINEL-CONTRATO-VISUAL.html`) e listar todas as ocorrências antes de apagar (regra "varra
  os irmãos" do `CLAUDE.md`). **Critério:** lista de ocorrências escrita (comentário no PR ou arquivo temporário
  em `_sessao/`) antes do próximo sub-passo começar.
- **13.2** Remover do contrato visual os controles e tipos de edição "remover", "renomear", "inserir" do
  formulário de criar/editar, mantendo só "substituir". **Critério:** abrir o formulário de criar edição no
  app mostra só a opção "substituir".
- **13.3** Remover de `flownc/ui/web_bridge.py` e `flownc/ui/lote_scan.py` os tipos de edit `remover`,
  `renomear`, `inserir` (incluindo `track_renomeacoes`, que só existia para renomear). **Critério:** `grep`
  pelos 3 tipos de edit nos 2 arquivos não retorna nenhuma linha; `track_renomeacoes` não existe mais.
- **13.4** Remover os testes que cobrem os 3 tipos removidos. **Critério:** `pytest flownc/tests/` passa sem
  nenhum teste órfão apontando para tipo de edit inexistente.
- **13.5** Registrar em `docs/_canonico/08-DECISOES.md` a decisão de 01/08/2026 (só "substituir", remover as
  ações remover/renomear/inserir) com o motivo, e editar `docs/_canonico/12-FUNCOES-DO-SISTEMA.md` para
  remover qualquer menção a remover/renomear/inserir como ações disponíveis (a etapa 10 já sincronizou os 2
  docs para as etapas 2/3/7, mas roda antes desta — a parte referente à etapa 13 só pode ser feita agora).
  **Critério:** os 2 docs não mencionam mais remover/renomear/inserir como ações disponíveis; a decisão de
  01/08/2026 aparece em `08-DECISOES.md` com data e motivo.
- **13.6** Rodar `pytest`, `ruff check`, `mypy` nos arquivos tocados. **Critério:** os 3 comandos terminam sem
  erro.
- **Se falhar:** o risco não é técnico, é de escopo — o grep de 13.1 pega palavras comuns em português
  ("remover", "inserir") que aparecem em contexto **não relacionado** a tipo de edição (comentário, label de
  outro botão, mensagem de erro). Apagar por busca cega quebra coisa alheia. Regra: só remover ocorrência que
  o grep provar ser tipo de edit; na dúvida, deixar e anotar. Se edições **antigas já salvas** usarem os tipos
  removidos, o app precisa abri-las sem quebrar — se não houver tratamento, parar e levar ao Mestre (é decisão
  de produto: migrar, ignorar ou avisar). Reverter é `git checkout --` nos arquivos + restaurar os testes.
- **Verificar no fim da etapa [CRÍTICO — gate do Mestre]:** criar edição no app mostra só "substituir";
  criar → conferir → publicar funciona ponta a ponta com arquivos reais; `pytest`+`ruff`+`mypy` verdes; e
  `grep` confirmando que docs (`12-FUNCOES-DO-SISTEMA.md`) não prometem mais as ações removidas. Reportar ao
  Mestre com o resultado do fluxo ponta a ponta antes de fechar o plano. — *intermediário*

**Ordem:** ~~1~~ → 1.1 → 2 → 3 → 4 → 5 → **medir** → 6 → 6b → **medir** → 7 → 8 → 9 → 10 → 11 → 12 → 13.
As etapas 2–5 matam o travamento da listagem; 6 e 6b são o seguro para quem importa tudo de uma vez — 6 protege
o desenho da tela, 6b protege a leitura de disco. Reavaliar o número de 6b depois de medir 2–5: parte dos 37,5 s
pode ser o monitor disputando disco com a leitura. 12 e 13 vão no fim porque dependem da bancada `--startup`
(1.1) e são independentes do caminho quente de importação/edição, respectivamente.

---

## Arquivos que mudam

- `flownc/ui/web_bridge.py` — remoções (2), `addPrograms` (4), `_scan_lote` em paralelo + aquecer cache (6b),
  cortes (7), caches (8), micro (9)
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — remover a gaveta (3), virtualizar `renderFiles` (6), cortes (7).
  **É a UI real** — mexer aqui é a correção, não desvio de contrato; o resto da tela sai pixel-idêntico
- `flownc/core/folder_monitor.py` + `flownc/core/cnc_files.py` (**novo**) — monitor enxuto (5)
- `flownc/core/file_handler.py` — teto do cache (8) · `flownc/ui/lote_scan.py` — micro (9)
- `flownc/tests/` — remover testes órfãos da gaveta, dos cortes e dos tipos de edição removidos (13)
- `docs/_canonico/12-FUNCOES-DO-SISTEMA.md`, `02-CONTEXTO-FLOWNC.md`, `08-DECISOES.md` (10, 13)
- `tools/bench_pasta_grande.py` — estendida na etapa 1.1, reusada nas etapas 1 e 11
- `flownc/core/beta_guard.py`, `flownc/ui/web_bridge.py` (boot) — partida enxuta (12)
- `flownc/core/beta_guard.py` — `VERSION` +1 no patch a cada commit que toque `flownc/` ou o contrato (regra
  vinculante do `CLAUDE.md`; `tools/verificar_projeto.py` bloqueia o build se não subir)

## Reaproveitar (já existe, não reinventar)

- **`addPrograms` (`web_bridge.py:298`)** — o seletor nativo já implementado e testado; é a base de tudo.
- `_paintEditorWindow` (`01-...html:4690`) — janela virtual já validada no Editor 2D.
- `loadingFolder` + overlay (`web_bridge.py:253`, `01-...html:2092`) — reaproveitar na importação grande.
- `selectPrograms` (`:455`), `_texto_cacheado` (`:1226`), `_escopos_das_edicoes` (`:1215`) — otimizações de
  2026-07-13, mantidas como estão.

## Verificação

1. **Bancada** (`flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py`) antes e depois das etapas que
   mexem no caminho quente; números lado a lado no reporte de cada etapa.
2. **Verdes obrigatórios** a cada loop: `ruff check`, `pytest`, `mypy` nos arquivos tocados.
3. **Fidelidade visual** (`PROTOCOLO-DE-REVISAO-VISUAL.md`): app × contrato nas áreas tocadas — o estado vazio e
   a lista da área têm de ficar idênticos em altura de linha, espaçamento, scroll e seleção.
4. **Teste manual com pasta real de 2.000**: abrir o seletor, buscar por nome, marcar 50, adicionar, criar
   edição, Conferir → Publicar; depois deixar o app parado 2 min olhando a CPU no Gerenciador de Tarefas.
5. **Regressão do monitor**: editar/apagar por fora do app um arquivo **que está na área** e confirmar que a
   linha atualiza sozinha (é o que o polling de 2 s garantia).
6. Fechamento: `tools/verificar_projeto.py` e, se o Mestre pedir, build pelo `PROTOCOLO-DE-BUILD-EXE.md`.

## Riscos

- **Etapa 5** é a única que pode regredir comportamento: trocar polling total por watcher + poll da área depende
  do `QFileSystemWatcher`, que em **pasta de rede** às vezes não avisa. Mitigação: manter um poll de segurança
  lento (30 s) só sobre os arquivos da área — que é barato.
- **Etapa 3** remove uma tela inteira do contrato protegido. Mitigação: nada de CSS novo; só remoção + o estado
  vazio apontando ao seletor nativo.
- **VIDEO-01 fica desatualizado** na cena 1 até ser refeito (ver Custos honestos #1).
- **Etapa 6b não pode virar refatoração assíncrona.** O ganho vem de ler em paralelo e aquecer o cache, não de
  mudar a assinatura de `createEdit`/`runCheck`/`publish` — o `PROTOCOLO-DE-DESEMPENHO.md:69` já registra que
  esse caminho quebra a suíte por ganho pequeno. Se o paralelismo não bater a meta, reportar e decidir com o
  Mestre, não escalar sozinho.
