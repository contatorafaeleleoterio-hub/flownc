# RELATÓRIO DE AUDITORIA — FlowNC

Data: 2026-07-05 · Escopo: `flownc/` (app real). Somente leitura — nada foi alterado.

**Baseline (Fase 0):** 255 testes pytest verdes · `ruff check .` limpo · `mypy` (strict, só `core/`) com 7 erros pré-existentes em `models_store.py`/`machine_store.py`/`beta_guard.py` · sem CI configurado · porteiro `tools/verificar_projeto.py` só acusa `.exe` desatualizado (não relacionado).

**Achado de maior impacto imediato** está na seção 4 (123MB de build antigo versionado por engano em `flownc/_arquivado_build_antigo_2026-06-15/`).

---

## 1. Código morto e duplicação

```
[CÓDIGO MORTO] FileRow: 3 métodos + 1 property sem nenhum consumidor
Arquivo(s): flownc/ui/components/file_row.py:235-250 (set_strikeout, set_action_text, set_action_tooltip, action_button)
Evidência: grep de cada símbolo no projeto inteiro (flownc/, docs/, *.spec) só retorna a própria definição — zero chamadas em screens/, main_window.py, tests/test_ui_smoke.py.
Risco de remover/alterar: baixo
Ação proposta: remover, ou confirmar com o Mestre se é API preparada para feature futura (ex.: card de programa "excluído") antes de apagar.
```

```
[CÓDIGO MORTO] web_bridge.ping() — @Slot nunca chamado por ninguém
Arquivo(s): flownc/ui/web_bridge.py:157-159
Evidência: grep "\bping\(" no projeto inteiro (HTML contrato, JS, Python, testes) só retorna a própria definição. Parece um health-check de debug esquecido.
Risco de remover/alterar: baixo
Ação proposta: remover.
```

```
[CÓDIGO MORTO] web_bridge.undoLastSave() — stub sem nenhum caller
Arquivo(s): flownc/ui/web_bridge.py:753-756
Evidência: corpo sempre retorna erro fixo ("Desfazer ainda nao esta disponivel neste fluxo"); grep "undoLastSave" no projeto inteiro só retorna a definição — nenhum botão/fluxo da UI o aciona (o "Desfazer" real do snackbar usa removeEdit/clearEdits, não este slot).
Risco de remover/alterar: baixo
Ação proposta: remover o slot morto, ou implementar de verdade se "desfazer publicação" for um requisito ainda pendente.
```

```
[SUSPEITA — checagem manual] web_bridge.listMachines() — só usado em teste, nunca pela UI real
Arquivo(s): flownc/ui/web_bridge.py:305-308
Evidência: grep "listMachines(" só aparece na definição e em flownc/tests/test_web_bridge_machine.py:51. A UI real (contrato HTML) obtém a lista de máquinas via getState()/getStartupState() (campo "machines" do payload), nunca chama listMachines diretamente.
Risco de remover/alterar: baixo
Ação proposta: manter (é coberto por teste e barato de manter) ou remover teste+slot juntos se confirmado 100% redundante com getState().
```

```
[DUPLICAÇÃO] _repolish(widget) reimplementada identicamente em 7 arquivos
Arquivo(s): flownc/ui/components/rail.py:66-70, program_list_v4.py:47-50, file_row.py:47-50, compositor_v4.py:89-92, flownc/ui/screens/lote_screen.py:47, verificacao_screen.py:27, flownc/ui/modals/conferencia_modal.py:351
Evidência: grep "def _repolish" retorna 7 definições byte-a-byte iguais (`style.unpolish(w); style.polish(w)`), nenhuma reaproveitando as outras.
Risco de remover/alterar: baixo
Ação proposta: mover para um helper único (ex.: ui/qt_utils.py) se/quando a UI Qt legada for tocada de novo; não é urgente.
```

```
[DUPLICAÇÃO] Formatação de tamanho/data de arquivo divergente entre fallback Qt e produção
Arquivo(s): flownc/ui/components/file_row.py:53-70 (_fmt_size, _fmt_mtime) vs flownc/ui/web_bridge.py:93-103 (_fmt_size, _fmt_mod)
Evidência: mesma responsabilidade, formatos de saída diferentes (fallback usa ponto decimal e data completa; produção usa vírgula BR e data curta). O fallback nunca foi atualizado depois que a Web UI virou padrão.
Risco de remover/alterar: baixo (fallback não é visto pelo usuário final por padrão)
Ação proposta: nenhuma ação obrigatória agora — resolve-se quando o fallback for removido no Gate 7.
```

```
[DUPLICAÇÃO] gera_brand.py e gera_logo_assets.py fazem a mesma tarefa (extrair logo/gerar ícone) com algoritmos e destinos diferentes
Arquivo(s): flownc/tools/gera_brand.py:42-157 (grava em assets/brand/) vs flownc/tools/gera_logo_assets.py:19-56 (grava em assets/logo/)
Evidência: top_bar.py:54 consome assets/brand/logo_flownc.png (saída do 1º); main.py:182 consome assets/logo/flownc.ico (saída do 2º, via gera_splash.py). Duas fontes de verdade para a mesma logo, resultados possivelmente divergentes se a imagem-fonte mudar e só um script for reexecutado.
Risco de remover/alterar: médio (pastas de destino diferentes, consumidas por partes diferentes do app — não são intercambiáveis sem checar qual é vigente)
Ação proposta: não mexer sem confirmar com o Mestre qual pasta é a atual; documentar a divisão de responsabilidade.
```

```
[ARQUIVO ÓRFÃO / OBSOLETO] flownc/tools/visual_check.py referencia caminhos que não existem mais
Arquivo(s): flownc/tools/visual_check.py:29 (BASELINE_DIR), :114 (caminho de saída)
Evidência: aponta para `openspec/changes/usar-html-contrato-como-ui-real/`, pasta que não existe mais (foi arquivada). Docs vivos já declaram isso obsoleto: docs/PLANEJAMENTO/REDESIGN-GERAL/00-VISAO-GERAL.md:4 e PLANO-04-MELHORIAS-PAINEL.md:124/156 dizem explicitamente "não existe script visual_check.py — a checagem é pelo protocolo" (docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md, que é o processo vigente).
Risco de remover/alterar: nenhum para uso corrente (já substituído)
Ação proposta: mover para _descarte/ ou _arquivo/ via protocolo de limpeza (não apagar sem aprovação, conforme regra do projeto).
```

```
[SUSPEITA — decisão do Mestre] CRUD completo de presets sem nenhum ponto de entrada na UI
Arquivo(s): flownc/core/preset_store.py:246-303 (create_preset, duplicate_preset, rename_preset, delete_preset)
Evidência: usado só em flownc/tests/test_preset_crud.py; nenhuma ocorrência em web_bridge.py, main_window.py, screens/* ou cli.py. Pode estar ligado ao plano futuro de "Seletor de Máquina" (ver MEMORY.md).
Risco de remover/alterar: alto (é uma feature de negócio inteira, só sem tela que a exponha)
Ação proposta: não remover — perguntar ao Mestre se é funcionalidade pendente de exposição na UI antes de qualquer ação.
```

```
[SUSPEITA — decisão do Mestre] rename_file.renomear_arquivo() (unitário) sem consumidor de produção
Arquivo(s): flownc/core/rename_file.py:60-101
Evidência: só usado em flownc/tests/test_rename_file.py; produção usa exclusivamente renomear_em_duas_fases (lote), que reimplementa a validação internamente sem chamar esta função.
Risco de remover/alterar: baixo, mas é a função "canônica" documentada no design original (openspec arquivado) — pode ser API de conveniência mantida de propósito.
Ação proposta: confirmar com o Mestre se ainda há plano de renomeação individual (fora do lote) antes de remover.
```

```
[SUSPEITA — decisão do Mestre] settings_store.save_settings() sem caminho de escrita na aplicação real
Arquivo(s): flownc/core/settings_store.py:64-81
Evidência: só chamado em flownc/tests/test_settings_store.py. main_window.py só usa load_settings (leitura). A gravação de configuração no app real parece passar por core/config_store.py (schema diferente, "troca nomeada").
Risco de remover/alterar: médio
Ação proposta: confirmar se settings_store é legado sendo substituído por config_store; se sim, é candidato a deprecar junto com seu teste.
```

```
[SUSPEITA — decisão do Mestre] flownc/cli.py inteiro sem chamador automatizado encontrado
Arquivo(s): flownc/cli.py:1-156
Evidência: nenhuma entrada em pyproject.toml ([project.scripts] não existe), FlowNC.spec, build_exe.ps1 ou docs/operacional/*.md vigentes. É um "protótipo executável" (docstring própria) anterior à GUI atual, mas usa módulos de core/ ainda em produção.
Risco de remover/alterar: médio (pode ser usado manualmente pelo Mestre sem deixar rastro em grep)
Ação proposta: perguntar ao Mestre se ainda usa o CLI para processamento em lote fora da GUI antes de cogitar remoção.
```

**Cobertura negativa relevante (checado, sem achado):** os 11 módulos `core/batch.py, beta_guard.py, conference.py, config_store.py, file_handler.py, history_store.py, inplace_save.py, json_store.py, library_store.py, machine_store.py, matcher.py` têm 100% dos símbolos públicos com uso real confirmado (produção e/ou testes) — nenhum código morto. Os 8 arquivos de `ui/components/` e os 5 `ui/screens/` + 2 `ui/modals/` estão todos importados por `main_window.py` e/ou testes — nenhum arquivo órfão (o fallback Qt inteiro segue vivo até o Gate 7).

---

## 2. Remendos e inconsistências arquiteturais

```
[ARQUITETURA] Três motores paralelos de aplicação/conflito de edição
Arquivo(s): core/replacement_plan.py:47-100 (usado só por cli.py/testes) vs ui/lote_scan.py:108-271 (motor real de produção, chamado por web_bridge.py) vs ui/components/program_list_v4.py:391-418 (3ª reimplementação, só na UI Qt legada)
Evidência: core/replacement_plan.py resolve sobreposição de bytes entre regras com prioridade/Suppression; ui/lote_scan.py (caminho real usado pela Web UI) aplica edições em cadeia sem esse conceito de prioridade; program_list_v4.py detecta conflito só por duplicidade de nome/origem, sem checar sobreposição de bytes nem disco. As três podem divergir no mesmo cenário.
Risco de remover/alterar: alto (é o núcleo da regra "o que o cliente vê antes de gravar")
Ação proposta: decidir qual é a fonte de verdade (aparentemente ui/lote_scan.py, caminho de produção) e consolidar; ao aposentar a UI Qt legada, não recriar uma 4ª versão — reaproveitar o motor real.
```

```
[ARQUITETURA] Lógica de negócio pura hospedada em ui/ em vez de core/
Arquivo(s): flownc/ui/lote_scan.py (272 linhas inteiras)
Evidência: a própria docstring do arquivo diz "Funções puras sobre texto (testáveis sem GUI nem disco)" — por definição deveria estar em core/. É o motor real da Conferência/Publicação (chamado por web_bridge.py).
Risco de remover/alterar: médio (módulo puro, mecânico de mover, mas referenciado por web_bridge.py, main_window.py, config_store.py, compositor_v4.py)
Ação proposta: mover para core/lote_scan.py num refactor dedicado (fora do escopo desta auditoria).
```

```
[ARQUITETURA] Tratamento de erro divergente entre stores JSON para a mesma falha (arquivo ausente/corrompido)
Arquivo(s): core/library_store.py:28-35, preset_store.py:125-129, settings_store.py:41-49, history_store.py:27-53, models_store.py:11-21, config_store.py:143-152, machine_store.py:117-127
Evidência: preset_store/config_store sempre levantam exceção de domínio; settings_store/history_store/models_store sempre degradam silenciosamente para vazio/default; machine_store faz as DUAS coisas para o MESMO arquivo (index.json) dependendo da função chamada — list_machines() engole erro e devolve 5 máquinas fictícias, enquanto set_active_machine_id/set_machine_command/create_machine levantam MachineError para o mesmo índice corrompido.
Risco de remover/alterar: médio
Ação proposta: padronizar uma política (ex.: schema malformado sempre reportável; ausência de arquivo pode ser silenciosa) e alinhar os 7 stores — ou ao menos documentar a divergência como intencional.
```

```
[ARQUITETURA] machine_store.py e beta_guard.py reimplementam escrita atômica em vez de usar json_store
Arquivo(s): core/machine_store.py:305-309 (_write_index_atomic), core/beta_guard.py:69-85 (_write_meta)
Evidência: os outros 6 stores (preset, library, settings, config, history, models) usam core.json_store.write_json_atomic/read_json; estes dois reimplementam manualmente o mesmo padrão tmp+fsync+os.replace, e machine_store.py também nunca usa read_json (usa json.load cru em 4 lugares, repetindo o try/except que read_json já encapsula).
Risco de remover/alterar: baixo (refatoração de forma, não de comportamento)
Ação proposta: fazer os dois módulos usarem core.json_store como os demais 6 stores.
```

```
[ARQUITETURA] _ponto_insercao (posição de inserção de bloco) triplicado com clamp inconsistente
Arquivo(s): ui/lote_scan.py:119-127, ui/components/compositor_v4.py:966-974, ui/editor_panel.py:52-65
Evidência: mesma regra central (find_spans → i+1), mas o clamp inferior varia entre `min(max(0, linha), len)` (lote_scan/compositor_v4) e `min(max(1, linha), len)` (editor_panel) — pista de que podem divergir num edge case (linha=0).
Risco de remover/alterar: baixo/médio (comportamento hoje idêntico na prática, mas 3 lugares para lembrar de manter sincronizados)
Ação proposta: consolidar numa função única em core/ (ex.: core/insertion.py) usada pelos 3 call-sites.
```

```
[ARQUITETURA] Lista de nomes reservados do Windows + regex de nome seguro duplicadas em 4 módulos
Arquivo(s): core/rename_file.py:26 (CARACTERES_INVALIDOS), core/preset_store.py:34-38, core/machine_store.py:28-32, core/config_store.py:33-37 (todos _WINDOWS_RESERVED + _SAFE_NAME_RE idênticos)
Evidência: o mesmo conjunto literal {"CON","PRN","AUX","NUL","COM1".."COM9","LPT1".."LPT9"} está copiado em 4 arquivos.
Risco de remover/alterar: baixo
Ação proposta: extrair para core/name_validation.py compartilhado.
```

```
[ARQUITETURA] Editor 2D (HTML/JS) usa regex sem boundary CNC, divergindo de core/matcher.py
Arquivo(s): docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:3129-3141 (doFind/doReplace)
Evidência: escapa a regex manualmente (`replace(/[.*+?^${}()|[\]\\]/g,'\$&')`) sem o boundary `(?<![A-Z])...(?![0-9.])` que core.matcher.build_pattern aplica em todo o resto do app. Buscar "M8" no Editor 2D também conta dentro de "M80"/"M801" — diferente do resto do sistema. web_bridge.py não expõe um slot para find/replace do editor; a lógica roda 100% no JS.
Risco de remover/alterar: médio (visível ao operador — contagem/substituição enganosa — mas não corrompe dado, pois a gravação final é sempre o buffer literal editado)
Severidade: média
Ação proposta: expor find/replace do Editor 2D via bridge chamando core.matcher.find_spans, ou documentar explicitamente que o Editor 2D é "texto livre" sem boundary CNC (hoje não há nenhuma indicação disso na UI).
```

---

## 3. Performance

```
[PERFORMANCE] publish() faz I/O síncrono de disco dentro de um @Slot, sem thread separada
Arquivo(s): flownc/ui/web_bridge.py:643-694
Evidência: @Slot do QWebChannel roda no thread principal (GUI) da QWebEngineView. publish() faz um loop síncrono lendo (read_file) e gravando (salvar_no_lugar, que inclui fsync) cada programa do lote, sem QThread/worker nem chunking/yield ao event loop. Para um lote de dezenas/centenas de arquivos CNC (escala real do app), a interface trava por completo durante toda a publicação, sem barra de progresso possível.
Risco de remover/alterar: baixo (mudança é aditiva: mover para worker thread)
Ação proposta: mover a gravação em lote para QThread/worker com progresso incremental, mantendo a escrita atômica atual.
```

```
[PERFORMANCE] runCheck()/_scan_lote() têm o mesmo padrão de I/O síncrono bloqueante
Arquivo(s): flownc/ui/web_bridge.py:625-641 (runCheck), :792-812 (_scan_lote)
Evidência: _scan_lote lê (read_file) cada programa no escopo de alguma edição, de forma síncrona, toda vez que o operador clica "Conferir". Mitigado parcialmente pelo cache de leitura em file_handler.py (evita reler o mesmo arquivo repetidamente), mas a primeira leitura de um lote grande ainda trava a UI.
Risco de remover/alterar: baixo
Ação proposta: mesma recomendação de publish() — mover para worker thread se o volume de arquivos justificar.
```

```
[PERFORMANCE] renderFiles()/renderImporter() reconstroem o DOM inteiro a cada tecla digitada, sem debounce
Arquivo(s): docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1583 (oninput="renderFiles()"), :1774 (oninput="renderImporter()"), :2660-2666 (container.innerHTML=''; loop createElement sobre TODO o array files)
Evidência: cada tecla digitada na busca dispara `container.innerHTML=''` seguido de recriação de elemento DOM para cada arquivo do array completo (não só os visíveis), sem debounce. Para uma pasta com centenas de programas (escala real do app), cada tecla força um reflow completo da lista.
Risco de remover/alterar: baixo (mudança aditiva: debounce ~150-250ms)
Ação proposta: adicionar debounce ao oninput e/ou evitar recriar linhas que não mudaram de visibilidade.
```

---

## 4. Tamanho e dependências

```
[TAMANHO — CRÍTICO] 123MB de build antigo do PyInstaller versionados no Git por engano
Arquivo(s): flownc/_arquivado_build_antigo_2026-06-15/ (192 arquivos rastreados: FlowNC.exe, DLLs do PySide6/Qt6, .pkg, .toc etc.)
Evidência: `git ls-files` confirma os 192 arquivos rastreados; `.gitignore` só exclui `flownc/build/` e `flownc/dist/` (nomes exatos) — esta pasta tem nome diferente e por isso escapou da regra. Nenhum doc (`grep` em *.md) referencia essa pasta; último commit que a tocou foi 27/06/2026. Não é usada por nenhum processo do projeto (build atual usa `flownc/dist/FlowNC/`, conforme PROTOCOLO-DE-BUILD-EXE.md).
Risco de remover/alterar: baixo para o conteúdo em si (não é consumido por nada), porém a remoção do HISTÓRICO do Git (não só do working tree) é operação mais delicada (reescreveria histórico) — separar em duas ações.
Ação proposta: (1) mover/apagar a pasta do working tree via `git rm -r` (libera 123MB do checkout atual imediatamente); (2) se quiser recuperar o espaço também no histórico do repositório, isso exigiria reescrita de histórico (`git filter-repo` ou similar) — ação mais invasiva, discutir separadamente com o Mestre antes de fazer.
```

```
[SEM ACHADO] Fontes IBM Plex Sans/Mono (1MB, 6 arquivos .ttf)
Evidência: os 6 @font-face do contrato HTML (linhas 8-13) referenciam exatamente os 6 pesos existentes em flownc/assets/fonts/ — 1:1, sem arquivo sobrando.
Ação proposta: nenhuma.
```

```
[SEM ACHADO] Dependências declaradas (pyproject.toml / requirements.lock)
Evidência: pyproject.toml declara dependencies=[] (nenhuma em runtime fora do stdlib); gui=[PySide6], dev=[pytest,ruff,mypy], build=[pyinstaller]. Todo o restante do requirements.lock (altgraph, colorama, pefile, pywin32-ctypes, setuptools, shiboken6 etc.) é dependência transitiva do PyInstaller/PySide6, não algo adicionado à toa. Nenhuma duplicação de propósito encontrada (não há duas libs fazendo a mesma coisa).
Ação proposta: nenhuma.
```

```
[SEM ACHADO] Bundle do CodeMirror (assets/js/codemirror.bundle.js, 384KB)
Evidência: é um bundle minificado (estilo esbuild) de CodeMirror 6; não há chamadas literais a `CodeMirror.defineMode(...)` (API do CM5) para comparar módulos de linguagem incluídos vs. usados — a arquitetura do CM6 não expõe essa informação de forma inspecionável no bundle minificado sem a config de build original (não versionada no repo). Não foi possível produzir evidência concreta de módulos não usados sem especular.
Ação proposta: nenhuma agora (não há evidência suficiente); se o Mestre tiver acesso ao script de build do bundle, vale conferir lá quais idiomas/extensões do CM6 estão incluídos.
```

---

## 5. Riscos identificados (bugs reais, não estilo)

```
[RISCO] Cache global de leitura (_read_cache) sem invalidação por edição externa concorrente
Arquivo(s): flownc/core/file_handler.py:38-100
Evidência: dict module-level, chaveado por Path + st_mtime (resolução de ~1s no Windows). invalidate_file_cache só é chamado dentro da própria escrita do FlowNC (_write_bytes_atomic) — uma edição externa ao arquivo (outro editor, CAM, cópia de rede) dentro da mesma janela de mtime não invalida o cache. O app roda single-thread hoje, o que reduz o risco prático, mas nada documenta essa garantia.
Risco de remover/alterar: baixo (é aditivo; não quebra nada reduzir a janela)
Severidade: média
Ação proposta: documentar por que é seguro hoje (single-thread) e/ou considerar granularidade st_mtime_ns; opcionalmente ignorar cache explicitamente no fluxo de publish().
```

```
[RISCO] publish() não revalida se o arquivo mudou desde o último runCheck()
Arquivo(s): flownc/ui/web_bridge.py:625-694
Evidência: não há trava nem comparação de mtime/hash entre o clique em "Conferir" (runCheck) e o clique em "Executar" (publish) — se o conteúdo mudar nesse intervalo (edição externa, ou o próprio operador usando o Editor 2D e voltando sem re-conferir), a Conferência mostrada ao operador pode não bater com o que é de fato gravado.
Risco de remover/alterar: baixo (checagem é aditiva)
Severidade: média (app cujo propósito central é reescrever G-code de máquinas de produção)
Ação proposta: comparar mtime/hash capturado no runCheck com o momento do publish; se divergir, forçar nova conferência antes de publicar.
```

```
[RISCO] except Exception: pass engolindo falha ao gravar histórico de publicação (UI Qt legada)
Arquivo(s): flownc/ui/main_window.py:220-226 (_registrar_historico)
Evidência: após publicar de verdade (gravação real em disco), se save_history falhar, o erro desaparece sem log nem aviso ao operador — contrário ao padrão do resto do projeto ("falha nunca silenciada", citado em inplace_save.py/file_handler.py).
Risco de remover/alterar: baixo (só UI legada/fallback)
Severidade: baixa-média (não corrompe o programa CNC gravado, só perde o registro de auditoria)
Ação proposta: logar a exceção em vez de silenciar; baixa prioridade dado que este código está marcado para remoção no Gate 7.
```

```
[RISCO] apply_edits não valida a própria promessa de "sem sobreposição"
Arquivo(s): flownc/core/replacer.py:11-15
Evidência: docstring diz "'edits' nao pode se sobrepor", mas a função não checa isso — se algum chamador futuro passar edits sobrepostos, o resultado é uma composição de string silenciosamente incorreta. Hoje protegido na prática pelo único caller confiável (build_plan, que já resolve sobreposição antes).
Risco de remover/alterar: baixo
Severidade: baixa
Ação proposta: adicionar validação/assert leve, ou um teste que documente o comportamento indefinido se o invariante for quebrado.
```

```
[OBSERVAÇÃO — não é bug] Fallback de encoding (utf-8 → cp1252 → latin-1, "latin-1 nunca falha")
Arquivo(s): flownc/core/file_handler.py:87-100
Evidência: comportamento documentado no PRD (seção 9.1) para suportar encodings legados Fanuc sem BOM — decisão de produto, não defeito de código.
Ação proposta: nenhuma; citado só para registro por tocar gravação de arquivo do cliente.
```

---

## Resumo executivo

- **0 achados de severidade crítica/alta em módulos que gravam disco** (`inplace_save.py`, `rename_file.py`, `file_handler.py` estão bem escritos: escrita atômica + conferência SHA-256 + validação pré-escrita).
- **Maior ação de limpeza imediata e de baixo risco:** remover `flownc/_arquivado_build_antigo_2026-06-15/` do working tree (123MB, não referenciado em lugar nenhum).
- **Maior débito arquitetural:** três motores paralelos de aplicação/conflito de edição (core/replacement_plan.py, ui/lote_scan.py, ui/components/program_list_v4.py) — consolidar em torno do motor real de produção (`ui/lote_scan.py`, que deveria morar em `core/`).
- **Maior risco funcional (severidade média, não crítica):** ausência de revalidação entre "Conferir" e "Publicar", e cache de leitura sem invalidação por edição externa — ambos em cenários de borda (concorrência com editor/CAM externo), não no caminho feliz normal.
- **5 itens exigem decisão do Mestre antes de qualquer remoção** (CRUD de presets, renomear_arquivo unitário, settings_store.save_settings, cli.py, gera_brand.py vs gera_logo_assets.py) — todos marcados "SUSPEITA", não "código morto confirmado".

Aguardando aprovação para a **Fase 2** (plano de execução ITEM-01, ITEM-02, ... do menor para o maior risco).
