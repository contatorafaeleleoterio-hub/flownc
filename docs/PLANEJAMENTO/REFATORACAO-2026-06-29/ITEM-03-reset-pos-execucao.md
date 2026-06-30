# ITEM 03 — Reset automático após executar

**Status:** pendente · **Tipo:** comportamento · **Prioridade:** 3 · **Depende de:** —

## Objetivo
Após **cada execução** de um setup (publicação concluída), zerar automaticamente:
1. Todas as edições configuradas.
2. Todos os indicadores visuais dos programas executados (chips, coluna "Editado" do ITEM 05, badges).

Objetivo: iniciar nova operação sem estados anteriores confundirem o que está na área de trabalho.

## Onde olhar
- `publish()` (`web_bridge.py`) — ao final, limpar `self._edits`, `_edit_seq`, chips de cada programa e recomputar summary. Decidir se a **área de trabalho** (programas importados) também é limpa ou só as edições/indicadores. **Confirmar com o Mestre** (provável: manter programas, zerar só edições/indicadores; ou limpar tudo). Ver também relação com ITEM 04 (reset manual) — reaproveitar a mesma função de reset.
- JS: garantir re-render limpo após o modal de resultado fechar.

## Escopo / tarefas
- [ ] Criar função única de reset (compartilhada com ITEM 04).
- [ ] Chamar no fim de `publish()` (sucesso).
- [ ] Limpar chips + coluna "Editado" + summary.
- [ ] Teste cobrindo "publicou → estado zerado".

## Critério de conclusão
Depois de publicar, o painel volta ao estado "programas recém-adicionados, sem edições/indicadores".
