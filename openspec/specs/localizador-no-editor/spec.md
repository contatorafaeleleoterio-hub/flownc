# localizador-no-editor

## Purpose

Define o localizador do editor: contagem por borda CNC, navegação e substituição.
## Requirements
### Requirement: Localizar código da biblioteca

O sistema SHALL oferecer um **dropdown pesquisável de "Código"** alimentado pela `library_store`. A contagem MUST usar `matcher.find_matches` (borda CNC), de modo que o número exibido seja idêntico ao que o Lote encontraria no mesmo arquivo.

#### Scenario: Contagem idêntica à do Lote

- **WHEN** o mesmo código é localizado no editor e processado pelo Lote no mesmo texto
- **THEN** a quantidade de ocorrências é a mesma

### Requirement: Varredura conta sem mover o cursor

O sistema SHALL, ao acionar a **Varredura**, contar as ocorrências do código escolhido no buffer em edição **sem mover o cursor de edição nem rolar o texto**. A contagem MUST usar `matcher.find_matches` (mesma semântica de **borda CNC** do motor de Lote), de modo que o número apresentado seja idêntico ao que o Lote encontraria. O resultado MUST exibir **"N encontrados"** e a **posição "i/N"** da ocorrência corrente.

#### Scenario: Contar sem deslocar a visão

- **WHEN** o usuário aciona a Varredura
- **THEN** o editor mostra "N encontrados" e "i/N" sem rolar o texto nem mover o cursor de edição

#### Scenario: Contagem idêntica à do Lote

- **WHEN** o mesmo código é varrido no editor e processado pelo Lote no mesmo texto
- **THEN** a quantidade de ocorrências é a mesma (mesma borda CNC de `find_matches`)

#### Scenario: Edição manual invalida a contagem

- **WHEN** o usuário edita o texto após uma varredura
- **THEN** a contagem exibida é marcada como desatualizada até uma nova varredura ser acionada

### Requirement: Navegação sob demanda entre ocorrências

O sistema SHALL ter botões **↑** (anterior) e **↓** (próximo) que rolam até a ocorrência ao serem clicados. A navegação MUST ser **circular** e MUST atualizar a posição "i/N" e o realce da ocorrência corrente.

#### Scenario: Próximo rola até a ocorrência

- **WHEN** o usuário clica em "↓"
- **THEN** o editor rola até a próxima ocorrência, destaca-a com realce mais forte e atualiza "i/N"

#### Scenario: Navegação circular na última ocorrência

- **WHEN** o usuário está na última ocorrência e clica em "↓"
- **THEN** o editor volta para a primeira ocorrência

### Requirement: Substituir em massa no buffer

O sistema SHALL oferecer um **dropdown "Substituir por"** (também da biblioteca) e a ação **"Substituir todos"**, que troca todas as ocorrências do código localizado pelo código de substituição **no buffer em edição** (sem tocar o disco). Após a substituição, o estado de alteração MUST ficar ativo (Salvar habilitado) e a contagem MUST refletir o novo conteúdo.

#### Scenario: Substituir todos de uma vez

- **WHEN** o usuário escolhe "Substituir por" e clica em "Substituir todos"
- **THEN** todas as ocorrências do código localizado são trocadas no buffer, Salvar fica habilitado e a contagem é recalculada

### Requirement: Contagem automática sem botão de varredura

O sistema SHALL recalcular automaticamente as ocorrências do código selecionado **sempre que**: o código for trocado no dropdown de localizar, o arquivo for trocado na faixa, ou o texto no buffer for editado. NÃO SHALL existir botão de "Varredura" ou estado "— encontrados" parado. O contador SHALL sempre refletir o estado atual do buffer.

#### Scenario: Trocar código reconta imediatamente

- **WHEN** o usuário seleciona um código diferente no dropdown de localizar
- **THEN** o contador "N encontrados" e a posição "i/N" são atualizados imediatamente sem clicar em nada

#### Scenario: Editar o buffer reconta

- **WHEN** o usuário digita texto no editor após uma localização ativa
- **THEN** o contador de ocorrências é recalculado automaticamente para refletir o buffer atualizado

#### Scenario: Trocar arquivo reconta

- **WHEN** o usuário clica em outro arquivo na faixa de arquivos
- **THEN** o contador "N encontrados" é recalculado para o novo arquivo com o mesmo código selecionado

### Requirement: Realce de todas as ocorrências no editor

O sistema SHALL realçar **todas as ocorrências** do código localizado no texto com cor `COLOR_OCCURRENCE` (amarelo). A ocorrência corrente SHALL ter realce distinto mais forte (`COLOR_OCCURRENCE_CURRENT`). O realce SHALL ser implementado via `QSyntaxHighlighter`.

#### Scenario: Todas as ocorrências realçadas

- **WHEN** o usuário seleciona um código no dropdown de localizar
- **THEN** todas as ocorrências no texto ficam realçadas em amarelo; a corrente fica com realce mais forte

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

