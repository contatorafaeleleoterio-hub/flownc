## Context

O contrato visual ja mostra um seletor de maquina e um modo visual de gerenciamento da paleta de snippets, mas o backend ainda opera com dados globais (`flownc/data/library.json`, `flownc/data/presets/` e configuracoes soltas). O `library_store.py` ja aceita caminho externo para carregar/salvar a biblioteca, e `preset_store.py` ja tem CRUD atomico de presets; a mudanca deve aproveitar esses stores em vez de duplicar persistencia.

A decisao de produto e firme: cada maquina e um perfil isolado. Biblioteca, modelos e preferencias pertencem a maquina ativa; nao existe base global operacional compartilhada entre maquinas.

## Goals / Non-Goals

**Goals:**

- Criar um resolvedor de contexto de maquina que exponha a maquina ativa e os caminhos dos dados isolados.
- Persistir a maquina ativa e permitir alternancia dinamica via Web UI/bridge.
- Escopar `library_store`, presets/modelos e preferencias por `data/maquinas/<slug>/`.
- Migrar dados globais legados para o primeiro perfil sem perda silenciosa.
- Conectar o CRUD da paleta de snippets ao mesmo `library_store` usado pelo restante do app.
- Manter gravacao atomica e mensagens de erro amigaveis.

**Non-Goals:**

- Nao alterar o motor de conferencia/publicacao nem a semantica de renomear arquivo.
- Nao criar compartilhamento de biblioteca entre maquinas.
- Nao implementar as ferramentas futuras do menu.
- Nao redesenhar o contrato visual; esta change usa o seletor e a paleta ja definidos no mockup/DS.

## Decisions

### 1. Criar um servico pequeno de contexto de maquina

Adicionar um modulo de dominio, por exemplo `core/machine_store.py`, responsavel por listar, criar, validar, selecionar e resolver caminhos de maquinas. Ele deve persistir um indice enxuto em `data/maquinas/index.json` com `active_machine_id` e metadados de exibicao.

Alternativa considerada: colocar a logica diretamente em `web_bridge.py`. Rejeitada porque misturaria persistencia com bridge UI e dificultaria testes sem QWebEngine.

### 2. Usar slugs seguros para pastas e nomes livres para exibicao

Cada maquina deve ter um `id`/slug seguro para Windows (`torno-nardini`) e um `name` para a UI (`Torno Nardini`). O slug define `data/maquinas/<id>/`; o nome pode mudar sem quebrar o caminho se houver fluxo de renomeacao futuro.

Alternativa considerada: usar o nome visivel como pasta. Rejeitada por risco de caracteres invalidos, nomes reservados e renomeacoes destrutivas.

### 3. Isolar dados por caminhos padronizados

Estrutura proposta:

```text
data/
  maquinas/
    index.json
    torno-nardini/
      library.json
      settings.json
      presets/
        *.json
```

O resolvedor deve fornecer metodos como `library_path(machine_id)`, `settings_path(machine_id)` e `presets_dir(machine_id)`. Os stores existentes continuam recebendo `Path` e permanecem testaveis.

Alternativa considerada: adicionar campo `machine_id` dentro de cada JSON global. Rejeitada porque manteria uma base global e contrariaria a regra de isolamento total.

### 4. Migracao idempotente na inicializacao

Na primeira execucao apos a change, se `data/maquinas/index.json` nao existir, criar a maquina padrao `Torno Nardini` e copiar os legados globais para sua pasta:

- `data/library.json` -> `data/maquinas/torno-nardini/library.json`
- `data/settings.json`, se existir -> `data/maquinas/torno-nardini/settings.json`
- `data/presets/*.json` -> `data/maquinas/torno-nardini/presets/*.json`

A migracao deve ser idempotente: rodar de novo nao duplica nem sobrescreve dados de maquina existentes sem backup.

Alternativa considerada: mover os arquivos legados. Rejeitada nesta etapa porque copiar reduz risco e facilita rollback.

### 5. Bridge como orquestradora de estado, nao como store

`FlowNCBridge.initial_web_state()` deve passar a incluir `machines`, `activeMachineId`, `library`, `models` e mensagens de erro operacionais. Slots novos previstos:

- `listMachines()`
- `selectMachine(machine_id)`
- `createMachine(payload_json)`
- `listSnippets()`
- `saveSnippet(payload_json)`
- `deleteSnippet(entry_id_or_payload)`
- `listModels()` ou reaproveitamento equivalente para presets/modelos

Ao trocar a maquina ativa, a bridge deve recarregar biblioteca/modelos/preferencias e emitir `stateChanged`. O lote de programas em edicao deve ser limpo ou exigir confirmacao na UI antes da troca, para evitar misturar contexto operacional.

Alternativa considerada: a UI ler arquivos diretamente via JS. Rejeitada porque o app desktop usa regras de seguranca e persistencia Python.

## Risks / Trade-offs

- Dados legados malformados -> migracao deve preservar o arquivo original, reportar erro e iniciar maquina padrao vazia somente com confirmacao ou fallback explicito.
- Troca de maquina com lote montado -> bridge deve recusar troca enquanto houver programas/edicoes pendentes, salvo confirmacao futura da UI.
- Slug duplicado -> criacao de maquina deve bloquear e sugerir nome alternativo.
- Stores atuais sem conceito de identificador de entrada -> CRUD da paleta pode precisar de chave derivada (`find`, `replace`, `label`) ou evolucao pequena do schema para `id`; se evoluir schema, manter leitura de itens antigos.
- Copiar legados em vez de mover -> deixa arquivos antigos no disco; documentar que sao apenas fallback/rollback e que o runtime passa a usar `data/maquinas/`.

## Migration Plan

1. Implementar `machine_store.py` com validacao de nomes, slug, criacao de pastas e indice atomico.
2. Adicionar migracao idempotente chamada na inicializacao do app/bridge.
3. Alterar chamadas de `library_store` e `preset_store` para usar caminhos resolvidos pela maquina ativa.
4. Expor slots de maquina e snippets na bridge.
5. Atualizar JS do contrato para substituir stubs do seletor/paleta por chamadas reais.
6. Cobrir com testes unitarios de migracao, isolamento e troca de maquina.

Rollback: como a migracao copia dados, os arquivos globais originais permanecem disponiveis. Em caso de falha, desabilitar o carregamento do novo contexto e voltar temporariamente aos paths globais, sem perda dos dados originais.

## Resolved Details

- O primeiro perfil criado pela migracao SHALL se chamar `Torno Nardini`, alinhado ao contrato visual inicial. Presets legados que tragam outro campo `machine` continuam preservados como dados internos do preset, mas nao definem o nome do perfil inicial.
- Preferencias por maquina SHALL incluir biblioteca operacional, modelos/presets e configuracoes operacionais do perfil. Pastas recentes de programas importados nao entram no isolamento nesta primeira implementacao, para evitar acoplamento entre contexto de maquina e arquivos de trabalho temporarios.
- O CRUD de snippets SHALL manter compatibilidade com o schema atual (`find`, `replace`, `label`, `tags`) e usar chave composta para itens legados. A implementacao MAY adicionar `id` estavel em novos itens, desde que a leitura de itens antigos continue funcionando e a deduplicacao por `(find, replace)` nao seja quebrada sem migracao explicita.
