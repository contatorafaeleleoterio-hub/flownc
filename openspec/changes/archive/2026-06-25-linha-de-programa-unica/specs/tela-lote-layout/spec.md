## MODIFIED Requirements

### Requirement: Lista de Programas (ProgramListV4) no estilo Windows Explorer

A Área de Trabalho SHALL ser um Explorer denso de **linha única** por programa: checkbox · nome em mono · **chips de edição logo após o nome** · modificado · tamanho · editar (lápis). SHALL NOT haver caminho por linha (a pasta-fonte aparece uma vez no topo) nem ação de excluir na linha. A toolbar da Área de Trabalho SHALL NOT exibir botão global "Aplicar aos marcados". O **contador de seleção** SHALL viver no cabeçalho da tabela. As colunas Modificado/Tamanho SHALL se esconder em telas estreitas. O componente de linha de programa SHALL ser unificado e reutilizado em diferentes visualizações (Área de Trabalho, acordeão de edição e verificação) com estados/propriedades adaptáveis.

#### Scenario: Linha única densa sem botão aplicar global
- **WHEN** a Área de Trabalho é renderizada com programas importados
- **THEN** cada programa ocupa uma linha com checkbox, nome mono, chips após o nome, modificado, tamanho e ação Editar, e a toolbar da Área de Trabalho não exibe o botão global "Aplicar aos marcados"

#### Scenario: Colunas escondem em tela estreita
- **WHEN** a janela fica estreita
- **THEN** as colunas Modificado e Tamanho se ocultam, preservando nome e chips
