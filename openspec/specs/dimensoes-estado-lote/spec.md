# dimensoes-estado-lote

## Purpose
Modelo das quatro dimensões ortogonais de estado do Lote (seleção, alterações, execução, validação): onde cada uma vive, qual indicador a representa e a regra de que a agregação por programa é sempre derivada, nunca armazenada.

## Requirements

### Requirement: Quatro dimensões ortogonais de estado
O sistema SHALL representar o estado do Lote em quatro dimensões independentes — seleção, alterações, execução e validação — cada uma com fonte de verdade própria, e nenhum indicador SHALL representar mais de uma dimensão.

| Dimensão | Fonte de verdade | Indicador |
|---|---|---|
| Seleção | `selectedProgramIds` (UI) | checkbox + highlight |
| Alterações | derivado de `chips.length` | chips |
| Execução | `programs[].execucao` (domínio) | ✓ / spinner (só-visual) / `n de m ✓` (derivado) |
| Validação | `chips[].status` (domínio) | ⚠ por alteração |

#### Scenario: Marcar programa não cria alteração
- **WHEN** o usuário marca um programa (seleção)
- **THEN** nenhuma alteração (chip) SHALL ser criada e `execucao` do programa SHALL permanecer inalterado

#### Scenario: Criar alteração não altera a seleção
- **WHEN** o usuário monta uma alteração sobre programas-alvo
- **THEN** `selectedProgramIds` SHALL permanecer inalterado

#### Scenario: Executar não muda seleção nem número de alterações
- **WHEN** a publicação é concluída
- **THEN** `selectedProgramIds` e a quantidade de chips por programa SHALL permanecer inalterados, mudando apenas `execucao` e o `status` das alterações efetivadas

### Requirement: Agregação de avisos por programa é derivada
O sistema SHALL responder "este programa possui avisos?" por agregação computada na hora dos `status` das suas alterações (contagem de `nao_encontrada`/`conflito`/`orfa`), e SHALL NOT armazenar esse agregado como campo próprio do programa.

#### Scenario: Contagem de avisos bate com os status
- **WHEN** um programa tem alterações com `status` de atenção
- **THEN** o número de avisos do programa SHALL ser igual à contagem dessas alterações, sem existir campo armazenado equivalente no estado

### Requirement: Progresso de execução sem estado de domínio novo
O sistema SHALL tratar "executando" como transição apenas visual (o `publish` é síncrono no backend) e SHALL derivar "parcial" de `execucao.aplicadas < execucao.total`, sem introduzir enum ou campo de estado novo para nenhum dos dois.

#### Scenario: Execução parcial é derivável
- **WHEN** um programa é executado com parte das alterações aplicáveis (ex.: uma `nao_encontrada` junto de uma aplicável)
- **THEN** `execucao.aplicadas` SHALL ser menor que `execucao.total`, permitindo derivar "parcial" sem campo dedicado
