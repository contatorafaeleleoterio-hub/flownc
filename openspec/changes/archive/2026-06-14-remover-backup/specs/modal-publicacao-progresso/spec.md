## MODIFIED Requirements

### Requirement: Tela de resultado da publicação

Ao concluir com sucesso, o modal SHALL exibir: "Publicado ✓", resumo do que foi feito (N trocas em M
programas) e botões **"Ver no Histórico"** e **"OK — novo lote"**. O modal NOT SHALL exibir caminho
de backup (o backup foi removido do app). Clicar em "OK — novo lote" SHALL fechar o modal e limpar a
lista de edições na tela Lote.

#### Scenario: Resultado não cita backup

- **WHEN** a publicação conclui com sucesso
- **THEN** o modal exibe o resumo e a confirmação da conferência dupla, sem nenhum caminho de backup

#### Scenario: "OK — novo lote" limpa a lista de edições

- **WHEN** o usuário clica em "OK — novo lote"
- **THEN** o modal fecha e a lista de edições na tela Lote é limpa (pronta para novo lote)

#### Scenario: "Ver no Histórico" navega para tela Histórico

- **WHEN** o usuário clica em "Ver no Histórico"
- **THEN** o modal fecha e o rail navega para a tela Histórico, que exibe a publicação recém-feita no topo

### Requirement: Falha de publicação não deixa arquivos corrompidos

O sistema SHALL, em caso de falha durante a publicação, garantir que nenhum arquivo fique parcial ou
corrompido — a gravação é **atômica** (arquivo temporário + troca) com **conferência dupla SHA-256**,
então cada programa fica 100% no conteúdo antigo OU no novo. O modal SHALL mostrar mensagem de erro
clara ("arquivo em uso", "falha de rede", etc.) e SHALL NOT silenciar a falha. Não há backup a
preservar nem a citar.

#### Scenario: Falha exibe mensagem sem corromper arquivos

- **WHEN** um erro de gravação ocorre durante a publicação (ex.: arquivo em uso)
- **THEN** o modal exibe mensagem de erro clara, o arquivo afetado permanece no conteúdo original íntegro e o modal não fecha silenciosamente
