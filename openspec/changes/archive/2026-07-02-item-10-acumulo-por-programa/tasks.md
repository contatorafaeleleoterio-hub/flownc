## 1. Ponte — seleção não escreve em alterações

- [x] 1.1 Em `selectProgram` (`web_bridge.py:228`), remover a poda de `self._edits` no ramo de desmarcar; deixar apenas atualizar `selectedProgramIds` + `_recompute_summary`.
- [x] 1.2 Confirmar que `removeProgramEdit` e `removeEdit` seguem sendo os únicos caminhos de remoção de alteração.

## 2. Testes

- [x] 2.1 Reescrever `test_deselect_program_removes_from_edits` → novo invariante: desmarcar A.nc **mantém** o chip e a alteração; escopo intacto.
- [x] 2.2 Regressão: trocar seleção (marcar/desmarcar) não altera `self._edits` nem `chips[]`.
- [x] 2.3 Regressão: 2ª leva de alterações preserva a 1ª (append por id, ordem de cadastro).
- [x] 2.4 Regressão: execução aplica na ordem de cadastro (cadeia).

## 3. Documentação canônica

- [x] 3.1 `02-CONTEXTO-FLOWNC.md §10`: acrescentar princípio — "a coleção de alterações de cada programa independe da seleção; seleção nunca apaga alteração; remoção é sempre explícita".

## 4. Verificação

- [x] 4.1 `flownc/.venv/Scripts/python.exe -m pytest` (verde, zero regressão sobre os 245 atuais).
- [x] 4.2 `ruff` e `mypy` no core/ponte sem novos erros.
