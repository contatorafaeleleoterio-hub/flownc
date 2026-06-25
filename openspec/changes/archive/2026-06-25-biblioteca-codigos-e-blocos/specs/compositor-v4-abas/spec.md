## ADDED Requirements

### Requirement: Autocomplete em combos de código

O compositor de lote SHALL equipar os combos de entrada de código (`CodeCombo`) com autocompletar (`QCompleter`) utilizando a biblioteca operacional correspondente.
- A aba "Substituir" e o input de "Remover" usam autocomplete apenas com códigos simples.
- A aba "Inserir bloco" usa autocomplete contendo apenas os blocos cadastrados.

#### Scenario: Autocomplete sugere códigos cadastrados
- **WHEN** o usuário clica e digita "M" na aba Substituir no campo "De"
- **THEN** o sistema exibe um popup com sugestões de códigos cadastrados que começam com "M" (ex: M08, M09)

### Requirement: Cadastro rápido de novos códigos pelo Compositor

Se o usuário digitar um código que não existe na biblioteca operacional, o combo SHALL oferecer a opção de cadastrar esse código diretamente na biblioteca. O cadastro SHALL validar o formato (SHALL conter apenas letras CNC válidas seguidas de números; não SHALL permitir caracteres especiais ou lixo).

#### Scenario: Cadastrar novo código válido
- **WHEN** o usuário digita "G99" no campo de Substituir e seleciona a opção "Salvar na biblioteca"
- **THEN** o código "G99" é gravado em `library.json` e passa a constar no autocomplete dos combos

#### Scenario: Impedir cadastro de formato inválido
- **WHEN** o usuário digita "INVALID_CODE" e tenta salvar
- **THEN** o sistema recusa a gravação exibindo um aviso de erro e não insere o registro na biblioteca

## MODIFIED Requirements

### Requirement: Aba "Trocar código" com dois dropdowns pesquisáveis

A aba "Substituir" (anteriormente "Trocar código") SHALL exibir dois combos editáveis baseados em `CodeCombo` para **De (código atual)** e **Para (novo código)**. Cada dropdown SHALL permitir busca por digitação, autocomplete integrado via `QCompleter` e tooltip contendo a descrição dos códigos cadastrados ao passar o mouse. O botão "Adicionar edição aos arquivos" SHALL ser habilitado apenas quando ambos os campos estiverem preenchidos e houver ao menos 1 programa marcado.

#### Scenario: Digitação livre com autocomplete
- **WHEN** o usuário ativa o campo "De" e digita um caractere
- **THEN** o combo permite a digitação livre e filtra a lista de sugestões do autocomplete com base na entrada do usuário
