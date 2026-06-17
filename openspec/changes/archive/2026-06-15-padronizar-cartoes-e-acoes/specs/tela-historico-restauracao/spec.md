## MODIFIED Requirements

### Requirement: Tela Histórico lista publicações passadas
O sistema SHALL implementar a tela Histórico como uma **lista cronológica reversa** (mais recente no topo) de publicações. Cada linha SHALL exibir: **quando** (data/hora), resumo (contendo a contagem de edições, substituições/trocas realizadas, renomeações de arquivo feitas, e número de programas afetados, ex.: "3 edições · 11 trocas, 2 renomeações em 5 programas"), caminho do **backup** criado e qual **configuração** estava ativa.

#### Scenario: Linha do histórico mostra contagem de renomeações
- **WHEN** uma publicação que incluiu renomeação de arquivos é listada no histórico
- **THEN** a linha correspondente no histórico exibe a contagem de renomeações efetuadas (ex: "X renomeações") no resumo da publicação
