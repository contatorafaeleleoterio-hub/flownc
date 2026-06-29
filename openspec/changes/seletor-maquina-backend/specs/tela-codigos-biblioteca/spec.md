## MODIFIED Requirements

### Requirement: Todos os dropdowns do app alimentados pela biblioteca

Os dropdowns de origem, destino, localizar, substituir, snippets e ancoras de bloco em todas as telas SHALL ser alimentados pela `library_store` da maquina ativa. Qualquer codigo, bloco ou snippet adicionado/editado/excluido na paleta operacional da maquina ativa SHALL refletir imediatamente nos dropdowns dessa mesma maquina, sem afetar outras maquinas.

#### Scenario: Codigo novo aparece imediatamente nos dropdowns da maquina ativa

- **WHEN** o usuario adiciona um codigo na paleta de snippets da maquina ativa e volta para a tela Lote
- **THEN** o novo codigo aparece no dropdown de origem do compositor dessa maquina

#### Scenario: Codigo novo nao aparece em outra maquina

- **WHEN** o usuario adiciona `M88` na maquina "Torno Nardini" e depois troca para "Centro Romi D800"
- **THEN** `M88` nao aparece nos dropdowns do Centro Romi D800, salvo se tambem existir na biblioteca desse perfil

### Requirement: Edição de codigo cadastrado na biblioteca

O sistema SHALL permitir que o operador edite as informacoes de um codigo, bloco ou snippet existente na paleta operacional da maquina ativa. A edicao SHALL salvar no `library.json` do perfil ativo e atualizar a UI sem reiniciar o aplicativo. Itens de outras maquinas MUST permanecer inalterados.

#### Scenario: Edição bem-sucedida de snippet da maquina ativa

- **WHEN** o usuario edita a descricao de um snippet na paleta e confirma
- **THEN** o registro e atualizado no `library.json` da maquina ativa e a nova descricao passa a ser exibida imediatamente

### Requirement: Exclusao com botao de acao padronizado (lixeira)

Na paleta/biblioteca operacional, cada item gerenciavel SHALL apresentar acoes padronizadas de Editar e Excluir. A exclusao SHALL remover o item apenas da biblioteca da maquina ativa, apos confirmacao visual, e MUST NOT apagar itens equivalentes de outras maquinas.

#### Scenario: Excluir snippet remove somente da maquina ativa

- **WHEN** o usuario exclui um snippet na maquina "Torno Nardini"
- **THEN** o snippet deixa de aparecer na biblioteca dessa maquina
- **AND** bibliotecas de outras maquinas permanecem sem alteracao

## ADDED Requirements

### Requirement: CRUD da paleta sincronizado com library_store

O modo de gerenciamento da paleta de snippets SHALL executar CRUD real via bridge Python, usando `library_store.py` com o caminho resolvido pela maquina ativa. O JavaScript do contrato visual MUST NOT persistir dados diretamente em arquivos nem manter uma biblioteca propria paralela.

#### Scenario: Adicionar snippet pela paleta persiste no store

- **WHEN** o usuario usa "+ Adicionar snippet" na paleta e confirma um codigo valido
- **THEN** a bridge salva o item via `library_store.py` no `library.json` da maquina ativa
- **AND** o item aparece imediatamente na paleta e nos dropdowns alimentados pela biblioteca

#### Scenario: Reabrir app preserva snippet da maquina

- **WHEN** o usuario adiciona um snippet, fecha o aplicativo e abre novamente com a mesma maquina ativa
- **THEN** o snippet continua disponivel na paleta dessa maquina
