## ADDED Requirements

### Requirement: Perfis de maquina isolados

O sistema SHALL representar cada maquina CNC como um perfil isolado, com identificador estavel (`machine_id`/slug) e nome de exibicao livre. O perfil MUST armazenar biblioteca operacional, modelos/configuracoes salvas e preferencias em uma pasta propria sob `data/maquinas/<machine_id>/`. Dados operacionais de uma maquina MUST NOT ser compartilhados implicitamente com outra maquina.

#### Scenario: Criar maquina cria arvore isolada

- **WHEN** o operador cria a maquina "Centro Romi D800"
- **THEN** o sistema cria um `machine_id` seguro para Windows e prepara `data/maquinas/<machine_id>/library.json`, `settings.json` e `presets/` para uso exclusivo dessa maquina

#### Scenario: Maquinas nao compartilham biblioteca

- **WHEN** o operador adiciona um snippet na maquina "Torno Nardini" e troca para "Centro Romi D800"
- **THEN** o snippet adicionado no Torno Nardini nao aparece na biblioteca operacional do Centro Romi D800

### Requirement: Indice de maquinas e maquina ativa persistida

O sistema SHALL persistir um indice em `data/maquinas/index.json` contendo a lista de maquinas cadastradas, seus nomes de exibicao, seus slugs e a maquina ativa. Ao iniciar o app, o sistema MUST restaurar a ultima maquina ativa valida; se ela nao existir mais, MUST escolher uma maquina existente e reportar aviso operacional.

#### Scenario: Maquina ativa sobrevive ao reinicio

- **WHEN** o operador seleciona "Centro Romi D800" e fecha o aplicativo
- **THEN** ao abrir novamente o FlowNC, "Centro Romi D800" permanece como maquina ativa

#### Scenario: Maquina ativa inexistente gera fallback seguro

- **WHEN** o indice aponta para uma maquina ativa que nao existe no disco
- **THEN** o sistema seleciona uma maquina valida existente, nao apaga dados e informa o problema ao usuario

### Requirement: Slug seguro e bloqueio de duplicidade

O sistema SHALL gerar slugs seguros para nomes de maquina, evitando caracteres invalidos no Windows, nomes reservados e duplicidade. Criar uma maquina cujo slug ja exista MUST falhar com mensagem clara, sem sobrescrever a pasta existente.

#### Scenario: Nome duplicado nao sobrescreve maquina existente

- **WHEN** ja existe a maquina "Torno Nardini" e o operador tenta criar outra com o mesmo nome
- **THEN** a criacao e bloqueada e nenhuma pasta existente e sobrescrita

### Requirement: Migracao inicial idempotente de dados globais

Na primeira execucao apos esta mudanca, se `data/maquinas/index.json` ainda nao existir, o sistema SHALL criar o perfil inicial `Torno Nardini` e copiar os dados globais legados para ele. A migracao MUST ser idempotente: executar mais de uma vez nao duplica maquinas nem sobrescreve dados ja migrados.

#### Scenario: Primeira execucao migra biblioteca e modelos

- **WHEN** existem `data/library.json` e arquivos em `data/presets/`, mas nao existe `data/maquinas/index.json`
- **THEN** o sistema cria `data/maquinas/torno-nardini/`, copia a biblioteca e copia os presets para o perfil inicial

#### Scenario: Segunda execucao nao duplica migracao

- **WHEN** a migracao ja foi executada e o aplicativo inicia novamente
- **THEN** nenhuma maquina duplicada e criada e arquivos do perfil existente nao sao sobrescritos silenciosamente

#### Scenario: Legado malformado e preservado

- **WHEN** um arquivo legado JSON esta malformado durante a migracao
- **THEN** o arquivo original permanece intacto, o sistema registra/expõe erro operacional e nao declara a migracao como sucesso silencioso

### Requirement: Troca de maquina protege lote em andamento

O sistema SHALL impedir a troca de maquina ativa quando houver programas importados, edicoes planejadas ou estado operacional pendente que possa misturar contexto de maquinas. Enquanto nao houver confirmacao explicita no contrato visual, a bridge MUST recusar a troca e informar que o operador precisa limpar/concluir o lote atual.

#### Scenario: Troca bloqueada com lote pendente

- **WHEN** ha programas importados ou edicoes planejadas no lote
- **AND** o operador tenta selecionar outra maquina
- **THEN** a maquina ativa nao muda e o sistema informa que o lote atual deve ser concluido ou limpo antes da troca
