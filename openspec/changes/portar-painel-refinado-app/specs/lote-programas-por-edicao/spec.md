## MODIFIED Requirements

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
