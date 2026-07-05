# Revisao da Fase 1 - Auditoria FlowNC

Data: 2026-07-05
Revisor: Codex
Entrada revisada: `RELATORIO-AUDITORIA.md`

## Veredito

A Fase 1 pode ser aprovada como auditoria de leitura. O relatorio esta util, bem separado por severidade e nao encontrei sinal de que ele tenha proposto mexer em codigo sem evidencia.

Mas esta aprovacao nao autoriza ainda a execucao de todas as remocoes. Ela autoriza seguir para a Fase 2: transformar achados em plano de execucao, com ordem, gates, testes e itens que precisam de decisao do Mestre.

## Conferencias feitas nesta revisao

- Confirmei que `flownc/_arquivado_build_antigo_2026-06-15/` esta rastreado no Git: `git ls-files` retornou 192 arquivos. O tamanho local medido foi 128.550.752 bytes (~123 MB), consistente com o relatorio.
- Confirmei a existencia dos slots `ping`, `listMachines`, `runCheck`, `publish`, `undoLastSave` e `_scan_lote` em `flownc/ui/web_bridge.py`.
- Confirmei a existencia do cache `_read_cache` em `flownc/core/file_handler.py`, baseado em `st_mtime`.
- Confirmei chamadas diretas de `read_file` e `salvar_no_lugar` dentro dos slots principais da ponte, reforcando o achado de I/O sincrono.
- Confirmei `renderFiles()`, `renderImporter()`, `doFind()` e `doReplace()` no contrato HTML.
- Confirmei que a documentacao canonica ainda contem referencias contraditorias a `visual_check.py`: alguns trechos recentes dizem que ele nao existe/foi removido como ferramenta vigente, mas `docs/_canonico/02-CONTEXTO-FLOWNC.md` ainda cita `python tools/visual_check.py check` como trava automatizada. Essa inconsistencia precisa entrar na Fase 2.

## Pontos fortes do relatorio

- A separacao entre "codigo morto confirmado" e "suspeita - decisao do Mestre" esta correta.
- O maior achado imediato, a pasta de build antigo versionada, e real e de baixo risco para remocao do working tree.
- A auditoria preservou corretamente os modulos de gravacao em disco: nao tratou `inplace_save.py`, `file_handler.py` e `rename_file.py` como problema sem evidencia.
- A preocupacao com revalidacao entre Conferir e Publicar e pertinente para o dominio do produto, porque o FlowNC edita arquivos CNC reais.

## Ajustes que o outro agente deve fazer antes de propor execucao

1. Corrigir a classificacao do `visual_check.py`.

   Nao dizer apenas "o script nao existe", porque o arquivo existe em `flownc/tools/visual_check.py`. O correto e: "o script existe, mas parece obsoleto/quebrado e a documentacao esta inconsistente sobre seu status". A Fase 2 deve propor uma decisao unica: ou restaurar a ferramenta, ou arquivar o script e remover as referencias vivas.

2. Separar remocao do working tree de limpeza do historico Git.

   Para `flownc/_arquivado_build_antigo_2026-06-15/`, a acao recomendada e `git rm -r` + regra de ignore para evitar novo build arquivado. Reescrever historico para recuperar espaco antigo do Git e outra operacao, invasiva, e deve ficar fora da Fase 2 salvo aprovacao explicita.

3. Nao remover APIs que a arquitetura documenta como reservadas.

   `undoLastSave()` aparece em `docs/_canonico/07-ARQUITETURA.md` como reservado. Se for removido, a Fase 2 tambem precisa atualizar o contrato da ponte. Alternativa mais segura: manter por enquanto e marcar como item de contrato pendente.

4. Nao tocar no fallback Qt por "limpeza estetica" antes do Gate 7.

   Duplicacoes como `_repolish` e formatos do fallback podem ser registradas, mas nao devem consumir energia agora se a UI Qt antiga sera removida no Gate 7.

5. Tratar performance como refatoracao com comportamento preservado.

   Worker/thread para `runCheck()` e `publish()` e desejavel, mas deve vir depois dos riscos funcionais de consistencia. Antes de trocar threading, garantir snapshot/revalidacao e testes do fluxo Conferir -> Publicar.

## Ordem recomendada para a Fase 2

### ITEM-01 - Limpeza segura de build antigo

Objetivo: remover `flownc/_arquivado_build_antigo_2026-06-15/` do working tree e impedir reincidencia.

Criterios:
- Usar `git rm -r flownc/_arquivado_build_antigo_2026-06-15/`.
- Atualizar `.gitignore` para cobrir builds arquivados equivalentes, sem ignorar codigo fonte.
- Rodar `git status` e confirmar que so a remocao esperada e o ignore mudaram.
- Nao reescrever historico Git nesta etapa.

### ITEM-02 - Resolver inconsistencia do `visual_check.py`

Objetivo: decidir uma verdade unica para a verificacao visual.

Criterios:
- Verificar se `flownc/tools/visual_check.py` ainda roda ou aponta para caminhos inexistentes.
- Se estiver obsoleto, arquivar conforme protocolo de limpeza e remover/ajustar referencias vivas.
- Se for mantido, corrigir os caminhos e documentar seu uso real.
- Nao deixar ao mesmo tempo "script nao existe" e "rode o script" em documentos canonicos/operacionais.

### ITEM-03 - Revalidacao entre Conferir e Publicar

Objetivo: evitar publicar em cima de conteudo diferente do que foi conferido.

Criterios:
- Capturar snapshot por arquivo no `runCheck()` (mtime_ns e/ou hash).
- No `publish()`, comparar o snapshot antes de gravar.
- Se algum arquivo mudou, abortar com mensagem clara e exigir nova conferencia.
- Adicionar testes cobrindo arquivo alterado entre Conferir e Publicar.

### ITEM-04 - Cache de leitura

Objetivo: reduzir risco de leitura obsoleta.

Criterios:
- Trocar `st_mtime` por `st_mtime_ns` quando disponivel.
- Considerar bypass/invalidation explicito no caminho de `publish()`.
- Adicionar teste para mudanca rapida de arquivo quando possivel sem fragilizar a suite.

### ITEM-05 - Planejar consolidacao do motor de lote

Objetivo: impedir uma quarta implementacao e preparar migracao de `ui/lote_scan.py` para `core/`.

Criterios:
- Nao fazer refactor grande junto com mudanca funcional.
- Primeiro mapear callers reais.
- Depois mover mecanicamente com imports ajustados.
- So entao avaliar `core/replacement_plan.py` e fallback Qt.

### ITEM-06 - Debounce e renderizacao da lista

Objetivo: melhorar busca em listas grandes sem alterar fluxo.

Criterios:
- Adicionar debounce curto (150-250 ms) para busca de arquivos/importador.
- Garantir que a busca continua imediata o suficiente para o operador.
- Validar no contrato HTML e no app embarcado, pois o HTML e a UI real.

## Itens que precisam de decisao do Mestre

Nao remover sem resposta explicita:

- CRUD de presets em `core/preset_store.py`.
- `flownc/cli.py`.
- `settings_store.save_settings()`.
- `rename_file.renomear_arquivo()`.
- Duplicidade entre `gera_brand.py` e `gera_logo_assets.py`.
- Remocao ou implementacao real de `undoLastSave()`, porque toca contrato da ponte.

## Recomendacao final ao outro agente

Pode seguir para a Fase 2, mas entregue um plano item por item antes de alterar codigo. O plano deve comecar pelo que e seguro e reversivel, depois atacar riscos funcionais, e deixar refatoracoes grandes para depois dos testes de seguranca.

Nao trate esta auditoria como autorizacao para "limpeza geral". O FlowNC esta em fase de lancamento; a regra aqui e reduzir risco, tamanho e ambiguidade sem abrir regressao no caminho Conferir -> Publicar.
