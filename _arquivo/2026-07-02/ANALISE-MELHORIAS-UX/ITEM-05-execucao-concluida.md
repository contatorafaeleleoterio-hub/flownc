# ITEM 05 — Indicador de execução concluída (P1)

## 1. Problema / objetivo
Check verde = exclusivamente execução 100% bem-sucedida. Adicionar: spinner/progress por programa durante execução; chips executados em estilo "aplicado"; execução parcial = `n/m ✓` + avisos (sem check verde global); timestamp no tooltip.

## 2. Comportamento atual (arquivo:linha)
- Execução via `executeAll` (`01-…html:2488`); barra de progresso é **global** (modal `#modal-progress`, `prog-bar` 2495), não por programa. **CONFIRMADA.**
- Sucesso: flag global `executed=true` (2506); chips viram `applied` (2174); relatório em `buildReport` distingue ok/aviso por arquivo (2472-2486). **CONFIRMADA.**
- `edited-mark ✓` na linha (2225) hoje significa "tem edição planejada", **não** "executado" — risco de confusão. **CONFIRMADA (ambiguidade a resolver com item 11).**
- Sem estado "executando" por programa, sem `n/m ✓` parcial na linha, sem timestamp. **CONFIRMADA.**

## 3. Componentes envolvidos
`executeAll` (2488), `buildReport` (2472), badge `edited-mark` (2225), `chipCls→applied` (2174).

## 4. Arquivos envolvidos
`web_bridge.py` (`publish` devolve `execucao` por programa), `01-PAINEL-CONTRATO-VISUAL.html`, DS (indicador `✓`/spinner/`n/m`).

## 5. Estados envolvidos
`programs[].execucao: ResultadoExecucao|null` (item 13: `total`, `aplicadas`, `executadoEm`, `sucesso`). Check verde ⇔ `execucao.sucesso === true`.

## 6. Impactos
- **Área de Trabalho:** ✅ check verde/`n/m`/spinner por programa.
- **Editor:** ❌.
- **Execução:** ✅ `publish` passa a retornar contadores por programa (hoje o relatório já sabe ok/warns por arquivo, 2476 — reaproveitar).

## 7. Dependências
Depende de **13/11**. Relaciona com **3** (avisos das falhas).

## 8. Riscos / regressão
`b.publish()` é síncrono (`07-ARQUITETURA.md` / `02-CONTEXTO §17.2`) — spinner "por programa" é ilustrativo, não streaming real. Manter a animação de 700ms (2492) e refletir o resultado final. Não prometer progresso incremental real sem suporte da ponte.

## 9. Migração / alteração arquitetural
`publish` deve retornar `aplicadas/total` por programa (não só a lista de report). Justificada para suportar parcial e timestamp.

## 10. Melhorias adicionais
Separar visualmente ✓ "planejado" de ✓ "executado" (cor neutra vs verde) — resolve a ambiguidade do `edited-mark`.

## 11. Validar com o Mestre
- Execução é síncrona (grava e mostra resultado). O "spinner por programa" pode ser só a barra global atual + estado final por linha? (recomendado, dado o `publish` síncrono).
