## ADDED Requirements

### Requirement: Seletor de configurações legível

O seletor exibido ao clicar em **"Abrir configuração"** SHALL ter fundo e texto com contraste
adequado (seguindo a paleta v4), de modo que os **nomes das configurações sejam sempre legíveis**.
O sistema NOT SHALL exibir a lista com preenchimento que esconda o texto (ex.: fundo preto com
texto preto).

#### Scenario: Nomes visíveis ao abrir o seletor

- **WHEN** o operador clica em "Abrir configuração" e há configurações salvas
- **THEN** os nomes aparecem com contraste legível (não há preenchimento preto cobrindo o texto)

## MODIFIED Requirements

### Requirement: Salvar configuração com nome (acesso rápido)

Clicar em **"Salvar configuração"** SHALL abrir um input pedindo o **nome** da configuração, com
botões **Salvar** e **Cancelar**. Salvar SHALL persistir **a troca de código montada nos campos do
compositor** (origem → destino, incluindo o estado "remover"), **sem nenhum programa**. O botão só
faz sentido com a troca preenchida; sem origem/destino válidos o sistema SHALL avisar que não há
troca para salvar. Se já existir uma configuração com o mesmo nome, o sistema SHALL pedir confirmação
antes de sobrescrever. As configurações SHALL ficar num diretório de dados da aplicação
**compartilhado** entre os operadores da mesma instalação.

#### Scenario: Salvar abre input de nome

- **WHEN** o operador preenche origem e destino no compositor e clica em "Salvar configuração"
- **THEN** abre um input com campo de nome e botões Salvar/Cancelar

#### Scenario: Salvar guarda só a troca

- **WHEN** o operador salva uma configuração chamada ".0" com S64 → S65
- **THEN** a configuração guarda a troca S64 → S65, sem nenhum programa associado

#### Scenario: Cancelar não salva

- **WHEN** o operador clica em "Salvar configuração" e depois em Cancelar
- **THEN** nenhuma configuração é criada

#### Scenario: Nome repetido pede confirmação

- **WHEN** o operador salva com um nome que já existe
- **THEN** o sistema pede confirmação antes de sobrescrever a configuração existente

### Requirement: Abrir configuração carrega a troca nos campos do compositor

Clicar em **"Abrir configuração"** SHALL listar as configurações salvas. Ao escolher uma, o sistema
SHALL carregar sua troca **nos campos do compositor** — "Código de origem" e "Trocar por" (e o estado
"remover", se for o caso) — deixando a aba "Trocar código" ativa. O sistema NOT SHALL inserir a
configuração diretamente como cartão na lista de edições nem associá-la a programas. O operador então
confere os campos, marca os programas desejados e clica em "+ Adicionar ao lote" para criar a edição.

#### Scenario: Abrir lista as configurações salvas

- **WHEN** o operador clica em "Abrir configuração"
- **THEN** uma lista com os nomes das configurações salvas é exibida

#### Scenario: Escolher preenche os campos do compositor

- **WHEN** o operador escolhe a configuração ".0" (S64 → S65)
- **THEN** os campos "Código de origem" e "Trocar por" passam a exibir S64 e S65, com a aba "Trocar código" ativa

#### Scenario: Configuração não vira cartão automaticamente

- **WHEN** o operador escolhe uma configuração salva
- **THEN** nenhuma edição é adicionada à lista até que ele marque programas e clique "+ Adicionar ao lote"

### Requirement: Configuração persiste uma troca de código

O armazenamento de configuração SHALL guardar **uma edição de troca de código** (`swap`),
preservando origem, destino e o estado "remover", e **omitindo os programas**. Abrir a configuração
SHALL reconstruir a troca com os mesmos campos. Configurações no formato antigo (lista de edições)
SHALL ser lidas sem erro, carregando a primeira troca de código encontrada.

#### Scenario: Troca sobrevive ao salvar/abrir

- **WHEN** o operador salva uma configuração com S64 → S65 e depois a abre
- **THEN** os campos do compositor são preenchidos com S64 e S65

#### Scenario: Remover sobrevive ao salvar/abrir

- **WHEN** o operador salva uma troca configurada como "G54 → remover" e depois a abre
- **THEN** o campo de destino volta ao estado "✕ remover"
