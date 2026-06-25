## ADDED Requirements

### Requirement: Ações inline em edições órfãs (sem programas)

Quando uma edição em lote configurada não possuir programas associados (estado órfão), o cartão correspondente no app físico SHALL exibir um aviso indicando a ausência de programas acompanhado de dois botões inline de ação rápida:
1. **Atribuir marcados**: Associa imediatamente todos os programas atualmente marcados na Área de Trabalho a esta edição.
2. **Remover edição**: Exclui definitivamente a edição em lote.

#### Scenario: Atribuir marcados com sucesso
- **WHEN** o operador clica no botão "Atribuir marcados" em um cartão de edição órfã enquanto possui 3 arquivos selecionados na Área de Trabalho
- **THEN** a edição recebe a associação dos 3 arquivos correspondentes e sai do estado órfão

#### Scenario: Remover edição órfã
- **WHEN** o operador clica no botão "Remover edição" em um cartão de edição órfã
- **THEN** a edição correspondente é excluída do lote e o cartão desaparece da interface

## MODIFIED Requirements

### Requirement: Lista de Programas (ProgramListV4) no estilo Windows Explorer

A Área de Trabalho SHALL ser um Explorer denso de **linha única** por programa: checkbox · nome em mono · **chips de edição logo após o nome** · modificado · tamanho · editar (lápis). SHALL NOT haver caminho por linha (a pasta-fonte aparece uma vez no topo) nem ação de excluir na linha. A toolbar da Área de Trabalho SHALL NOT exibir botão global "Aplicar aos marcados". O **contador de seleção** SHALL viver no cabeçalho da tabela. As colunas Modificado/Tamanho SHALL se esconder em telas estreitas.

#### Scenario: Linha única densa sem botão aplicar global
- **WHEN** a Área de Trabalho é renderizada com programas importados
- **THEN** cada programa ocupa uma linha com checkbox, nome mono, chips após o nome, modificado, tamanho e ação Editar, e a toolbar da Área de Trabalho não exibe o botão global "Aplicar aos marcados"

#### Scenario: Contador de seleção no cabeçalho
- **WHEN** o usuário marca programas
- **THEN** o número de selecionados aparece no cabeçalho da tabela, sem barra de seleção própria

#### Scenario: Colunas escondem em tela estreita
- **WHEN** a janela fica estreita
- **THEN** as colunas Modificado e Tamanho se ocultam, preservando nome e chips
