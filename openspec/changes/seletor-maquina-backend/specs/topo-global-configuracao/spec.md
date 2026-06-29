## MODIFIED Requirements

### Requirement: Barra de topo global persistente

O sistema SHALL exibir a barra de topo global em todas as telas e SHALL incluir o seletor de maquina ativo definido pelo contrato visual, mantendo a logo oficial e os controles globais existentes.

#### Scenario: Topo exibe maquina ativa

- **WHEN** o aplicativo inicia
- **THEN** o topo exibe a maquina ativa persistida no seletor de maquina

### Requirement: Seletor de maquina com efeito real

O seletor de maquina SHALL listar as maquinas cadastradas, permitir selecionar a maquina ativa e expor a acao de adicionar maquina. A selecao SHALL persistir `active_machine_id` e recarregar o contexto operacional da UI.

#### Scenario: Selecionar maquina troca contexto

- **WHEN** o operador escolhe "Centro Romi D800" no seletor de maquina
- **THEN** o app persiste essa maquina como ativa
- **AND** a biblioteca, modelos e preferencias exibidos passam a ser os desse perfil

#### Scenario: Adicionar maquina pelo topo

- **WHEN** o operador usa a acao "+ Adicionar maquina" e confirma um nome valido
- **THEN** o sistema cria o novo perfil, seleciona a maquina criada e atualiza a lista do seletor

#### Scenario: Falha de criacao aparece sem quebrar UI

- **WHEN** a criacao de maquina falha por nome invalido ou duplicado
- **THEN** o sistema mostra a mensagem de erro no fluxo do seletor sem mudar a maquina ativa

### Requirement: Estado inicial da Web UI inclui maquinas

A bridge SHALL enviar no estado inicial a lista de maquinas, o `activeMachineId` e os dados operacionais ja resolvidos para a maquina ativa.

#### Scenario: Estado inicial contem maquinas

- **WHEN** a Web UI chama `getState()` ao iniciar
- **THEN** o JSON contem `machines`, `activeMachineId`, biblioteca/snippets e modelos correspondentes a maquina ativa
