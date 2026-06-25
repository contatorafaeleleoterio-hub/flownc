## Why

Atualmente, o histórico de publicações do FlowNC é mantido apenas em memória e é perdido quando o aplicativo é fechado. Isso impede que os usuários visualizem e rastreiem as publicações passadas ou realizem a restauração de backups em execuções subsequentes.

## What Changes

- Persistência das entradas de histórico em um arquivo JSON local chamado `history.json` dentro da pasta de dados editáveis (`data/`).
- Salvamento automático de cada nova publicação no arquivo JSON no momento de sua criação usando gravação atômica (`write_json_atomic`).
- Carregamento do histórico persistido na inicialização do aplicativo.
- Degradação suave: se o JSON do histórico estiver corrompido, ausente ou malformado, o sistema deve inicializar com histórico vazio de forma silenciosa e sem travar.

## Capabilities

### New Capabilities
<!-- None -->

### Modified Capabilities
- `tela-historico-restauracao`: Persistir o histórico de publicações em disco para que as entradas não sumam ao fechar o app, com restauração segura a partir dos backups persistidos.

## Impact

- `flownc/ui/main_window.py`: Carregamento do histórico no `__init__` e salvamento ao registrar novos eventos.
- `flownc/app_paths.py`: Criação do método `history_path() -> Path`.
- `flownc/core/history_store.py`: Novo módulo para carregar, salvar e modelar o histórico (contendo `PublicacaoEntrada`).
- `flownc/ui/modals/publicacao_modal.py`: Atualização do import de `PublicacaoEntrada`.
- `flownc/ui/screens/historico_screen.py`: Atualização do import de `PublicacaoEntrada`.
- `flownc/tests/`: Atualização ou adição de testes de integração para o histórico.
