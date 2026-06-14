## Why

Ao clicar em "+ Adicionar programa(s)…", o diálogo abre com o filtro "Programas
CNC (*.nc *.txt …)" pré-selecionado. Essas extensões não cobrem o que é comum no
chão de fábrica, então o operador quase sempre precisa trocar o filtro para "Todos
os arquivos" na mão. Inverter o padrão remove esse atrito.

## What Changes

- No diálogo "Escolher programa(s) NC", o filtro **padrão** (primeiro da lista)
  passa a ser **"Todos os arquivos (*.*)"**; o filtro "Programas CNC (…)" continua
  disponível como segunda opção para quem quiser restringir.

## Capabilities

### New Capabilities
<!-- nenhuma -->

### Modified Capabilities
- `lote-programas-por-edicao`: o diálogo de adicionar programas passa a abrir com
  "Todos os arquivos" como filtro padrão.

## Impact

- `flownc/ui/components/program_list_v4.py` — ordem dos filtros em
  `_abrir_dialogo` (`QFileDialog.getOpenFileNames`).
- Sem mudança em `core/`.
