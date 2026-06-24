## MODIFIED Requirements

### Requirement: Compositor com duas abas

O Editor de Lote SHALL viver no **topo central** da tela e apresentar **quatro abas segmented sempre visíveis**: **Substituir · Inserir · Renomear · Remover** (padrão Substituir). Só a área de campos abaixo das abas SHALL trocar. O botão **"Adicionar edição aos arquivos"** SHALL ficar em **linha própria, alinhado à esquerda, abaixo dos campos** (separado por divisória pontilhada), com dica dinâmica ("Será aplicada aos N programas marcados"). O botão SHALL habilitar somente com os campos obrigatórios da aba ativa preenchidos **e** ≥1 programa marcado.

#### Scenario: Quatro abas segmented sempre presentes
- **WHEN** a tela Lote é aberta
- **THEN** o Editor de Lote no topo exibe as abas Substituir, Inserir, Renomear e Remover, com Substituir ativa por padrão

#### Scenario: Botão em linha própria com dica
- **WHEN** os campos da aba ativa estão preenchidos e há ≥1 programa marcado
- **THEN** "Adicionar edição aos arquivos" habilita, em linha própria à esquerda, com a dica "Será aplicada aos N programas marcados"

#### Scenario: Editor atenuado sem fila
- **WHEN** não há programas na área de trabalho
- **THEN** o corpo do Editor de Lote entra em await-import (atenuado) com dica âmbar "Importe programas para começar"

### Requirement: Lote de edições como lista de cartões numerados

As edições montadas SHALL ser representadas como **chips na linha de cada programa** (não como lista separada de cartões numerados). Não SHALL existir "lista de alterações" em lugar nenhum: a lista é a coluna de chips dentro de cada programa. Cada chip SHALL ter ícone + palavra da ação, cor por operação, e SHALL ser clicável para abrir a gaveta de detalhe inline com de→para e ✕ para desfazer apenas aquela edição.

#### Scenario: Edição vira chip na linha
- **WHEN** o usuário clica "Adicionar edição aos arquivos" com programas marcados
- **THEN** a edição aparece como chip na linha de cada programa marcado, sem criar cartão numerado separado

#### Scenario: Detalhe e desfazer por chip
- **WHEN** o usuário clica num chip
- **THEN** abre a gaveta de detalhe inline com o de→para e um ✕ que desfaz apenas aquela edição e atualiza o contador
