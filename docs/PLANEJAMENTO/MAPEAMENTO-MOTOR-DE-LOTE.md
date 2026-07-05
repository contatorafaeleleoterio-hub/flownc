# Mapeamento — Motor de Aplicação/Conflito de Edição (ITEM-05)

Data: 2026-07-05 · Fase 2, ITEM-05: **só investigação e proposta, nenhum código foi movido.**

## Contexto

O `RELATORIO-AUDITORIA.md` (Fase 1) e a revisão independente (`docs/operacional/REVISAO-FASE-1-AUDITORIA.md`) identificaram três lugares que calculam "o que uma edição faz a um programa"/"há conflito entre edições":

1. `flownc/ui/lote_scan.py` (funções `aplicar_edicoes`, `aplicar_edicoes_no_programa`, `scan_lote`, `track_renomeacoes`, `no_escopo`)
2. `flownc/core/replacement_plan.py` (`build_plan`)
3. `flownc/ui/components/program_list_v4.py` (`_verificar_conflito_edicao`)

Este documento mapeia **todos os callers reais** de cada um (produção vs. teste vs. nenhum) para decidir qual vira a fonte única, sem tocar em código agora.

## Mapeamento de callers

### 1. `ui/lote_scan.py` — é o motor real de produção

| Caller | Tipo | O que usa |
|---|---|---|
| `flownc/ui/web_bridge.py` (linha 24, e usos em `_scan_lote`/`runCheck`/`publish`/linha 842) | **Produção real** (bridge da Web UI, `main.py` padrão) | `scan_lote`, `aplicar_edicoes_no_programa`, `track_renomeacoes`, `no_escopo` |
| `flownc/ui/modals/conferencia_modal.py:26,72` | Qt legado (fallback `FLOWNC_WEB_UI=0`) | `scan_lote` |
| `flownc/ui/modals/publicacao_modal.py:33,132` | Qt legado (fallback) | `aplicar_edicoes_no_programa` |
| `flownc/ui/main_window.py:31` | Qt legado (fallback) | só o tipo `ScanLote` (anotação) |
| `flownc/tests/test_lote_scan.py`, `flownc/tests/test_ui_smoke.py` | Teste | `scan_lote`, `track_renomeacoes` |

**Conclusão:** é o único dos três motores usado pelo caminho de produção real (Web UI). Também é reaproveitado pelo fallback Qt (não duplica lá — os modais legados já chamam o mesmo motor).

### 2. `core/replacement_plan.py` (`build_plan`) — não usado por nenhuma UI

| Caller | Tipo | O que usa |
|---|---|---|
| `flownc/cli.py:27,73` | **Protótipo standalone**, sem chamador automatizado encontrado (achado já registrado no `RELATORIO-AUDITORIA.md`, pendente decisão do Mestre) | `build_plan` |
| `flownc/tests/test_replacement_plan.py`, `flownc/tests/test_matcher.py` | Teste | `build_plan` |
| `core/batch.py` | — | **Não chama**, só cita `build_plan` em comentário/docstring (conflito de regra vs. conflito de sobreposição de bytes) |

**Conclusão:** `build_plan` resolve sobreposição de bytes entre regras com prioridade/`Suppression` — mais robusto que `lote_scan`, mas **nenhuma UI o usa**. Só existe hoje a serviço do `cli.py`, cujo próprio destino está em aberto (item "suspeita" do relatório da Fase 1).

### 3. `ui/components/program_list_v4.py._verificar_conflito_edicao` — só Qt legado, uso interno

| Caller | Tipo | O que usa |
|---|---|---|
| `program_list_v4.py:471` (a própria classe, `_ProgramCard`/render) | Qt legado (fallback) | chama a si mesma, sem consumidor externo |

**Conclusão:** reimplementação local e mais fraca (só detecta nome duplicado/origem repetida, não sobreposição de bytes nem colisão real de disco), usada só dentro do próprio componente Qt legado.

## Proposta (para aprovação — nenhum move ainda)

- **`ui/lote_scan.py` vira a fonte única**, migrando fisicamente para `core/lote_scan.py` — é lógica pura (a própria docstring do arquivo já diz isso), hoje mora em `ui/` só por acidente histórico. A migração é mecânica: ajustar 4 imports (`web_bridge.py`, `conferencia_modal.py`, `publicacao_modal.py`, `main_window.py`) de `from ui.lote_scan import ...` para `from core.lote_scan import ...`. Nenhuma mudança de comportamento.
- **`core/replacement_plan.py` fica em espera**, atrelado à decisão pendente sobre `cli.py` (já registrada como item de decisão do Mestre). Se `cli.py` for mantido, `build_plan` continua existindo como motor mais rigoroso, só para o CLI. Se `cli.py` for descontinuado, `build_plan`/`replacement_plan.py` viram candidatos a arquivamento junto — não antes.
- **`program_list_v4._verificar_conflito_edicao` não deve ser tocado agora** (é Qt legado, Gate 7 já vai removê-lo). Se algum dia o fallback precisar de detecção de conflito melhor antes do Gate 7, a regra é: chamar o motor central (`core/lote_scan.py`, pós-migração), nunca reimplementar uma 4ª vez.

## Próximo passo (fora desta Fase 2)

Executar a migração física de `ui/lote_scan.py` → `core/lote_scan.py` (mecânica, 4 imports) só depois deste mapeamento aprovado — é uma etapa separada, não incluída na execução automática dos itens 01-04/06.
