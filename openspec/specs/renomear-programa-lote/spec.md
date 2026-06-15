# renomear-programa-lote Specification

## Purpose
TBD - created by archiving change renomear-programa-lote. Update Purpose after archive.
## Requirements
### Requirement: Aba "Renomear programa" no compositor

O compositor da tela Lote SHALL oferecer um terceiro tipo de edição, "✎ Renomear programa", ao lado de "Trocar código" e "Inserir bloco", para renomear o arquivo de um programa CNC no disco. A aba SHALL conter: campo "Prefixo" (texto livre, opcional), campo "Começar em Nº" (inteiro, padrão 1), exibição do programa selecionado e campo "Novo nome do arquivo" pré-preenchido com `prefixo + número` e a extensão original exibida ao lado (fixa). A renomeação SHALL alterar apenas o nome do arquivo, preservando a extensão original e o conteúdo interno.

#### Scenario: Trocar para a aba de renomear

- **WHEN** o operador clica na aba "✎ Renomear programa"
- **THEN** o compositor exibe os campos de prefixo, número inicial, programa selecionado e novo nome, e o botão "+ Adicionar ao lote" passa a refletir as regras da renomeação

#### Scenario: Nome sugerido reflete prefixo e número

- **WHEN** o operador define prefixo "P" e número inicial 1 e marca um programa
- **THEN** o campo "Novo nome do arquivo" mostra "P1" com a extensão original do programa marcado ao lado

### Requirement: Dinâmica de 1 programa por vez com auto-incremento

A renomeação SHALL operar sobre exatamente 1 programa marcado por vez. Ao adicionar a renomeação ao lote, o sistema SHALL: criar um cartão de renomeação com o programa e o novo nome, incrementar o número sugerido para a próxima renomeação, e desmarcar o programa usado na lista de Programas. Quando o novo nome digitado terminar em número, o próximo número sugerido SHALL continuar a partir desse valor. O botão "+ Adicionar ao lote" SHALL ficar habilitado somente com exatamente 1 programa marcado e o campo de novo nome preenchido.

#### Scenario: Adicionar renomeação e preparar a próxima

- **WHEN** o operador marca 1 programa, confirma o nome "1" e clica em "+ Adicionar ao lote"
- **THEN** um cartão "arquivo_atual → 1.ext" entra no lote, o programa é desmarcado na lista, e o número sugerido passa a "2"

#### Scenario: Botão exige exatamente 1 programa

- **WHEN** há 0 ou mais de 1 programa marcado
- **THEN** o botão "+ Adicionar ao lote" da aba de renomear fica desabilitado com dica orientando a marcar exatamente 1 programa

#### Scenario: Continuação a partir de número customizado

- **WHEN** o operador digita "100" como novo nome e adiciona ao lote
- **THEN** o próximo número sugerido passa a "101"

### Requirement: Validação do novo nome

O sistema SHALL recusar nomes vazios e nomes que contenham caracteres inválidos no Windows (`\ / : * ? " < > |`), exibindo aviso ao operador e não adicionando a renomeação ao lote.

#### Scenario: Nome inválido bloqueado

- **WHEN** o operador tenta adicionar uma renomeação com nome contendo "/" ou ":"
- **THEN** o sistema exibe um aviso de nome inválido e não cria o cartão

#### Scenario: Nome vazio bloqueado

- **WHEN** o campo de novo nome está vazio
- **THEN** o botão de adicionar permanece desabilitado

### Requirement: Detecção de conflito de nomes repetidos

Dois ou mais cartões de renomeação que resultem no mesmo nome final (case-insensitive) SHALL ser sinalizados como conflito (estado de aviso âmbar) no lote, refletidos no chip de estado do lote, e SHALL bloquear a publicação até a correção.

#### Scenario: Nomes finais iguais sinalizam conflito

- **WHEN** dois cartões de renomeação produzem o mesmo nome final
- **THEN** ambos exibem aviso de "nome repetido", o chip do lote acusa conflito e a publicação fica bloqueada

### Requirement: Cartão de renomeação no lote

Cada renomeação SHALL aparecer como um cartão numerado mostrando "nome_atual → novo_nome.ext", com ações de editar (volta ao compositor) e excluir. O cartão de renomeação SHALL NOT oferecer a ação duplicar (duplicar geraria nome igual) nem o seletor de escopo de múltiplos programas.

#### Scenario: Editar uma renomeação

- **WHEN** o operador clica em editar (✎) num cartão de renomeação
- **THEN** o cartão sai do lote, a aba de renomear é reaberta com o programa remarcado e o novo nome carregado nos campos

### Requirement: Renomeação segura do arquivo no disco

O sistema SHALL prover uma função de core que renomeia o arquivo no disco com segurança: o destino é o mesmo diretório com `novo_nome + extensão original`; o nome é validado; se o destino for igual à origem é um no-op bem-sucedido; o sistema SHALL NOT sobrescrever um arquivo já existente; e falhas SHALL ser reportadas, nunca silenciadas. Ao aplicar várias renomeações, a operação SHALL ocorrer em duas fases (nome temporário → nome final) para suportar trocas circulares (ex.: `1↔2`) sem colisão.

#### Scenario: Renomeação preserva extensão

- **WHEN** o programa "1234.nc" é renomeado para "1"
- **THEN** o arquivo no disco passa a se chamar "1.nc" com o conteúdo inalterado

#### Scenario: Destino já existente é bloqueado

- **WHEN** uma renomeação tem como destino um nome de arquivo que já existe no disco e não é o próprio arquivo
- **THEN** a operação falha com mensagem clara e o arquivo original permanece intacto

#### Scenario: Troca circular em duas fases

- **WHEN** o lote renomeia "1.nc"→"2" e "2.nc"→"1"
- **THEN** ambos os arquivos terminam com os nomes trocados corretamente, sem colisão intermediária

### Requirement: Conferência e publicação das renomeações

A renomeação SHALL NOT alterar o texto dos programas na varredura. A Conferência SHALL exibir um resumo das renomeações (`de → para`) e sinalizar conflitos de nome; quando houver nome repetido, a Conferência SHALL bloquear a publicação. A Publicação SHALL executar a renomeação real (após qualquer gravação de conteúdo do mesmo programa) e contar as renomeações no resultado e no Histórico.

#### Scenario: Varredura ignora texto na renomeação

- **WHEN** o lote contém apenas renomeações
- **THEN** a varredura não registra trocas nem inserções de texto, e a Conferência mostra "N programas serão renomeados"

#### Scenario: Publicação renomeia e registra

- **WHEN** o operador publica um lote com renomeações sem conflito
- **THEN** os arquivos são renomeados no disco, o resultado informa o total de renomeações e o Histórico registra a publicação

#### Scenario: Conferência bloqueia com nome repetido

- **WHEN** a Conferência detecta nomes finais repetidos no lote
- **THEN** o botão de publicar fica desabilitado com aviso para corrigir os nomes repetidos

