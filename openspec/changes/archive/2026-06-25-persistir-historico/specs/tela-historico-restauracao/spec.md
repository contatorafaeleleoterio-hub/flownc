# tela-historico-restauracao Specification

## ADDED Requirements

### Requirement: Persistência do histórico de publicações
O sistema SHALL persistir a lista de publicações passadas de forma atômica em um arquivo JSON local (`history.json`).

#### Scenario: Carrega histórico existente ao iniciar
- **WHEN** o aplicativo inicializa e o arquivo `history.json` com conteúdo válido estiver presente no diretório de dados
- **THEN** as entradas de histórico passadas são carregadas e disponibilizadas para exibição na tela de Histórico

#### Scenario: Trata falhas de leitura silenciosamente
- **WHEN** o arquivo `history.json` estiver ausente, vazio ou corrompido durante a inicialização
- **THEN** o sistema inicializa silenciosamente com uma lista vazia de histórico, sem exibir mensagens de erro ao operador nem travar o aplicativo

#### Scenario: Grava novo evento no histórico
- **WHEN** uma publicação é concluída com sucesso no lote
- **THEN** os dados da nova publicação (data/hora, configuração, contagem de edições, programas, trocas, blocos e renomeados) são persistidos imediatamente e de forma atômica no arquivo `history.json`
