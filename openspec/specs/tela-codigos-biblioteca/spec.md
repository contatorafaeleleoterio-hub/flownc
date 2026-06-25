# tela-codigos-biblioteca Specification

## Purpose
TBD - created by archiving change plano-execucao-mockup-v4. Update Purpose after archive.
## Requirements
### Requirement: Tela Códigos como página dedicada

O sistema SHALL implementar a biblioteca de códigos como uma **tela dedicada** (não modal), acessível pelo rail. A tela SHALL exibir a lista de todos os códigos cadastrados divididos em duas seções (Códigos simples e Blocos), com **código**, **descrição** e **ações** (Editar e Excluir) em cada linha, além de um campo de **busca** global (por código ou descrição), contador "N cadastrados" e botão **"+ Adicionar código"**.

#### Scenario: Tela acessível pelo rail
- **WHEN** o usuário clica em "Códigos" no rail
- **THEN** a tela Códigos é exibida com a lista de todos os códigos dividida em duas seções

#### Scenario: Busca filtra globalmente
- **WHEN** o usuário digita "M8" no campo de busca
- **THEN** o sistema filtra simultaneamente as seções de códigos simples e blocos, mantendo apenas itens cujos códigos ou descrições contêm "M8"

### Requirement: Adicionar código com suporte a bloco

O botão "+ Adicionar código" SHALL abrir um formulário com campos: **código** (obrigatório), **descrição** (obrigatório) e — opcional — **bloco de linhas** (textarea). Códigos com bloco SHALL ser marcados com a tag **"bloco"** na lista e SHALL estar disponíveis como **modelos reutilizáveis** nas funcionalidades "Inserir bloco" do compositor e do editor.

#### Scenario: Adicionar código simples

- **WHEN** o usuário preenche código e descrição e confirma
- **THEN** o novo código aparece na lista e fica disponível nos dropdowns de todos os painéis

#### Scenario: Código com bloco ganha tag "bloco"

- **WHEN** o usuário adiciona um código com o campo bloco preenchido
- **THEN** o código aparece na lista com a tag "bloco" e está disponível como modelo nos inseridores de bloco

### Requirement: Todos os dropdowns do app alimentados pela biblioteca

Os dropdowns de origem, destino, localizar, substituir e âncoras de bloco em **todas as telas** SHALL ser alimentados pela mesma `library_store`. Qualquer código adicionado ou editado na tela Códigos SHALL refletir imediatamente nos dropdowns de todas as outras telas.

#### Scenario: Código novo aparece imediatamente nos dropdowns

- **WHEN** o usuário adiciona um código na tela Códigos e volta para a tela Lote
- **THEN** o novo código aparece no dropdown de origem do compositor

### Requirement: Exclusão com botão de ação padronizado (lixeira)

Na tela de biblioteca de códigos, cada linha cadastrada SHALL apresentar os botões de ação padronizados: um botão de Editar ("edit") e um botão de excluir do tipo "del" (lixeira vermelha).

#### Scenario: Botões de ação na linha do código
- **WHEN** a biblioteca de códigos é exibida
- **THEN** cada linha apresenta os botões de Editar e Excluir lado a lado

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

