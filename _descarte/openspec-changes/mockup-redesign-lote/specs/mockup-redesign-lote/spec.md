# mockup-redesign-lote Specification

## ADDED Requirements

### Requirement: Mockup das telas no shell do contrato
O mockup SHALL ser construido dentro do shell de `mockups/painel_nova_proposta.html`, preservando o design system "Precisao Laranja" (tema claro, fontes IBM Plex Sans/Mono, azul = marca, laranja `#E85D04` = acao). O mockup SHALL conter a tela **Edicoes em Lote** em **alta fidelidade** e, em fidelidade media, **Editor 2D** e **Verificador em Lote**, mais **stubs "Em breve"** para Dashboard, calculadoras, Conversao de Arquivo, Tabelas e Biblioteca de Codigo ISO - todas navegaveis pela gaveta agrupada. Nenhum elemento de `mockups/novo_lote_UX.html` (tema escuro, fontes via CDN, laranja `#FF6B00`) SHALL ser reaproveitado - apenas o fluxo.

#### Scenario: Navegacao entre as telas
- **WHEN** o avaliador abre o mockup e usa a gaveta
- **THEN** consegue chegar a Edicoes em Lote, Editor 2D, Verificador em Lote e aos stubs
- **AND** todas usam o tema claro "Precisao Laranja" e as fontes IBM Plex

#### Scenario: Edicoes em Lote em alta fidelidade
- **WHEN** a tela Edicoes em Lote e exibida
- **THEN** todos os elementos do redesign estao presentes e clicaveis (gaveta, barra de progresso, duas colunas com divisoria, compositor de 4 abas, receita, painel de programas, rodape)

### Requirement: Menu lateral em gaveta retratil agrupada
O menu de navegacao SHALL ser uma gaveta que, por padrao, fica **fechada e oculta por completo** (nem os icones aparecem), deixando o conteudo ocupar a largura toda. O **botao de toggle SHALL ficar no RODAPE** da faixa lateral (nao no topo), fixo e visivel mesmo com a lista rolando. Aberta, a gaveta SHALL mostrar os itens **agrupados por secoes com titulo em cinza** - **Dashboard**; **EDICAO** (Edicoes em Lote · Editor 2D · Verificador em Lote); **FERRAMENTAS** (calculadoras, Conversao, Tabelas); **REFERENCIA** (Biblioteca de Codigo ISO) - com o item ativo destacado por uma barra laranja. "Codigos" e "Historico" SHALL NOT estar no menu (vivem dentro de Edicoes em Lote). A gaveta SHALL abrir/fechar somente por clique no toggle ou Ctrl+B - nunca por hover; navegar para uma tela SHALL NOT fechar a gaveta (sidebar persistente, padrao desktop). A animacao de abrir/fechar SHALL ser curta (~160ms ease-out) e SHALL ser suprimida sob `prefers-reduced-motion`. A gaveta SHALL abrir expandida na primeira execucao e SHALL lembrar o ultimo estado.

#### Scenario: Abrir e fechar a gaveta
- **WHEN** o avaliador clica no botao de toggle (no rodape) com a gaveta fechada
- **THEN** a gaveta abre mostrando os itens agrupados por secao (icone + nome)
- **AND** clicar de novo fecha a gaveta e o conteudo volta a ocupar a largura toda

#### Scenario: Navegar nao fecha a gaveta
- **WHEN** a gaveta esta aberta e o avaliador clica num item de tela
- **THEN** a tela troca e a gaveta permanece aberta (so fecha pelo toggle ou Ctrl+B)

#### Scenario: Item ativo destacado
- **WHEN** a gaveta esta aberta na tela Edicoes em Lote
- **THEN** o item "Edicoes em Lote" aparece destacado com a barra laranja

### Requirement: Cabecalho global apenas com a logo
O cabecalho global (faixa escura slate) SHALL conter apenas a logo FlowNC. O botao de informacao ("i") SHALL ser removido. Os botoes "Abrir configuracao" e "Salvar configuracao" SHALL NOT aparecer no topo - eles ficam no cabecalho da secao "Editar Lote".

#### Scenario: Topo enxuto
- **WHEN** qualquer tela e exibida
- **THEN** o cabecalho global mostra so a logo, sem botao "i" e sem botoes de configuracao

### Requirement: Barra de progresso sutil na tela Edicoes em Lote
A tela Edicoes em Lote SHALL exibir no topo do painel uma barra de progresso sutil (~4px): trilha slate que preenche em laranja da esquerda p/ direita com uma seta/chevron discreta na ponta, sem numeros nem rotulos. A barra SHALL refletir o estado (read-only), SHALL NOT travar a ordem das etapas e SHALL aparecer apenas nesta tela. Ela SHALL comecar zerada e preencher por marcos: ~33% ao adicionar a 1a alteracao a Receita, ~66% ao haver programas marcados no escopo, 100% quando tudo esta valido (a seta pulsa de leve). Nao SHALL existir o marco "selecionar pasta" (a pasta vem pre-configurada/espelho ao vivo).

#### Scenario: Barra reflete o progresso sem travar
- **WHEN** o operador esta montando alteracoes
- **THEN** a barra preenche em laranja conforme os marcos (33/66/100%), sem numeros nem rotulos
- **AND** o operador pode interagir com qualquer area independentemente do preenchimento

#### Scenario: Barra ausente nas outras telas
- **WHEN** o avaliador navega para Editor 2D, Verificador em Lote ou qualquer stub
- **THEN** a barra de progresso nao aparece

### Requirement: Area de trabalho do Lote em duas colunas com divisoria movel
A area de trabalho do Lote SHALL ter duas colunas separadas por uma divisoria movel que o operador arrasta para redimensionar: a esquerda Compositor + Receita (por padrao maior e em foco), a direita Programas (dinamica). Cada coluna SHALL ter uma largura minima que impede o colapso a zero. O duplo-clique na divisoria SHALL resetar a proporcao padrao. A posicao SHALL ser apresentada como lembrada entre sessoes. Essa divisoria SHALL ser a unica forma de dividir a tela (substitui a proporcao fixa 40/60).

#### Scenario: Arrastar a divisoria
- **WHEN** o operador arrasta a divisoria
- **THEN** as colunas redimensionam respeitando a largura minima de cada uma

#### Scenario: Resetar proporcao
- **WHEN** o operador da duplo-clique na divisoria
- **THEN** as colunas voltam a proporcao padrao (esquerda maior)

### Requirement: Compositor com quatro abas e empilhamento
O compositor SHALL ter 4 abas: Substituir codigo · Inserir bloco · Renomear programa · Remover codigo. A aba Remover codigo SHALL remover apenas o codigo informado, preservando o resto da linha (mesma mecanica do Substituir, com o destino vazio). O botao de confirmacao SHALL chamar "Adicionar alteracoes ao lote" e ficar proximo dos campos da aba ativa. Os campos de codigo SHALL aceitar um valor digitado fora da biblioteca - a biblioteca apenas sugere via autocomplete, sem exigir cadastro previo, oferecendo inline "Salvar 'XXX' na biblioteca?". As abas Substituir, Inserir bloco e Remover codigo SHALL permitir empilhar varios itens de uma vez (botao + que duplica o bloco compacto, ✕ por item), virando 1 cartao agrupado na Receita; a aba Renomear programa SHALL NOT empilhar (1 programa por vez). A aba Renomear SHALL exibir um exemplo visual ao vivo do prefixo (ex.: `PECA_10.nc · PECA_11.nc`). Os botoes Abrir/Salvar SHALL ficar dentro de cada aba com nome por tipo (Salvar troca / Salvar bloco / Salvar renomeio / Salvar remocao).

#### Scenario: Quatro abas disponiveis
- **WHEN** o compositor e exibido
- **THEN** as 4 abas estao presentes, incluindo "Remover codigo"
- **AND** o botao de confirmacao diz "Adicionar alteracoes ao lote"

#### Scenario: Empilhar itens com o botao "+"
- **WHEN** o operador esta na aba Substituir, Inserir bloco ou Remover codigo e clica no botao "+"
- **THEN** um novo bloco compacto surge (movimento de gaveta) e pode ser empilhado/removido
- **AND** na aba Renomear nao ha botao "+" (um por vez)

#### Scenario: Adicionar ao lote desmarca sem rolar e da feedback
- **WHEN** o operador clica em "Adicionar alteracoes ao lote"
- **THEN** os programas marcados sao desmarcados mas a lista permanece na mesma posicao de scroll
- **AND** ha feedback visual (toast "Alteracao adicionada ao lote" + flash das linhas desmarcadas)

#### Scenario: Codigo digitado fora da biblioteca
- **WHEN** o operador digita um codigo que nao esta na biblioteca
- **THEN** o campo aceita o valor e o autocomplete apenas sugere, sem bloquear

### Requirement: Receita de alteracoes com cartoes e acordeao
A Receita SHALL listar cada alteracao como um cartao read-only no formato `[NN] resumo · escopo "N programas" · Editar/Duplicar/Excluir`, usando o botao de acao unico (icone + texto), com Excluir marcado como perigo. Cada cartao SHALL ter um acordeao dos programas afetados (nome / data / tamanho / lixeira / divisoria de 1px). Uma alteracao sem nenhum programa (orfa) SHALL ser destacada em ambar com icone de alerta + 2 botoes inline ("Atribuir marcados" e "Remover alteracao") e SHALL bloquear o "Executar alteracao". A edicao inline no cartao SHALL NOT existir - editar reabre no compositor (banner + botao "Atualizar").

#### Scenario: Cartao read-only e acordeao
- **WHEN** uma alteracao e adicionada a receita
- **THEN** ela aparece como cartao read-only com Editar/Duplicar/Excluir e um acordeao dos programas (nome/data/tamanho/lixeira)

#### Scenario: Alteracao orfa bloqueia o Executar
- **WHEN** uma alteracao fica sem nenhum programa
- **THEN** o cartao fica ambar com icone de alerta e os botoes "Atribuir marcados" e "Remover alteracao"
- **AND** o botao "Executar alteracao" fica desabilitado

### Requirement: Painel de Programas como espelho ao vivo da pasta
O painel de Programas SHALL abrir direto na pasta configurada (sem "abrir pasta + adicionar") e SHALL se comportar como um espelho em tempo real (simulado no mockup): incluir/remover/alterar arquivos na pasta reflete na lista. O botao "+ Adicionar" e o "Aplicar aos marcados" SHALL ser removidos. A lista SHALL usar colunas estilo Explorer: caixinha | Nome | Modificado | Tamanho, visivel desde o inicio, sem coluna "afetados". O painel SHALL representar os estados: pasta nao configurada (CTA "Escolher pasta"), pasta vazia ("Nenhum programa nesta pasta") e pasta inacessivel (faixa "Pasta indisponivel - verifique a conexao" + "Tentar de novo", sem apagar a selecao).

#### Scenario: Abre direto na pasta, sem botoes de adicionar
- **WHEN** a tela Lote e exibida
- **THEN** o painel de Programas ja mostra os arquivos da pasta configurada
- **AND** nao ha botao "+ Adicionar" nem "Aplicar aos marcados"

#### Scenario: Estado de pasta indisponivel preserva a selecao
- **WHEN** a pasta fica inacessivel
- **THEN** aparece a faixa "Pasta indisponivel - verifique a conexao" com "Tentar de novo"
- **AND** a selecao feita nao e apagada

### Requirement: Selecao por caixinha define o escopo
A selecao SHALL ser feita por caixinha (checkbox): a linha marcada (com barra verde de apoio) e o escopo; "lote ativo" e apenas um contador derivado. Nao SHALL existir carrinho nem segunda lista editavel. A marcacao SHALL ser um estado unico compartilhado com a tela Verificar. Se um programa marcado sair da pasta (removido/renomeado fora do app), ele SHALL ser desmarcado e sumir da lista, o contador SHALL cair e um aviso discreto SHALL informar; um arquivo novo SHALL entrar desmarcado.

#### Scenario: Marcar define o escopo
- **WHEN** o operador marca a caixinha de um programa
- **THEN** a linha ganha a barra verde e o contador de escopo aumenta

#### Scenario: Programa marcado some da pasta
- **WHEN** um programa marcado e removido da pasta fora do app
- **THEN** ele e desmarcado e some da lista, o contador cai e um aviso discreto e mostrado

### Requirement: Navegacao e busca no painel de Programas
O painel de Programas SHALL oferecer: um campo de busca no cabecalho que filtra a lista; navegacao por digitacao (type-ahead estilo Explorer) que pula para o arquivo sem filtrar; destaque visual do painel em foco; botoes/atalhos de acesso rapido; e um botao "Voltar ao topo". Busca (filtra) e digitacao (pula) SHALL ser recursos distintos que coexistem.

#### Scenario: Busca filtra a lista
- **WHEN** o operador digita no campo de busca
- **THEN** a lista e filtrada para os arquivos que correspondem

#### Scenario: Digitacao pula sem filtrar
- **WHEN** o painel esta em foco e o operador comeca a digitar fora do campo de busca
- **THEN** a selecao pula para o arquivo correspondente sem filtrar a lista

### Requirement: Rodape com contador e botao Executar alteracao
O rodape SHALL exibir o contador de escopo (N marcados · N alteracoes, fonte mono) e o botao "Executar alteracao" (laranja - unico uso do laranja na tela). Quando o botao estiver desabilitado, o motivo SHALL aparecer em texto visivel ao lado (ex.: "falta marcar 1 programa", "alteracao 2 sem programas", "nome repetido na alteracao 3"), nunca apenas como tooltip.

#### Scenario: Motivo do desabilitado visivel
- **WHEN** falta algo para executar (nenhum programa marcado, alteracao orfa, nome repetido)
- **THEN** o botao "Executar alteracao" fica desabilitado
- **AND** o motivo aparece em texto visivel ao lado do botao

### Requirement: Janela de revisao com barreira consciente antes de gravar
Clicar em "Executar alteracao" SHALL abrir uma janela de revisao com a contagem real (varredura em cadeia), 1 cartao por alteracao (linha original -> nova) e uma linha de seguranca (gravacao atomica + dupla SHA-256, sem backup). Os avisos SHALL listar apenas conflitos reais (ambiguidade dentro do mesmo programa), nao origem repetida entre programas distintos. O gravar SHALL exigir uma barreira consciente: o botao de gravar fica separado e destacado no rodape fixo e exige um clique deliberado depois de o operador ver o impacto - sem digitacao e sem checkbox. Apos publicar, nao SHALL haver opcao de desfazer (o app grava direto, sem backup) - a conclusao mostra "Executado ✓" + "Ver no Historico" / "OK - novo lote".

#### Scenario: Revisao antes de gravar
- **WHEN** o operador clica em "Executar alteracao"
- **THEN** abre a janela de revisao com a contagem real e um cartao por alteracao
- **AND** o botao de gravar aparece separado e destacado, exigindo um clique deliberado

#### Scenario: Sem desfazer apos publicar
- **WHEN** a gravacao conclui
- **THEN** aparece "Executado ✓" com "Ver no Historico" / "OK - novo lote", sem opcao de desfazer

### Requirement: Vocabulario unico "alteracao"
Toda a UI visivel SHALL usar o termo "alteracao" (Adicionar alteracao, Executar alteracao, Remover alteracao, "alteracao orfa", stepper "Configurar alteracoes"). O termo "edicao" SHALL ficar restrito a tela Editor 2D.

#### Scenario: Termos consistentes
- **WHEN** o avaliador percorre a tela Lote
- **THEN** todos os rotulos usam "alteracao", sem mistura com "edicao"

### Requirement: Cor nunca e o unico sinal e teclado acessivel
O mockup SHALL garantir que a cor nao seja o unico indicador: a selecao SHALL ser sinalizada pela caixinha marcada (alem da barra verde) e a alteracao orfa pelo icone de alerta + texto + 2 botoes (alem do ambar). O mockup SHALL prever foco visivel nos controles e uma ordem de tabulacao logica (gaveta -> barra de progresso -> compositor -> programas -> rodape), alem dos atalhos (Espaco, Ctrl+1..5, Del).

#### Scenario: Sinais redundantes a cor
- **WHEN** a selecao e a alteracao orfa sao exibidas
- **THEN** ha um sinal nao-cromatico (caixinha; icone de alerta + texto) alem da cor

### Requirement: Responsividade entre 1280 e 1920 px
O mockup SHALL funcionar no alvo de 1280-1920 px. Em 1280 px a densidade SHALL ficar compacta e o rodape SHALL permanecer fixo/visivel (a barra de progresso ja e uma faixa fina sem texto, entao nao muda).

#### Scenario: Layout em 1280 px
- **WHEN** o mockup e exibido em 1280 px de largura
- **THEN** a densidade fica compacta e o rodape permanece visivel

### Requirement: Esqueleto das outras telas
As telas Editor 2D e Verificador em Lote SHALL existir em fidelidade media, ja refletindo suas mudancas de contrato: Editor 2D com barra unica de busca/substituicao (campo + contador n/N + setas + "Substituir"/"Substituir todos"), area de aviso reservada, Salvar em barra propria acima do editor, e acesso a "Codigos de edicao" e "Historico" (que migraram do menu para dentro de Edicoes em Lote/Editor 2D); Verificador em Lote com escopo = programas marcados, chips de codigos a checar e relatorio codigo x programa. Os demais itens (Dashboard, calculadoras, Conversao, Tabelas, Biblioteca de Codigo ISO) SHALL aparecer como stubs "Em breve".

#### Scenario: Verificador em Lote reflete o escopo marcado
- **WHEN** o avaliador abre a tela Verificador em Lote
- **THEN** o escopo sao os programas marcados, com chips de codigos e um relatorio codigo x programa

#### Scenario: Codigos de edicao acessivel dentro do Editor 2D
- **WHEN** o avaliador abre o Editor 2D
- **THEN** ha acesso visivel a "Codigos de edicao" (2 secoes: simples x blocos, Editar por linha) e a "Historico", ja que sairam do menu

### Requirement: Mockup e um painel real, sem textos explicativos
O mockup SHALL ser um painel real - apenas os elementos e o que da para clicar. Nao SHALL conter textos informativos, legendas didaticas nem numeros explicativos fora dos lugares previstos (contador de escopo no rodape; contagem real so na janela de revisao).

#### Scenario: Sem numeros fora do lugar
- **WHEN** o avaliador percorre a tela Lote fora da janela de revisao
- **THEN** nao ha contagem de impacto ("quantos serao afetados") na lista nem textos explicativos soltos
