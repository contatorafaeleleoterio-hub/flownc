## Why

Atualmente, o salvamento de configurações (`config_store.py`) está restrito a apenas edições do tipo `swap` (Trocar código). Com a padronização das novas abas ("Inserir bloco", "Renomear programa"), o usuário deve ser capaz de salvar modelos/configurações também para esses novos tipos de edições para reuso e produtividade, além de carregar arquivos antigos (apenas do tipo `swap`) de forma transparente e retrocompatível (migração leve).

## What Changes

- **Serialização de 3 tipos**: `config_store.save_config` passa a serializar os 3 tipos (`swap`, `ins`, `rename`) contendo todos os seus respectivos campos e `schema_version`.
- **Migração e Retrocompatibilidade**: `config_store.load_config` aceita carregar configurações antigas (incluindo listas brutas legadas ou dicionários de versão 1 contendo apenas `swap`), retornando a primeira edição válida encontrada (de qualquer tipo).
- **Integração na GUI**: Atualizar `CompositorV4.troca_atual()` para retornar a configuração/edição ativa correspondente à aba atualmente selecionada, e ajustar o manipulador `_on_salvar_config` em `LoteScreen` para validar adequadamente os campos da aba ativa e salvar o modelo.

## Capabilities

### New Capabilities
<!-- Nenhuma nova especificação autônoma -->

### Modified Capabilities
- `lote-configuracoes-salvas`: A especificação de armazenamento de configurações é estendida para suportar múltiplos tipos e migração.

## Impact

- **Código**: `flownc/core/config_store.py`, `flownc/ui/components/compositor_v4.py` e `flownc/ui/screens/lote_screen.py`.
- **Testes**: Manter a suíte de testes passando com sucesso.
