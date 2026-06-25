## 1. UI Implementation

- [x] 1.1 Criar a tela de verificação em `flownc/ui/screens/verificacao_screen.py` com suporte a entrada de códigos, chips e relatório tabular.
- [x] 1.2 Registrar a nova tela no módulo `flownc/ui/screens/__init__.py`.

## 2. Integration and Navigation

- [x] 2.1 Atualizar `flownc/ui/components/rail.py` adicionando a constante `VERIFICACAO` e o item "Verificar" na lista de botões.
- [x] 2.2 Atualizar `flownc/ui/main_window.py` instanciando a nova tela, ligando os sinais de navegação e compartilhando os arquivos marcados.
- [x] 2.3 Conectar a ação do botão "Abrir no Verificador" na tela de Lote em `flownc/ui/screens/lote_screen.py`.

## 3. Verification and Validation

- [x] 3.1 Rodar a suíte de testes `pytest` para verificar a integridade geral do sistema.
- [x] 3.2 Executar verificações de lint (`ruff`) e tipos (`mypy`).
