# compositor-v4-abas Specification

> ⚠ **DESATUALIZADO EM DOIS NÍVEIS — não usar como referência.**
>
> **1. O conteúdo:** descreve o compositor com 2 abas (estado até 2026-06-15). O redesign (`mockup-redesign-lote`) elevou para 4 abas: Substituir código · Inserir bloco · Renomear programa · Remover código.
>
> **2. A própria correção prometida acima também caiu (04/08/2026).** As 4 abas tratam as quatro ações como pares. Elas não são: **substituir código é a ação central do produto** — a mais usada de longe, a que efetivamente transforma o programa, e a **irrevogável sem rastro**. As outras três existem ao redor dela (`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` §3.4, `12-FUNCOES-DO-SISTEMA.md` #1). Qualquer redesign futuro parte daí, não da paridade entre abas.
>
> Antes de retomar esta spec, ler `14-ROTINA-REAL-DO-OPERADOR.md` §2 e §3 e as decisões `08-DECISOES.md` `#18`–`#22`.

## Purpose
TBD - created by archiving change plano-execucao-mockup-v4. Update Purpose after archive.
## Requirements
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

### Requirement: Aba "Trocar código" com dois dropdowns pesquisáveis

A aba "Substituir" (anteriormente "Trocar código") SHALL exibir dois combos editáveis baseados em `CodeCombo` para **De (código atual)** e **Para (novo código)**. Cada dropdown SHALL permitir busca por digitação, autocomplete integrado via `QCompleter` e tooltip contendo a descrição dos códigos cadastrados ao passar o mouse. O botão "Adicionar edição aos arquivos" SHALL ser habilitado apenas quando ambos os campos estiverem preenchidos e houver ao menos 1 programa marcado.

#### Scenario: Digitação livre com autocomplete
- **WHEN** o usuário ativa o campo "De" e digita um caractere
- **THEN** o combo permite a digitação livre e filtra a lista de sugestões do autocomplete com base na entrada do usuário

### Requirement: Opção explícita "✕ Remover" no dropdown de destino

O dropdown "Trocar por" SHALL incluir o item especial **"✕ Remover (sem código)"** como primeira opção. Ao selecioná-la, o botão de destino SHALL exibir visual vermelho com texto "✕ remover". A opção "destino vazio" NOT SHALL ser interpretada como remoção — apenas a escolha explícita de "✕ Remover" configura o cartão como remoção.

#### Scenario: Selecionar "✕ Remover" exibe visual vermelho

- **WHEN** o usuário seleciona "✕ Remover (sem código)" no dropdown de destino
- **THEN** o dropdown exibe visual vermelho com "✕ remover" e o botão "+ Adicionar ao lote" fica habilitado

#### Scenario: Destino vazio não cria edição de remoção

- **WHEN** o usuário seleciona apenas a origem e tenta adicionar ao lote sem destino
- **THEN** o botão "+ Adicionar ao lote" permanece desabilitado (não cria edição)

### Requirement: Lote de edições como lista de cartões numerados

As edições montadas SHALL ser representadas como **chips na linha de cada programa** (não como lista separada de cartões numerados). Não SHALL existir "lista de alterações" em lugar nenhum: a lista é a coluna de chips dentro de cada programa. Cada chip SHALL ter ícone + palavra da ação, cor por operação, e SHALL ser clicável para abrir a gaveta de detalhe inline com de→para e ✕ para desfazer apenas aquela edição.

#### Scenario: Edição vira chip na linha
- **WHEN** o usuário clica "Adicionar edição aos arquivos" com programas marcados
- **THEN** a edição aparece como chip na linha de cada programa marcado, sem criar cartão numerado separado

#### Scenario: Detalhe e desfazer por chip
- **WHEN** o usuário clica num chip
- **THEN** abre a gaveta de detalhe inline com o de→para e um ✕ que desfaz apenas aquela edição e atualiza o contador

### Requirement: Destaque âmbar para conflitos

O sistema SHALL detectar conflito quando **dois cartões têm o mesmo código de origem**. Cartões em conflito SHALL ficar âmbar com ícone "▲ Conflito". O chip do painel SHALL mostrar "⚠ N conflitos" quando houver ao menos um.

#### Scenario: Dois cartões com mesma origem detectam conflito

- **WHEN** o usuário adiciona dois cartões que compartilham o mesmo código de origem
- **THEN** ambos os cartões ficam âmbar com "▲ Conflito" e o chip exibe "⚠ 1 conflito"

### Requirement: CTA "Conferir lote →" habilitado com condições

O sistema SHALL exibir o botão laranja **"Conferir lote →"** no rodapé da lista de edições com o subtítulo "varre os programas e mostra os números reais — nada é gravado". O botão SHALL ser desabilitado se não houver edições **ou** se **alguma edição estiver sem programas** no seu conjunto. O tooltip do botão desabilitado SHALL explicar o que falta.

#### Scenario: CTA desabilitado sem edições

- **WHEN** a lista de edições está vazia
- **THEN** o botão "Conferir lote →" está desabilitado com tooltip "Adicione ao menos uma edição"

#### Scenario: CTA desabilitado com edição sem programas

- **WHEN** há edições mas alguma ficou com 0 programas no conjunto dela
- **THEN** o botão "Conferir lote →" está desabilitado com tooltip indicando a edição sem programas

#### Scenario: CTA habilitado com todas as edições com programas

- **WHEN** há ao menos uma edição e todas têm ≥1 programa no conjunto
- **THEN** o botão "Conferir lote →" está habilitado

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

