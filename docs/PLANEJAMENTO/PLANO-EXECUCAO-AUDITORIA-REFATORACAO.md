# Plano de Execução — Auditoria/Refatoração FlowNC (Fase 2)

Data: 2026-07-05 · Base: `RELATORIO-AUDITORIA.md` (Fase 1) + `docs/operacional/REVISAO-FASE-1-AUDITORIA.md` (revisão independente).

Regra: nenhum item é executado sem aprovação do Mestre — item por item, ou em lote se autorizado explicitamente. Cada item vira **um commit isolado**. Ordem: menor risco → maior risco; limpeza antes de correção funcional; correção funcional antes de refatoração estrutural; performance (threading) fica para depois, fora desta Fase 2.

**Status (05/07/2026): Fase 3 executada — ITEM-01 a ITEM-06 concluídos, todos validados (257 testes pytest verdes, ruff limpo, mypy sem novos erros, `qa_agent_test.py` 17/17), cada um em commit isolado.** ITEM-02 decidido pelo Mestre: arquivar (não restaurar). Nenhuma validação falhou — nenhum impasse.

---

### ITEM-01 — Remover build antigo versionado do working tree [OK — commit 08b1e56]

**Escopo exato:** `git rm -r flownc/_arquivado_build_antigo_2026-06-15/` (192 arquivos, ~123MB) + adicionar regra ao `.gitignore` (raiz) para builds arquivados equivalentes no futuro (ex.: `flownc/_arquivado_build_antigo_*/`).
**O que NÃO será tocado:** `flownc/build/` e `flownc/dist/` (já cobertos corretamente pelo `.gitignore` atual); nenhum arquivo de código-fonte.
**Validação:** `git status` deve mostrar só a remoção + a linha nova do `.gitignore`; `pytest flownc/tests/ -q` continua 255 verdes (a pasta não é importada por nada); `tools/verificar_projeto.py` roda sem novo aviso.
**Reversibilidade:** commit isolado, 100% reversível via `git revert` (recupera do working tree; não mexe no histórico do Git — reescrever histórico para recuperar espaço é ação separada, fora desta Fase 2, só com aprovação explícita adicional).

---

### ITEM-02 — Resolver inconsistência do `visual_check.py` [OK — commit cc61920 · decisão: arquivar]

**Decisão pendente do Mestre (duas opções, escolher uma antes de executar):**
- **(a) Arquivar:** mover `flownc/tools/visual_check.py` para `_descarte/` ou `_arquivo/AAAA-MM-DD/` via `docs/operacional/PROTOCOLO-DE-LIMPEZA.md` (git mv + MANIFESTO.md) e corrigir `docs/_canonico/02-CONTEXTO-FLOWNC.md:206` (trocar a frase "trava visual automatizada: `python tools/visual_check.py check`" pela referência real e vigente: `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md`).
- **(b) Restaurar:** corrigir os caminhos quebrados no próprio script (`BASELINE_DIR` e destino do screenshot, hoje apontando para uma pasta `openspec/changes/` que não existe mais) e manter a referência viva na linha 206.
**Escopo exato:** 1 arquivo Python (`flownc/tools/visual_check.py`) + 1 linha de doc (`docs/_canonico/02-CONTEXTO-FLOWNC.md:206`). A linha 300 do mesmo doc já está correta e não é tocada.
**O que NÃO será tocado:** `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` (processo vigente, só referenciado).
**Validação:** grep "visual_check" nos docs canônicos deve apontar para uma única verdade (sem contradição entre linhas); se (b), rodar o script manualmente e confirmar que gera o baseline sem erro de caminho.
**Reversibilidade:** commit isolado; se arquivado (a), recuperável de `_descarte/`/`_arquivo/`; se restaurado (b), reversível via git revert.

---

### ITEM-03 — Revalidação entre Conferir e Publicar [OK — commit 09069e3]

**Escopo exato:** `flownc/ui/web_bridge.py` — `runCheck()` passa a capturar um snapshot por arquivo (mtime_ns e/ou hash leve) junto ao resultado da conferência; `publish()` compara esse snapshot com o estado real do disco imediatamente antes de gravar cada arquivo; se divergir, aborta a gravação daquele arquivo com mensagem clara ao operador em vez de sobrescrever.
**O que NÃO será tocado:** `core/inplace_save.py`, `core/file_handler.py` (a gravação/leitura em si não mudam, só a checagem antes de decidir gravar); `ui/lote_scan.py` (motor de cálculo de conferência não muda).
**Validação:** `pytest flownc/tests/test_web_bridge.py -v`; novo teste dedicado simulando um arquivo alterado (mtime/conteúdo) entre a chamada de `runCheck()` e `publish()`; suíte completa (`pytest flownc/tests/ -q`) deve seguir 100% verde.
**Reversibilidade:** commit isolado; reversível via `git revert` (volta ao comportamento sem revalidação).

---

### ITEM-04 — Cache de leitura com granularidade mais fina [OK — commit 47a50ad]

**Escopo exato:** `flownc/core/file_handler.py` — trocar a chave de invalidação do cache `_read_cache` de `st_mtime` (resolução ~1s) para `st_mtime_ns`.
**O que NÃO será tocado:** lógica de encoding/EOL, `invalidate_file_cache`, escrita atômica (`_write_bytes_atomic`).
**Validação:** `pytest flownc/tests/test_inplace_save.py flownc/tests/test_file_roundtrip.py -v`; teste novo opcional simulando duas escritas rápidas dentro do mesmo segundo civil.
**Reversibilidade:** commit isolado, mudança de poucas linhas, trivialmente reversível.

---

### ITEM-05 — Mapear consolidação do motor de lote (só investigação, sem mover código) [OK — commit 74fc530, ver `MAPEAMENTO-MOTOR-DE-LOTE.md`]

**Escopo exato:** produzir um documento de mapeamento (não código) listando todos os callers reais de `ui/lote_scan.py`, `core/replacement_plan.py` e `ui/components/program_list_v4.py._verificar_conflito_edicao`, e propor qual vira a fonte única (aparentemente `ui/lote_scan.py`, caminho real de produção, migrando depois para `core/`).
**O que NÃO será tocado:** nenhum código nesta etapa — é plano, não execução. Mover fisicamente o módulo é uma Fase separada, só depois deste mapeamento aprovado.
**Validação:** não aplicável (nenhum código tocado); o entregável é o próprio documento, para aprovação antes de qualquer move físico.
**Reversibilidade:** não aplicável (é documentação).

---

### ITEM-06 — Debounce na busca de arquivos/importador [OK — commit 8a25221]

**Escopo exato:** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `oninput="renderFiles()"` (~linha 1583) e `oninput="renderImporter()"` (~linha 1774) passam a usar um helper `debounce(fn, ms)` com 150–250ms, sem alterar a lógica de filtragem/match em si.
**O que NÃO será tocado:** a lógica de match dentro de `renderFiles()`/`renderImporter()`; nenhum slot Python.
**Validação:** `flownc/.venv/Scripts/python.exe flownc/tests/qa_agent_test.py` (smoke da UI); verificação manual digitando rápido numa lista com dezenas de programas; conferir HTML embutido no `.exe` pós-build (`docs/operacional/PROTOCOLO-DE-BUILD-EXE.md`).
**Reversibilidade:** commit isolado; reversível via `git revert`; mudança só de UI/JS.

---

## Fora desta Fase 2 (adiado deliberadamente)

- **Threading para `runCheck()`/`publish()`** (mover I/O síncrono para worker thread): desejável, mas o revisor recomendou fazer **depois** de ITEM-03/04 estarem validados — mudar o modelo de concorrência junto com a revalidação de dados aumentaria o risco de regressão no caminho crítico Conferir→Publicar. Vira item de uma fase futura.
- **Refatoração completa do motor de lote** (mover `ui/lote_scan.py` para `core/`, aposentar `core/replacement_plan.py` ou o fallback Qt): só depois do mapeamento do ITEM-05 aprovado.
- **Limpeza cosmética do fallback Qt** (`_repolish` duplicado em 7 arquivos, formatação divergente em `file_row.py`, 3 métodos mortos em `file_row.py`): não vale a energia antes do Gate 7 (remoção total da UI Qt legada já planejada).

## Itens que continuam exigindo decisão explícita do Mestre (não entram em execução sem resposta)

- CRUD de presets em `core/preset_store.py` (create/duplicate/rename/delete) — pode ser feature pendente do "Seletor de Máquina".
- `flownc/cli.py` inteiro — pode ser usado manualmente pelo Mestre fora da GUI.
- `core/settings_store.save_settings()` — pode ser legado sendo substituído por `config_store`.
- `core/rename_file.renomear_arquivo()` (unitário) — pode ser API de conveniência mantida de propósito.
- Duplicidade `gera_brand.py` vs `gera_logo_assets.py` — pastas de destino diferentes, não intercambiáveis sem confirmar qual é vigente.
- `undoLastSave()` — **não remover**: está documentado como "reservado (ainda não implementado)" em `docs/_canonico/07-ARQUITETURA.md:68`. Nenhuma ação nesta Fase 2.
