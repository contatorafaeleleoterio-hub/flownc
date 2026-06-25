## ADDED Requirements

### Requirement: Divisão da biblioteca em Códigos simples e Blocos

A tela dedicada de Códigos SHALL dividir visualmente os itens cadastrados em duas seções/tabelas independentes com base na presença de bloco (`tem_bloco`):
1. **Códigos Simples**: Códigos isolados para substituição e remoção.
2. **Blocos de Código**: Sequências de linhas ou modelos reutilizáveis para inserção.

#### Scenario: Visualização de duas seções
- **WHEN** o usuário abre a tela Códigos
- **THEN** o sistema exibe duas tabelas distintas ("Códigos simples" e "Blocos de código") correspondentes aos registros existentes

### Requirement: Edição de código cadastrado na biblioteca

O sistema SHALL permitir que o operador edite as informações de um código ou bloco existente. Cada linha das tabelas da biblioteca SHALL exibir um botão Editar (`ActionButton("edit")`). Ao ser clicado, ele SHALL abrir o diálogo `_AddCodeDialog` pré-preenchido com os dados atuais.

#### Scenario: Edição bem-sucedida de código simples
- **WHEN** o usuário clica no botão Editar de uma linha, altera a descrição no diálogo e confirma
- **THEN** o registro é atualizado no banco de dados e a nova descrição passa a ser exibida na lista imediatamente

## MODIFIED Requirements

### Requirement: Tela Códigos como página dedicada

O sistema SHALL implementar a biblioteca de códigos como uma **tela dedicada** (não modal), acessível pelo rail. A tela SHALL exibir a lista de todos os códigos cadastrados divididos em duas seções (Códigos simples e Blocos), com **código**, **descrição** e **ações** (Editar e Excluir) em cada linha, além de um campo de **busca** global (por código ou descrição), contador "N cadastrados" e botão **"+ Adicionar código"**.

#### Scenario: Tela acessível pelo rail
- **WHEN** o usuário clica em "Códigos" no rail
- **THEN** a tela Códigos é exibida com a lista de todos os códigos dividida em duas seções

#### Scenario: Busca filtra globalmente
- **WHEN** o usuário digita "M8" no campo de busca
- **THEN** o sistema filtra simultaneamente as seções de códigos simples e blocos, mantendo apenas itens cujos códigos ou descrições contêm "M8"

### Requirement: Exclusão com botão de ação padronizado (lixeira)

Na tela de biblioteca de códigos, cada linha cadastrada SHALL apresentar os botões de ação padronizados: um botão de Editar ("edit") e um botão de excluir do tipo "del" (lixeira vermelha).

#### Scenario: Botões de ação na linha do código
- **WHEN** a biblioteca de códigos é exibida
- **THEN** cada linha apresenta os botões de Editar e Excluir lado a lado
