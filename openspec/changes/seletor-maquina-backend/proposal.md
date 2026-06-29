## Why

O seletor de maquina ja entrou no contrato visual como preparacao, mas ainda nao existe backend para trocar contexto sem misturar bibliotecas, modelos e preferencias. O FlowNC precisa espelhar o fluxo real do chao de fabrica: cada maquina tem seu proprio conjunto operacional, sem base global compartilhada.

## What Changes

- Introduzir perfis de maquina isolados, com maquina ativa persistida e estrutura fisica em `data/maquinas/<maquina>/`.
- Escopar biblioteca operacional, snippets da paleta, modelos salvos e preferencias pelo perfil ativo.
- Sincronizar o CRUD real dos snippets da paleta com `core/library_store.py`, mantendo a paleta como ponto de gerenciamento operacional.
- Alternar dinamicamente biblioteca, modelos e preferencias quando o operador trocar a maquina no dropdown.
- Criar migracao dos arquivos globais legados (`library.json`, `settings.json` e presets/modelos existentes) para o primeiro perfil de maquina.
- Manter compatibilidade de leitura para dados legados durante a migracao, sem perda silenciosa.
- Nao alterar a semantica de publicacao, conferencia, renomear programa ou gravacao segura.

## Capabilities

### New Capabilities

- `perfis-maquina-isolados`: cobre cadastro/selecionar maquina ativa, isolamento de dados por maquina, estrutura de pastas, chaveamento dinamico e migracao inicial dos dados globais.

### Modified Capabilities

- `tela-codigos-biblioteca`: a biblioteca operacional deixa de ser global e passa a ser carregada/salva no perfil da maquina ativa; o CRUD dos snippets da paleta deve refletir no mesmo store.
- `lote-configuracoes-salvas`: modelos/configuracoes salvas passam a ser isolados por maquina e carregados conforme a maquina ativa.
- `topo-global-configuracao`: o seletor de maquina no topo passa a exibir, persistir e trocar a maquina ativa com efeito real no contexto operacional.

## Impact

- Codigo afetado: `flownc/core/preset_store.py`, `flownc/core/library_store.py`, camada de configuracao/persistencia, `flownc/ui/web_bridge.py` e callbacks do contrato HTML que hoje usam stubs visuais.
- Dados afetados: `data/library.json`, `data/settings.json`, `data/presets/*.json` e nova arvore `data/maquinas/<maquina>/`.
- UI afetada: seletor de maquina do topo, modo de gerenciamento da paleta de snippets e listas de modelos salvos.
- Testes afetados: testes de store/migracao, bridge web, carregamento inicial e troca de contexto.
