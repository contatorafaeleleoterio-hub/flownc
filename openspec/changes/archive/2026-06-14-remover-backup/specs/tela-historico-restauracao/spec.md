## MODIFIED Requirements

### Requirement: Tela Histórico lista publicações passadas

O sistema SHALL implementar a tela Histórico como uma **lista cronológica reversa** (mais recente no
topo) de publicações. Cada linha SHALL exibir: **quando** (data/hora), resumo ("2 edições · 11
trocas em 5 programas") e qual **configuração** estava ativa. A linha NOT SHALL exibir caminho de
backup (o backup foi removido do app).

#### Scenario: Publicação recente aparece no topo

- **WHEN** o usuário clica em "Ver no Histórico" após uma publicação
- **THEN** a publicação recém-feita aparece no topo da lista com data/hora, resumo e configuração usada

#### Scenario: Tela vazia exibe estado vazio

- **WHEN** nunca houve nenhuma publicação
- **THEN** a tela Histórico exibe ícone + texto-guia (nunca tela morta)

## REMOVED Requirements

### Requirement: Restaurar originais por publicação

**Reason**: O "↩ Restaurar originais" dependia da pasta de backup, que foi removida do app. Sem
backup não há de onde restaurar.
**Migration**: A recuperação de originais passa a ser feita pelo backup mantido fora do app (PC dos
programadores). O Histórico vira um registro cronológico das publicações, sem ação de restaurar.
