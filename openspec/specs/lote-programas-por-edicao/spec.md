# lote-programas-por-edicao Specification

## Purpose
TBD - created by archiving change lote-edicoes-por-programa. Update Purpose after archive.
## Requirements
### Requirement: Cada edição guarda seu próprio conjunto de programas

O sistema SHALL anexar cada edição montada como **chip na linha dos programas marcados** no momento em que o operador clica "Adicionar edição aos arquivos" (fotografando os programas marcados naquele instante). As edições SHALL ser **planejadas (pending)** — não tocam o arquivo até o usuário clicar **Executar**. A área de trabalho SHALL ser a verdade única do estado: cada linha mostra seus chips, conflitos e o atalho de edição manual. Alterar a marcação após anexar NOT SHALL alterar os chips já anexados.

#### Scenario: Anexar fotografa os programas marcados
- **WHEN** o operador marca 10 programas e clica "Adicionar edição aos arquivos" com uma troca G54 → G55
- **THEN** o chip "Substituir" é anexado exatamente nesses 10 programas, sem tocar nenhum arquivo, independente de marcações futuras

#### Scenario: Edições diferentes, escopos diferentes
- **WHEN** o operador anexa G54 → G55 com 10 programas, depois desmarca, marca outros 6 e anexa M8 → M9
- **THEN** os 10 primeiros mantêm o chip Substituir e os 6 recebem o novo chip — sem misturar

#### Scenario: Planejado até Executar
- **WHEN** existem chips anexados mas o operador ainda não clicou Executar
- **THEN** nenhum arquivo foi modificado no disco; os chips representam apenas o plano

### Requirement: Contagem de programas e dropdown no cartão

Cada edição anexada SHALL ser exibida como **chip clicável na linha do programa**, com colapso `+N` a partir de 3 chips e conflito âmbar sempre visível. Clicar num chip SHALL abrir a **gaveta de detalhe inline** (`exprow-expand`), recuada e distinta da linha, com barra de acento na cor da operação, mini-cabeçalho "Detalhe da edição · {programa}", o de→para (ou detalhe) em chip removível e um ✕ para desfazer apenas aquela edição daquele programa. A contagem global (programas · edições · avisos) SHALL aparecer no rodapé de resumo.

#### Scenario: Chip abre gaveta de detalhe
- **WHEN** o operador clica num chip de edição numa linha de programa
- **THEN** abre a gaveta inline com o de→para e o ✕ para desfazer apenas aquela edição

#### Scenario: Desfazer por chip atualiza contagem
- **WHEN** o operador clica no ✕ da gaveta de detalhe de um chip
- **THEN** aquela edição é removida só daquele programa e o contador de edições no rodapé é atualizado

#### Scenario: Resumo no rodapé
- **WHEN** há programas importados, selecionados, edições planejadas e avisos
- **THEN** o rodapé mostra as contagens reais (N programas · N edições · N avisos) coerentes com a fila visível

### Requirement: Remover programa de uma edição com desfazer

Cada item do dropdown de programas SHALL ter um botão **✕** para removê-lo da edição. Ao clicar em
✕, o item SHALL ficar **riscado** e o botão SHALL virar **"desfazer"**, permitindo restaurar o
programa. A remoção SHALL ser efetivada no conjunto da edição ao fechar o dropdown; itens riscados
não desfeitos SHALL sair do conjunto. A contagem do cartão SHALL refletir o novo total.

#### Scenario: Remover risca e oferece desfazer

- **WHEN** o operador clica no ✕ de um programa no dropdown
- **THEN** o programa fica riscado e o botão vira "desfazer"

#### Scenario: Desfazer restaura o programa

- **WHEN** o operador clica em "desfazer" de um programa riscado
- **THEN** o programa volta ao normal e permanece no conjunto da edição

#### Scenario: Fechar efetiva as remoções

- **WHEN** o operador risca 1 programa e fecha o dropdown sem desfazer
- **THEN** esse programa sai do conjunto da edição e a contagem do cartão diminui

### Requirement: Edição inline de origem e destino no cartão

O sistema SHALL NOT permitir a edição inline de origem e destino nos cartões de troca de código. Os cartões de todos os tipos (Swap, Block, Rename) SHALL ser puramente informativos (read-only) em seu corpo principal, e clicar no botão "Editar" de qualquer cartão SHALL carregar seus dados de volta para o compositor correspondente para alteração.

#### Scenario: Clicar em editar carrega a edição no compositor
- **WHEN** o operador clica no botão "Editar" de um cartão do lote
- **THEN** os dados da edição correspondente são carregados de volta para o painel compositor e o estado visual muda para "editando"

### Requirement: Habilitação por escopo de programas

O sistema SHALL exigir **≥1 programa marcado** para habilitar "+ Adicionar ao lote" (além dos campos
obrigatórios da aba). O sistema SHALL habilitar "Conferir lote →" somente quando houver **≥1 edição**
e **toda edição tiver ≥1 programa**; caso contrário o botão SHALL ficar desabilitado com tooltip
explicando o que falta.

#### Scenario: Não dá para adicionar sem programas marcados

- **WHEN** os campos da aba estão preenchidos mas nenhum programa está marcado
- **THEN** "+ Adicionar ao lote" permanece desabilitado com tooltip "Marque ao menos 1 programa"

#### Scenario: Conferir bloqueado por edição sem programas

- **WHEN** uma edição do lote ficou com 0 programas (todos removidos)
- **THEN** "Conferir lote →" fica desabilitado e o cartão dessa edição mostra estado de aviso

#### Scenario: Conferir habilitado com todas as edições com programas

- **WHEN** há ao menos 1 edição e todas têm ≥1 programa
- **THEN** "Conferir lote →" fica habilitado

### Requirement: Botão "Desmarcar selecionados" no painel Programas

O painel Programas SHALL oferecer um botão **"Desmarcar selecionados"** que limpa toda a marcação
atual de uma vez. O botão SHALL ficar habilitado somente quando houver ao menos 1 programa marcado.

#### Scenario: Desmarcar limpa a seleção atual

- **WHEN** há programas marcados e o operador clica em "Desmarcar selecionados"
- **THEN** nenhum programa fica marcado e o chip "N de M marcados" zera

#### Scenario: Botão desabilitado sem marcação

- **WHEN** nenhum programa está marcado
- **THEN** o botão "Desmarcar selecionados" está desabilitado

### Requirement: Diálogo de adicionar programas abre em "Todos os arquivos"

Ao acionar **"+ Adicionar programa(s)…"**, o diálogo de seleção de arquivos SHALL abrir com o filtro
**"Todos os arquivos (*.*)"** já selecionado por padrão. O filtro **"Programas CNC"** SHALL continuar
disponível como opção, mas NOT SHALL ser o padrão inicial.

#### Scenario: Filtro padrão é "Todos os arquivos"

- **WHEN** o operador clica em "+ Adicionar programa(s)…"
- **THEN** o diálogo abre com "Todos os arquivos (*.*)" selecionado, exibindo arquivos de qualquer extensão

#### Scenario: Filtro "Programas CNC" ainda disponível

- **WHEN** o operador abre a lista de filtros do diálogo
- **THEN** "Programas CNC" aparece como opção para restringir a seleção

### Requirement: Feedback visual de edição ativa no lote
O sistema SHALL exibir um banner superior acima das abas indicando que uma edição está sendo alterada, exibir um destaque visual (borda e cor diferenciadas) no cartão que está sendo editado, e alterar o rótulo do botão de confirmação do compositor para "Atualizar". O escopo dos programas (contagem e botão de expansão) SHALL permanecer visível no cartão durante a edição.

#### Scenario: Exibição do feedback de edição
- **WHEN** uma edição entra em modo de edição
- **THEN** o banner "Editando edição N" fica visível, o cartão ganha borda destaque, e o botão do compositor muda para "Atualizar"

