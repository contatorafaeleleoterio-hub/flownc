## Contexto

`selectProgram` hoje faz duas coisas ao desmarcar: (1) tira o id de `selectedProgramIds` e (2) poda `self._edits`, removendo o programa do escopo de cada alteração e descartando a alteração cujo escopo esvaziou (`web_bridge.py:239-249`). O item (2) acopla seleção → alterações, violando a ortogonalidade do ITEM-11.

## Decisão

`selectProgram` passa a ter **responsabilidade única**: manter `selectedProgramIds`. Ao desmarcar, apenas remove o id da lista e recomputa o resumo (`_recompute_summary`) — **não** mexe em `self._edits` nem nos chips. As alterações permanecem grudadas nos programas que estavam no seu escopo no momento da criação.

Remoção de alteração continua explícita:
- ✕ no chip → `removeProgramEdit(program_id, edit_id)` (tira de um programa).
- Remover leva inteira → `removeEdit(edit_id)`.

`createEdit` mantém o default `targets or selectedProgramIds` — a seleção é lida **uma vez**, como snapshot, na criação. Depois disso a alteração é independente.

## Ordem de cadastro = ordem de execução
`self._edits.append(...)` preserva a ordem; `aplicar_edicoes_no_programa` aplica em cadeia nessa ordem (`lote_scan.py`, `07-ARQUITETURA.md:230`). Uma 2ª leva de alterações só acrescenta ao fim, sem tocar na 1ª.

## Alternativas descartadas
- Manter a poda (comportamento de hoje): rejeitado pelo Mestre — apaga trabalho montado por engano e fere a ortogonalidade.

## Riscos
Baixo. Uma alteração pode ficar sem nenhum programa marcado — isso já é tratado como `orfa` (bloqueia execução até remarcar/remover), coerente com o ITEM-13. Nenhuma migração de dados.
