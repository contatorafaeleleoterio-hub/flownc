## MODIFIED Requirements

### Requirement: Aba "Trocar código" com dois dropdowns pesquisáveis

A aba "Trocar código" SHALL exibir dois `QComboBox` pesquisáveis: **Código de origem** e **Trocar por**. Cada dropdown SHALL abrir com campo de busca, seção **"★ Frequentes"** (5 mais usados) e lista completa da biblioteca. Os dropdowns SHALL mostrar **só o código** como texto visível; a **descrição** SHALL aparecer apenas em **tooltip** (ao passar o mouse). O botão "+ Adicionar ao lote" SHALL ser habilitado somente quando **ambos** os campos estiverem preenchidos **e houver ao menos 1 programa marcado** no painel Programas. A aba SHALL ocupar **apenas a altura necessária** para os dois dropdowns e seus rótulos, sem vão vertical em excesso abaixo deles.

#### Scenario: Dropdown mostra só código, descrição no tooltip

- **WHEN** o usuário passa o mouse sobre um item no dropdown de origem
- **THEN** o tooltip exibe a descrição cadastrada do código; o texto visível do item é só o código

#### Scenario: Seção "★ Frequentes" presente

- **WHEN** o usuário abre um dos dropdowns
- **THEN** os 5 códigos mais usados aparecem no topo com a marcação "★"

#### Scenario: Botão habilitado só com origem e destino

- **WHEN** o usuário seleciona o código de origem mas não o destino
- **THEN** o botão "+ Adicionar ao lote" permanece desabilitado

#### Scenario: Botão exige programas marcados

- **WHEN** o usuário preenche origem e destino mas nenhum programa está marcado
- **THEN** o botão "+ Adicionar ao lote" permanece desabilitado com tooltip "Marque ao menos 1 programa"

#### Scenario: Botão habilitado com campos e programas

- **WHEN** o usuário seleciona origem e destino e há ao menos 1 programa marcado
- **THEN** o botão "+ Adicionar ao lote" fica habilitado

#### Scenario: Aba de troca sem vão vertical em excesso

- **WHEN** a aba "Trocar código" está ativa
- **THEN** a área da aba ocupa apenas a altura dos rótulos e dos dois dropdowns, sem espaço vazio extra abaixo
