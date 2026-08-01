# Plano — Revisar e completar PLANO-DESEMPENHO-PASTA-GRANDE.md

## Contexto
A auditoria cética (`docs/planos/fila/AUDITORIA-DESEMPENHO-PASTA-GRANDE.md`) achou erros e lacunas no plano de desempenho (`docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md`). A tarefa é aplicar esses achados **dentro do próprio arquivo do plano**, seguindo o `PROTOCOLO-DE-REVISAO-DE-PLANO.md` (Modo A para âncoras `arquivo:linha`, mecânica de etapas do template 3-B: numeração 1..N intocada, item novo só como N.1 ou no fim, verificação numerada igual à etapa). Coleta já feita: 3 leituras, sem escanear o repo. Nenhum código roda.

O Mestre acrescentou uma **decisão de produto nova**: remover as ações de edição **remover, renomear e inserir** — fica só **substituir** (swap). Entra como etapa nova no fim do plano.

## Edições no arquivo do plano (única escrita, exceto FILA.md se citar o item)

### 1. Etapa 6b — Missão 1 #1
- Acrescentar correção (a): `_aplicar_swap` (`ui/lote_scan.py:108-116`) O(k×n)→O(n) via join de partes — barato, independente do ThreadPoolExecutor (é CPU sob GIL, o paralelismo de I/O não ataca).
- Acrescentar (b): testar multi-edição acumulada E=1,2,5,10 antes de fechar a etapa (`_rebuild_derived:1274` é O(N×E) por chamada, sem estado incremental — Missão 1 e item 14 da Missão 2). Se o tempo por chamada crescer com E e furar a meta, reportar ao Mestre (gate, não escalar sozinho).
- Registrar (c): os 37,5s são custo de **cache frio** (1ª chamada pós-importação); chamadas seguintes batem no cache por mtime. Nota também da HIPÓTESE de overhead de `open()` (AV/NTFS) nos ~17,5ms/arquivo não-CPU.
- Nota: como a etapa nova de "só substituir" (ver §6) remove renomear, avaliar se `track_renomeacoes` (etapa 9) ainda existe ao executar 6b/9.

### 2. Etapa 5 — Missão 1 #2
- Resolver 5s vs 30s: fixar **um** número — decisão por boa prática: poll da área a cada **5s** com janela em foco, degradando para **30s** sem foco (isso reconcilia os dois números; a linha de Riscos passa a referenciar o mesmo esquema).
- Reescrever para não prometer "acaba o polling": `folder_monitor.py:142-157` já vigia só o diretório; mudança de **conteúdo** já depende 100% do poll hoje — a etapa **reduz o escopo** do poll (pasta inteira → arquivos da área), não o elimina.
- Rotular "SMB não notifica" como **HIPÓTESE HERDADA** (repetida em 3 docs de planejamento, sem teste/log citado), não fato.
- Acrescentar à etapa e à Verificação 5: teste com **latência simulada** em `stat`/`iterdir` (monkeypatch na bancada, padrão `ContadorDeDisco`), já que simular SMB real é caro.
- Acrescentar: `try/except OSError` no `iterdir()` do poll (`folder_monitor.py:100-121`) — Missão 2 #13, entra aqui porque é o mesmo arquivo/etapa.

### 3. Etapa 3 — Missão 1 #3
- Completar a lista de remoção: `openImporter()` (`01-...html:2595`, 3 pontos de entrada: `:1555`, `:1568`, `:1737`), `pickFolderIntoDrawer()` (`:2613`), `repickFolder()` (`:2626`), variável `rememberedFolder` (`:2022`, populada em todo `render()` via `:2109-2110`), e o branch de auto-abrir a gaveta em `render()` (`:2096-2104`) — sem isso sobra `ReferenceError`.
- Registrar a **regressão do atalho "pasta lembrada sem diálogo"** como decisão explícita a levar ao Mestre antes de executar a etapa: (A, recomendada) perder o atalho — a etapa 4 já abre o diálogo na última pasta, custo de 1 clique a mais; (B) recriar via `addPrograms` sem diálogo. Vai como pergunta no bloco de decisões da etapa, não recontesta a remoção da gaveta.
- Corrigir a lista de testes órfãos para os **5 reais** de `test_web_bridge.py`: `test_pick_folder_popula_gaveta_nao_area:33`, `test_pick_folder_cancelado_nao_altera_estado:65`, `test_import_programs_move_so_os_marcados:78`, `test_quick_access_folders_global_temporario:575`, `test_folder_changed_merges_import_folder_sem_limpar_area:599` (mover a menção da etapa 2 para apontar a lista completa).

### 4. Etapa nova 1.1 — estender a bancada (Fase 2 da auditoria, 10 passos)
Inserir como **1.1**, antes da etapa 2 (Missão 1 #4: sem baseline das frentes novas, a etapa 11 não enxerga regressão em partida/publish/memória). Conteúdo: os 10 passos da Fase 2 da auditoria resumidos por referência (latência simulada + protótipo paralelo, `gerar_pasta` configurável, cenários publish/runCheck, multi-edição E=1..10, arquivo grande, `--startup`, memória via ctypes, `JSON.parse` via Node, baseline `antes-completo.json`, relatório `_sessao/AUDITORIA-DESEMPENHO.md`). Só toca `tools/bench_pasta_grande.py` + `_sessao/`. Verificação 1.1 numerada igual. Atualizar a linha de **Ordem** para `~~1~~ → 1.1 → 2 → …` e a etapa 11 para comparar com `antes-completo.json`.

### 5. Triagem das 14 oportunidades da Missão 2
- **Viram etapa/acréscimo:**
  - #9 (`setMachineCommand` emite `stateChanged` E retorna `getState()`, `web_bridge.py:618-619`) e #12 (`createEdit` faz 3 passadas de JSON, `:716-718`) → acréscimos à **etapa 9** (micro).
  - #6 (duas caches redundantes) → refinar o texto da **etapa 8**: cortar a redundância entre `_text_cache` e `_read_cache`, não só pôr teto.
  - #13 → etapa 5 (já em §2 acima). #14 → etapa 6b (já em §1). #10 e #11 → etapa 1.1 (bancada).
  - #2 (`beta_guard` fsync a cada boot, `beta_guard.py:86-89`) + #3 (`ensure_machine_store_initialized` 2× no boot, `web_bridge.py:77,171`) → **etapa nova no fim (12)** "Partida enxuta", pequena, condicionada ao número da bancada `--startup`.
  - #1 (codemirror 384K eager, `01-...html:1197-1205`) → sub-item condicional da etapa 12: lazy-load só se a medição da 1.1 mostrar custo relevante.
- **Nota em Custos honestos/Riscos:** #5 (publish nunca medido — a 1.1 mede; se o número for ruim vira etapa nova com gate), #7 (fila de bug-report sem teto — risco nomeado, fora do caminho quente), #8 (71% dos slots despejam o estado — já coberto pela causa 3 / contador de revisão da etapa 6).
- **Só citadas como "medido, não prioritário":** a seção D da auditoria (UI legada no exe, módulos ausentes, `_escopos_das_edicoes` ok etc.) — 1 linha de referência, sem inflar.

### 6. Etapa nova no fim — só "substituir" (ordem do Mestre, 01/08/2026)
Nova etapa (13): remover as ações de edição **remover, renomear e inserir** da UI e do backend, mantendo só **substituir** — não usadas ou raríssimas. Escopo: contrato `01-PAINEL-CONTRATO-VISUAL.html` (controles/tipos de edição), `web_bridge.py`/`lote_scan.py` (tipos de edit, `track_renomeacoes` cai junto com renomear — o que simplifica a micro da etapa 9), testes correspondentes, e docs (`12-FUNCOES-DO-SISTEMA.md` — junta com a etapa 10). Registrar em `08-DECISOES.md`. Como a revisão é só de plano (sem varrer código agora), a etapa manda o executor mapear as ocorrências por grep antes de apagar (regra "varra os irmãos"). Verificação 13: criar edição só oferece substituir; pytest/mypy/ruff verdes; grep zero de remover/renomear/inserir no caminho de edição.

### 7. Verificação e coerência final do arquivo
- Garantir 1 item de verificação por etapa com o mesmo número (1.1, 12 e 13 novos; ajustar 5 e 6b).
- Atualizar "Arquivos que mudam" (bancada na 1.1, beta_guard/main na 12, lote_scan na 13) e a linha de Ordem (`1.1` após a 1; `12` e `13` no fim).
- Sem relatório separado; numeração original intocada.

## Verificação da tarefa
Reler o plano salvo conferindo o checklist do Modo B do protocolo (dependências, verificação 1-a-1, zero "ex.:", numeração preservada). Reporte final ao Mestre em poucas linhas (o que mudou, não os achados) e esperar "pode seguir".

## Arquivo editado
- `docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md` (único; sem rodar código/testes).
