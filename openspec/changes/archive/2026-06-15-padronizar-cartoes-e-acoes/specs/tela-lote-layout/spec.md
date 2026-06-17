## ADDED Requirements

### Requirement: Lista de Programas (ProgramListV4) no estilo Windows Explorer
A lista de programas no painel da esquerda (ProgramListV4) SHALL ser organizada em colunas no estilo do Windows Explorer (Nome, Tamanho, Data de Modificação). As ações associadas a cada arquivo na lista SHALL ser "Editar" (que substitui o antigo "Abrir") e SHALL NOT haver ação de "Excluir" (lixeira) diretamente na lista de arquivos.

#### Scenario: Visualização da lista estilo Explorer
- **WHEN** a lista de programas é renderizada
- **THEN** ela exibe colunas detalhadas de Nome, Tamanho e Data de Modificação para cada arquivo

#### Scenario: Ação de arquivo na lista de programas
- **WHEN** o usuário passa o mouse ou interage com um arquivo na lista
- **THEN** ele vê a ação "Editar" e nenhuma ação "Excluir" está presente
