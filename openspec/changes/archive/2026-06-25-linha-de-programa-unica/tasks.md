## 1. Component Extraction

- [x] 1.1 Criar o novo módulo `flownc/ui/components/file_row.py` contendo a classe `FileRow` (baseada em `_FileRow` do `program_list_v4.py`) e suas dependências de formatação.

## 2. Component Integration

- [x] 2.1 Modificar `flownc/ui/components/program_list_v4.py` para utilizar o novo `FileRow` público.
- [x] 2.2 Modificar `flownc/ui/screens/lote_screen.py` (`_EdicaoCard`) para utilizar o novo `FileRow` no acordeão de programas da edição, configurando o botão "x" de remoção.

## 3. Validation and Verification

- [x] 3.1 Rodar a suíte de testes `pytest` para garantir que não há regressões.
- [x] 3.2 Executar o linter `ruff` e o verificador de tipos `mypy` no projeto.
