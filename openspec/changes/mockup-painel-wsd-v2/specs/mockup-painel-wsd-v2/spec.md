## ADDED Requirements

### Requirement: Layout de zonas WSD v2.0
O mockup SHALL apresentar cinco zonas conforme o canônico §2: menu lateral (esquerda, gaveta `sbnav__*`), Editor de Lote (topo central), Área de Trabalho (centro-inferior), Painel direito recolhido (direita) e Barra de resumo (rodapé largura total). O mockup SHALL usar exclusivamente tokens e componentes do `docs/_canonico/design-system.html`, em tema claro operacional.

#### Scenario: Zonas visíveis ao abrir
- **WHEN** o mockup é aberto no navegador
- **THEN** as cinco zonas estão posicionadas como no diagrama do canônico, sem cores fora da paleta do DS

#### Scenario: Menu lateral retrátil
- **WHEN** o usuário recolhe o menu lateral
- **THEN** ele usa a gaveta `sbnav__*` do DS e funções futuras aparecem desabilitadas / "em breve"

### Requirement: Editor de Lote com 4 abas fixas
O Editor de Lote SHALL exibir um segmented control com as abas Substituir, Inserir, Renomear e Remover sempre visíveis, trocando apenas a área de campos abaixo, com a aba Substituir como padrão. O botão "Adicionar edição aos arquivos" SHALL permanecer fixo e SHALL ficar desabilitado (com dica) quando nenhum programa estiver marcado.

#### Scenario: Trocar de aba
- **WHEN** o usuário clica em outra aba (ex.: Renomear)
- **THEN** os campos abaixo trocam sem deslocar as abas nem mudar a altura do bloco

#### Scenario: Botão desabilitado sem seleção
- **WHEN** nenhum programa está marcado
- **THEN** "Adicionar edição aos arquivos" está desabilitado e exibe tooltip de dica

#### Scenario: Anexar edição aos marcados
- **WHEN** há ≥1 programa marcado e o usuário clica em "Adicionar edição aos arquivos"
- **THEN** a edição vira chip nas linhas marcadas e a barra de resumo atualiza as contagens

### Requirement: Fila estática importada por seleção
A Área de Trabalho SHALL alimentar-se de uma fila estática importada via `[+ Importar]` (seletor nativo simulado), alterável só por importar/remover, sem espelho ao vivo de pasta. Cada linha SHALL seguir o padrão Explorer do DS (checkbox, nome em mono, modificado, tamanho, chips, lápis de editar) e SHALL haver checkbox-mestre "selecionar tudo".

#### Scenario: Importar fila de exemplo
- **WHEN** o usuário aciona `[+ Importar]`
- **THEN** a fila exibe os programas de exemplo `O2500`, `O2501`, `O2502`, `O2503`

#### Scenario: Selecionar tudo
- **WHEN** o usuário marca o checkbox-mestre
- **THEN** todas as linhas ficam marcadas e o contador de selecionados reflete o total

### Requirement: Chips de edição planejados na linha
Cada edição SHALL aparecer como chip (ícone + palavra da ação) na linha do programa, em estado planejado (pending) até Executar. O chip SHALL ser clicável, expandindo detalhe inline na própria linha (de→para com `.rmchip` colorido por ação + `.rx` para desfazer aquela alteração). A partir de 3 chips a linha SHALL colapsar para primeiro chip + contador `+N` expansível, preservando alerta âmbar visível quando houver pendência.

#### Scenario: Expandir chip
- **WHEN** o usuário clica num chip planejado
- **THEN** abre o detalhe inline com o de→para e um ✕ para remover só aquela alteração

#### Scenario: Colapso por legibilidade
- **WHEN** uma linha tem 3 ou mais edições
- **THEN** mostra o primeiro chip + `+N`; qualquer conflito âmbar permanece visível mesmo colapsado

#### Scenario: Conflito âmbar
- **WHEN** uma edição não se aplica a um programa (ex.: `G54` ausente)
- **THEN** o chip ganha tom âmbar + ícone de alerta e, ao clicar, explica o motivo; o contador de avisos da barra de resumo soma

### Requirement: Painel direito de edição individual do G-code
O ícone de lápis em cada linha SHALL abrir o painel direito que desliza da direita (overlay leve), exibindo o G-code no estado atual real com realce de sintaxe por família de código. O painel SHALL permitir buscar código e substituir ocorrência/item; SHALL gravar imediatamente ao Salvar (separado dos chips planejados) e SHALL fechar sem perder o contexto montado.

#### Scenario: Abrir editar rápido
- **WHEN** o usuário clica no lápis de uma linha
- **THEN** o painel direito desliza mostrando o G-code com G-codes em azul, M-codes em laranja, X/Y/Z em verde, F/S/T em dourado e comentários em cinza itálico

#### Scenario: Salvar grava imediato
- **WHEN** o usuário edita no painel direito e clica em Salvar
- **THEN** a alteração é gravada imediatamente com feedback, sem virar chip planejado

#### Scenario: Fechar sem perder contexto
- **WHEN** o usuário fecha o painel direito por botão ou clique fora
- **THEN** as edições montadas no Editor de Lote permanecem intactas

### Requirement: Executar com confirmação e relatório
A barra de resumo SHALL exibir contagens honestas derivadas da fila visível (programas · alterações · avisos) e um botão Executar. Executar SHALL abrir confirmação (N programas · N alterações · N avisos), gravar sobrescrevendo o original ao confirmar e exibir relatório por programa (sucesso/erro), passando os chips para estado "aplicado".

#### Scenario: Confirmar execução
- **WHEN** o usuário clica em Executar
- **THEN** abre diálogo de confirmação com as contagens reais da fila visível

#### Scenario: Relatório após gravar
- **WHEN** o usuário confirma a execução
- **THEN** o mockup mostra relatório por programa e os chips passam a "aplicado"

### Requirement: Verificação como tela própria
A Verificação SHALL ser uma capacidade dedicada no menu (relatório código × programa), não embutida no Executar, e SHALL poder herdar a fila/programas marcados via ação-ponte (ex.: "Abrir no Verificador"); sem fila, mostra estado vazio com importar.

#### Scenario: Acessar verificação pelo menu
- **WHEN** o usuário abre a tela Verificação pelo menu
- **THEN** vê o esqueleto do relatório código × programa, separado do fluxo de Executar

### Requirement: Estados obrigatórios demonstráveis
O mockup SHALL demonstrar, no mínimo, os estados: vazio sem programas; fila importada com `O2500`–`O2503`; nada selecionado (botão adicionar desabilitado); seleção ativa; chip planejado; chip expandido inline; conflito âmbar; erro bloqueante; confirmação de Executar; relatório final.

#### Scenario: Estado vazio
- **WHEN** não há programas importados
- **THEN** o mockup mostra estado vazio com chamada para importar

#### Scenario: Erro bloqueante
- **WHEN** existe um erro que bloqueia a publicação (ex.: colisão de renomear)
- **THEN** o tratamento de erro do DS é exibido e Executar fica bloqueado até a resolução
