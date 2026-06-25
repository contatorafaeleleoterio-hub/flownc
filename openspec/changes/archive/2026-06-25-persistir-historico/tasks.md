## 1. App Paths e Estrutura Core

- [x] 1.1 Adicionar a função `history_path() -> Path` em `flownc/app_paths.py` retornando o caminho do JSON `history.json`
- [x] 1.2 Mover a classe `PublicacaoEntrada` de `flownc/ui/modals/publicacao_modal.py` para o novo arquivo `flownc/core/history_store.py`
- [x] 1.3 Implementar `load_history(path: Path) -> list[PublicacaoEntrada]` em `flownc/core/history_store.py`
- [x] 1.4 Implementar `save_history(path: Path, entries: list[PublicacaoEntrada]) -> None` em `flownc/core/history_store.py` usando `write_json_atomic`

## 2. Integração na Interface Gráfica (MainWindow e telas)

- [x] 2.1 Atualizar os imports de `PublicacaoEntrada` em `flownc/ui/modals/publicacao_modal.py` e `flownc/ui/screens/historico_screen.py`
- [x] 2.2 Integrar o carregamento do histórico na inicialização de `MainWindow` em `flownc/ui/main_window.py`
- [x] 2.3 Integrar o salvamento automático do histórico no método `_registrar_historico` de `MainWindow` em `flownc/ui/main_window.py`
- [x] 2.4 Atualizar os imports de `PublicacaoEntrada` nos testes smoke em `flownc/tests/test_ui_smoke.py`

## 3. Testes Unitários e Validação

- [x] 3.1 Adicionar teste unitário para `load_history` e `save_history` em `flownc/tests/test_history_store.py` incluindo caso de arquivo corrompido
- [x] 3.2 Executar os testes, ruff e mypy para garantir que tudo está verde e sem regressões
