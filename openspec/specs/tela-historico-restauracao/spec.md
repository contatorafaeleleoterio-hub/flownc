# tela-historico-restauracao Specification

## Purpose
TBD - created by archiving change plano-execucao-mockup-v4. Update Purpose after archive.
## Requirements
### Requirement: Tela Histórico lista publicações passadas
O sistema SHALL implementar a tela Histórico como uma **lista cronológica reversa** (mais recente no topo) de publicações. Cada linha SHALL exibir: **quando** (data/hora), resumo (contendo a contagem de edições, substituições/trocas realizadas, renomeações de arquivo feitas, e número de programas afetados, ex.: "3 edições · 11 trocas, 2 renomeações em 5 programas"), caminho do **backup** criado e qual **configuração** estava ativa.

#### Scenario: Linha do histórico mostra contagem de renomeações
- **WHEN** uma publicação que incluiu renomeação de arquivos é listada no histórico
- **THEN** a linha correspondente no histórico exibe a contagem de renomeações efetuadas (ex: "X renomeações") no resumo da publicação

### Requirement: Restaurar originais por publicação

Cada linha do histórico SHALL ter o botão **"↩ Restaurar originais"**. Ao clicar, o sistema SHALL: (1) pedir confirmação, (2) criar um **novo backup dos arquivos atuais** antes de restaurar e (3) restaurar os arquivos da publicação escolhida a partir do backup associado. Restaurar SHALL ter fallback: se o backup não existir, o botão SHALL ser desabilitado com tooltip de aviso.

#### Scenario: Confirmar restauração cria backup dos atuais primeiro

- **WHEN** o usuário confirma a restauração de uma publicação passada
- **THEN** o sistema primeiro cria um backup versionado dos arquivos atuais e depois restaura os originais do backup da publicação escolhida

#### Scenario: Botão desabilitado se backup não encontrado

- **WHEN** o backup associado a uma linha do histórico não existe mais no disco
- **THEN** o botão "↩ Restaurar originais" dessa linha está desabilitado com tooltip "backup não encontrado"

#### Scenario: Restauração aparece no histórico

- **WHEN** uma restauração é concluída com sucesso
- **THEN** uma nova linha é adicionada ao Histórico indicando a restauração (para rastreabilidade completa)

