## 1. Inverter ordem do filtro

- [ ] 1.1 Em `program_list_v4.py::_abrir_dialogo`, trocar a string de filtros para `"Todos os arquivos (*.*);;Programas CNC ({_CNC_EXTS})"`.

## 2. Verificação

- [ ] 2.1 Rodar `ruff` e `pytest` no venv `flownc/.venv` (suite verde).
- [ ] 2.2 Smoke manual: clicar "+ Adicionar programa(s)…" e confirmar que abre em "Todos os arquivos".
