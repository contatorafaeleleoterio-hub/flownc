## Why

Cada programa deve manter uma coleção ordenada de alterações que **independe** da seleção da lista. Hoje o `selectProgram` (`web_bridge.py:239-249`), ao **desmarcar** um programa, remove-o do escopo de todas as alterações e **descarta a alteração inteira** se o escopo esvaziar — comportamento encoberto pelo teste `test_deselect_program_removes_from_edits`. Isso faz a seleção comandar as alterações, contrariando o princípio das quatro dimensões ortogonais formalizado no ITEM-11 e arriscando **perda de trabalho montado por engano**. Decisão do Mestre (02/07/2026): a alteração **permanece** grudada no programa ao desmarcar; para removê-la o usuário usa o ✕ do chip (`removeProgramEdit`, já existente).

## What Changes

- **BREAKING (comportamento):** `selectProgram(id, False)` SHALL apenas atualizar `selectedProgramIds`; SHALL NOT tocar `self._edits` nem os chips. Desmarcar deixa de podar/descartar alterações.
- Remoção de alteração de um programa continua **explícita** via `removeProgramEdit` (✕ do chip) e `removeEdit` (leva inteira).
- Invariante travado por testes de regressão: (a) trocar a seleção não altera `chips[]`/`_edits`; (b) uma 2ª leva de alterações preserva a 1ª (append por id, ordem de cadastro); (c) a execução respeita a ordem de cadastro.
- Atualizar o teste `test_deselect_program_removes_from_edits` para o novo invariante (desmarcar preserva as alterações).
- Elevar [REQ-ACC-01..05] a princípio de produto em `02-CONTEXTO-FLOWNC.md §10`.

## Capabilities

### New Capabilities
- `acumulo-alteracoes-por-programa`: invariante de que a coleção ordenada de alterações de cada programa é independente da seleção; seleção nunca escreve em alterações; remoção é sempre explícita; a ordem de cadastro é a ordem de execução.

### Modified Capabilities
- (nenhuma — o `modelo-estados-alteracao` e o `dimensoes-estado-lote` permanecem; este item torna o invariante executável.)

## Impact

- `flownc/ui/web_bridge.py` — `selectProgram` deixa de podar `self._edits` ao desmarcar.
- `flownc/tests/test_web_bridge.py` — reescrever `test_deselect_program_removes_from_edits` para o novo invariante.
- `flownc/tests/` — testes de regressão do acúmulo/ordem.
- `docs/_canonico/02-CONTEXTO-FLOWNC.md` — §10 ganha o princípio de acúmulo independente da seleção.
