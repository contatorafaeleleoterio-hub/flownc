# localizador-no-editor Specification

## REMOVED Requirements

### Requirement: Substituir um a um com confirmação
**Reason**: Descontinuado em favor do botão "Substituir" integrado na própria barra de busca única, que simplifica o fluxo de substituição pontual sem o uso de caixas de diálogo ou barras de confirmação adicionais.
**Migration**: Usar a barra única compacta, navegando pelas ocorrências com as setas e clicando no botão "Substituir" para trocar a corrente e avançar.

### Requirement: Toolbar do editor em 3 grupos
**Reason**: Reorganizado para unificar o Localizar e o Substituir em uma barra compacta contínua no estilo de IDEs modernas, e mover a inserção de bloco para uma área separada no layout.
**Migration**: Usar a nova barra única compacta e a área separada do botão "Inserir bloco".

## ADDED Requirements

### Requirement: Barra única compacta de busca e substituição
O sistema SHALL integrar Localizar e Substituir em uma única barra de ferramentas compacta colada acima ou abaixo do editor, contendo os campos de busca e substituição lado a lado, juntamente com o indicador de ocorrência corrente e total (`n/N`), setas de navegação anterior/próxima, botão de "Substituir" (atual) e "Substituir todos".

#### Scenario: Visualizar barra única de busca
- **WHEN** o usuário abre o editor de arquivos
- **THEN** a barra única de busca/substituição é exibida com os campos e controles integrados, no layout de linha única compacta

### Requirement: Substituição pontual e avanço integrados
O sistema SHALL permitir que o operador substitua apenas a ocorrência corrente atualmente selecionada e em foco no editor. Ao clicar no botão "Substituir", a ocorrência corrente é substituída pelo texto de destino e o foco da navegação avança automaticamente para a próxima ocorrência (atualizando o realce e a contagem `n/N`).

#### Scenario: Substituir ocorrência atual e avançar
- **WHEN** o usuário clica no botão "Substituir" com ocorrências localizadas
- **THEN** a ocorrência corrente é alterada, o foco muda para a próxima e o indicador exibe a nova posição

### Requirement: Área separada para Inserir Bloco
O sistema SHALL expor o botão de "➕ Inserir bloco" em uma área visual separada das ferramentas de busca e substituição (ex.: em uma barra de ferramentas superior junto com o Voltar e o Salvar, ou barra de controle própria), evitando sobreposição ou poluição das ferramentas de busca/substituição do buffer.

#### Scenario: Inserir bloco fora da barra de busca
- **WHEN** o editor é exibido
- **THEN** o botão "Inserir bloco" é renderizado fora da barra única de busca e substituição
