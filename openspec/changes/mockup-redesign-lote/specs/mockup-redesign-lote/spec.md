# mockup-redesign-lote Specification

## ADDED Requirements

### Requirement: Mockup das 5 telas no shell do contrato
O mockup SHALL ser construído dentro do shell de `mockups/painel_final_aprovado.html`, preservando o design system "Precisão Laranja" (tema claro, fontes IBM Plex Sans/Mono, azul = marca, laranja `#E85D04` = ação). O mockup SHALL conter as 5 telas — Lote, Editor, Códigos, Histórico, Verificar — navegáveis entre si, com o Lote em **alta fidelidade** e as demais em fidelidade média. NENHUM elemento de `mockups/novo_lote_UX.html` (tema escuro, fontes via CDN, laranja `#FF6B00`) SHALL ser reaproveitado — apenas o fluxo.

#### Scenario: Navegação entre as cinco telas
- **WHEN** o avaliador abre o mockup e usa o menu
- **THEN** consegue chegar a cada uma das 5 telas (Lote, Editor, Códigos, Histórico, Verificar)
- **AND** todas usam o tema claro "Precisão Laranja" e as fontes IBM Plex

#### Scenario: Lote em alta fidelidade
- **WHEN** a tela Lote é exibida
- **THEN** todos os elementos do redesign estão presentes e clicáveis (menu gaveta, stepper, duas colunas com divisória, compositor de 4 abas, receita, painel de programas, rodapé)

### Requirement: Menu lateral em gaveta retrátil
O menu de navegação SHALL ser uma gaveta que, por padrão, fica **fechada e oculta por completo** (nem os ícones aparecem), deixando o conteúdo ocupar a largura toda. No topo SHALL existir **uma seta** que abre a gaveta; com a gaveta aberta, a seta inverte e a fecha. Aberta, a gaveta SHALL mostrar as 5 telas como ícone + nome, com o item ativo destacado por uma barra laranja. A gaveta SHALL abrir/fechar também pelo atalho **Ctrl+B**, SHALL abrir **expandida na primeira execução** e SHALL lembrar o último estado.

#### Scenario: Abrir e fechar a gaveta
- **WHEN** o avaliador clica na seta do topo com a gaveta fechada
- **THEN** a gaveta abre mostrando as 5 telas (ícone + nome) e a seta inverte
- **AND** clicar de novo fecha a gaveta e o conteúdo volta a ocupar a largura toda

#### Scenario: Item ativo destacado
- **WHEN** a gaveta está aberta na tela Lote
- **THEN** o item "Lote" aparece destacado com a barra laranja

### Requirement: Cabeçalho global apenas com a logo
O cabeçalho global (faixa escura slate) SHALL conter **apenas a logo FlowNC**. O botão de informação ("i") SHALL ser removido. Os botões "Abrir configuração" e "Salvar configuração" SHALL NOT aparecer no topo — eles ficam no cabeçalho da seção "Editar Lote".

#### Scenario: Topo enxuto
- **WHEN** qualquer tela é exibida
- **THEN** o cabeçalho global mostra só a logo, sem botão "i" e sem botões de configuração

### Requirement: Stepper de progresso na tela Lote
A tela Lote SHALL exibir, abaixo do título, um stepper de 3 passos em faixa cinza: **Configurar alterações → Selecionar programas → Revisar e executar**. O stepper SHALL refletir o estado (read-only), SHALL NOT travar a ordem das etapas e SHALL NOT usar a cor laranja. O stepper SHALL aparecer **apenas** na tela Lote.

#### Scenario: Stepper reflete o progresso sem travar
- **WHEN** o operador está montando alterações no Lote
- **THEN** o stepper indica o passo atual em cinza/slate, sem nenhum elemento laranja
- **AND** o operador pode interagir com qualquer área independentemente do passo destacado

#### Scenario: Stepper ausente nas outras telas
- **WHEN** o avaliador navega para Editor, Códigos, Histórico ou Verificar
- **THEN** o stepper não aparece

### Requirement: Área de trabalho do Lote em duas colunas com divisória móvel
A área de trabalho do Lote SHALL ter duas colunas separadas por uma **divisória móvel** que o operador arrasta para redimensionar: à esquerda Compositor + Receita (por padrão **maior e em foco**), à direita Programas (dinâmica). Cada coluna SHALL ter uma **largura mínima** que impede o colapso a zero. O **duplo-clique na divisória** SHALL resetar à proporção padrão. A posição SHALL ser apresentada como lembrada entre sessões. Essa divisória SHALL ser a única forma de dividir a tela (substitui a proporção fixa 40/60).

#### Scenario: Arrastar a divisória
- **WHEN** o operador arrasta a divisória
- **THEN** as colunas redimensionam respeitando a largura mínima de cada uma

#### Scenario: Resetar proporção
- **WHEN** o operador dá duplo-clique na divisória
- **THEN** as colunas voltam à proporção padrão (esquerda maior)

### Requirement: Compositor com quatro abas
O compositor SHALL ter 4 abas: **Substituir código · Inserir bloco · Renomear programa · Remover código**. A aba **Remover código** SHALL remover apenas o código informado, preservando o resto da linha (mesma mecânica do Substituir, com o destino vazio). O botão de confirmação SHALL chamar **"Adicionar alteração"**. Os campos de código SHALL aceitar um valor digitado **fora da biblioteca** — a biblioteca apenas sugere via autocomplete, sem exigir cadastro prévio.

#### Scenario: Quatro abas disponíveis
- **WHEN** o compositor é exibido
- **THEN** as 4 abas estão presentes, incluindo "Remover código"
- **AND** o botão de confirmação diz "Adicionar alteração"

#### Scenario: Código digitado fora da biblioteca
- **WHEN** o operador digita um código que não está na biblioteca
- **THEN** o campo aceita o valor e o autocomplete apenas sugere, sem bloquear

### Requirement: Receita de alterações com cartões e acordeão
A Receita SHALL listar cada alteração como um **cartão read-only** no formato `[NN] resumo · escopo "N programas" · Editar/Duplicar/Excluir`, usando o botão de ação único (ícone + texto), com Excluir marcado como perigo. Cada cartão SHALL ter um **acordeão** dos programas afetados (nome / data / tamanho / lixeira / divisória de 1px). Uma alteração **sem nenhum programa** (órfã) SHALL ser destacada em âmbar com **ícone ⚠ + 2 botões inline** ("Atribuir marcados" e "Remover alteração") e SHALL **bloquear** o "Executar alteração". A edição inline no cartão SHALL NOT existir — editar reabre no compositor (banner + botão "Atualizar").

#### Scenario: Cartão read-only e acordeão
- **WHEN** uma alteração é adicionada à receita
- **THEN** ela aparece como cartão read-only com Editar/Duplicar/Excluir e um acordeão dos programas (nome/data/tamanho/lixeira)

#### Scenario: Alteração órfã bloqueia o Executar
- **WHEN** uma alteração fica sem nenhum programa
- **THEN** o cartão fica âmbar com ícone ⚠ e os botões "Atribuir marcados" e "Remover alteração"
- **AND** o botão "Executar alteração" fica desabilitado

### Requirement: Painel de Programas como espelho ao vivo da pasta
O painel de Programas SHALL abrir **direto na pasta configurada** (sem "abrir pasta + adicionar") e SHALL se comportar como um **espelho em tempo real** (simulado no mockup): incluir/remover/alterar arquivos na pasta reflete na lista. O botão "+ Adicionar" e o "Aplicar aos marcados" SHALL ser removidos. A lista SHALL usar colunas estilo Explorer: caixinha | Nome | Modificado | Tamanho, visível desde o início, **sem** coluna "afetados". O painel SHALL representar os estados: pasta **não configurada** (CTA "Escolher pasta"), pasta **vazia** ("Nenhum programa nesta pasta") e pasta **inacessível** (faixa "Pasta indisponível — verifique a conexão" + "Tentar de novo", sem apagar a seleção).

#### Scenario: Abre direto na pasta, sem botões de adicionar
- **WHEN** a tela Lote é exibida
- **THEN** o painel de Programas já mostra os arquivos da pasta configurada
- **AND** não há botão "+ Adicionar" nem "Aplicar aos marcados"

#### Scenario: Estado de pasta indisponível preserva a seleção
- **WHEN** a pasta fica inacessível
- **THEN** aparece a faixa "Pasta indisponível — verifique a conexão" com "Tentar de novo"
- **AND** a seleção feita não é apagada

### Requirement: Seleção por caixinha define o escopo
A seleção SHALL ser feita por **caixinha (checkbox)**: a linha marcada (com barra verde de apoio) **é** o escopo; "lote ativo" é apenas um contador derivado. NÃO SHALL existir carrinho nem segunda lista editável. A marcação SHALL ser um **estado único compartilhado** com a tela Verificar. Se um programa **marcado** sair da pasta (removido/renomeado fora do app), ele SHALL ser desmarcado e sumir da lista, o contador SHALL cair e um aviso discreto SHALL informar; um arquivo novo SHALL entrar **desmarcado**.

#### Scenario: Marcar define o escopo
- **WHEN** o operador marca a caixinha de um programa
- **THEN** a linha ganha a barra verde e o contador de escopo aumenta

#### Scenario: Programa marcado some da pasta
- **WHEN** um programa marcado é removido da pasta fora do app
- **THEN** ele é desmarcado e some da lista, o contador cai e um aviso discreto é mostrado

### Requirement: Navegação e busca no painel de Programas
O painel de Programas SHALL oferecer: um **campo de busca** no cabeçalho que **filtra** a lista; **navegação por digitação** (type-ahead estilo Explorer) que **pula** para o arquivo **sem filtrar**; **destaque visual do painel em foco**; **botões/atalhos** de acesso rápido; e um botão **"Voltar ao topo"**. Busca (filtra) e digitação (pula) SHALL ser recursos distintos que coexistem.

#### Scenario: Busca filtra a lista
- **WHEN** o operador digita no campo de busca
- **THEN** a lista é filtrada para os arquivos que correspondem

#### Scenario: Digitação pula sem filtrar
- **WHEN** o painel está em foco e o operador começa a digitar fora do campo de busca
- **THEN** a seleção pula para o arquivo correspondente sem filtrar a lista

### Requirement: Rodapé com contador e botão Executar alteração
O rodapé SHALL exibir o **contador de escopo** (N marcados · N alterações, fonte mono) e o botão **"Executar alteração"** (laranja — único uso do laranja na tela). Quando o botão estiver **desabilitado**, o **motivo** SHALL aparecer em texto visível ao lado (ex.: "falta marcar 1 programa", "alteração 2 sem programas", "nome repetido na alteração 3"), nunca apenas como tooltip.

#### Scenario: Motivo do desabilitado visível
- **WHEN** falta algo para executar (nenhum programa marcado, alteração órfã, nome repetido)
- **THEN** o botão "Executar alteração" fica desabilitado
- **AND** o motivo aparece em texto visível ao lado do botão

### Requirement: Janela de revisão com barreira consciente antes de gravar
Clicar em "Executar alteração" SHALL abrir uma **janela de revisão** com a **contagem real** (varredura em cadeia). O gravar SHALL exigir uma **barreira consciente**: o botão de gravar fica **separado e destacado** e exige um **clique deliberado** depois de o operador ver o impacto — sem digitação e sem checkbox. Após gravar, SHALL aparecer um aviso com opção de desfazer.

#### Scenario: Revisão antes de gravar
- **WHEN** o operador clica em "Executar alteração"
- **THEN** abre a janela de revisão com a contagem real por código/programa
- **AND** o botão de gravar aparece separado e destacado, exigindo um clique deliberado

### Requirement: Vocabulário único "alteração"
Toda a UI visível SHALL usar o termo **"alteração"** (Adicionar alteração, Executar alteração, Remover alteração, "alteração órfã", stepper "Configurar alterações"). O termo "edição" SHALL ficar restrito à tela Editor.

#### Scenario: Termos consistentes
- **WHEN** o avaliador percorre a tela Lote
- **THEN** todos os rótulos usam "alteração", sem mistura com "edição"

### Requirement: Cor nunca é o único sinal e teclado acessível
O mockup SHALL garantir que a cor não seja o único indicador: a seleção SHALL ser sinalizada pela **caixinha marcada** (além da barra verde) e a alteração órfã pelo **ícone ⚠ + texto + 2 botões** (além do âmbar). O mockup SHALL prever **foco visível** nos controles e uma **ordem de tabulação** lógica (gaveta → stepper → compositor → programas → rodapé), além dos atalhos (Espaço, Ctrl+1..5, Del).

#### Scenario: Sinais redundantes à cor
- **WHEN** a seleção e a alteração órfã são exibidas
- **THEN** há um sinal não-cromático (caixinha; ícone ⚠ + texto) além da cor

### Requirement: Responsividade entre 1280 e 1920 px
O mockup SHALL funcionar no alvo de **1280–1920 px**. Em 1280 px o stepper SHALL virar uma faixa fina, a densidade SHALL ficar compacta e o rodapé SHALL permanecer fixo/visível.

#### Scenario: Layout em 1280 px
- **WHEN** o mockup é exibido em 1280 px de largura
- **THEN** o stepper fica em faixa fina, a densidade compacta e o rodapé permanece visível

### Requirement: Esqueleto das outras quatro telas
As telas Editor, Códigos, Histórico e Verificar SHALL existir em fidelidade média, já refletindo suas mudanças de contrato: **Editor** com barra única de busca/substituição (campo + contador n/N + setas + "Substituir"/"Substituir todos"), área de aviso reservada e Salvar em barra própria; **Códigos** em 2 seções (simples × blocos) com "Editar" por linha e input editável com autocomplete; **Histórico** com a lista de execuções; **Verificar** com escopo = programas marcados, chips de códigos a checar e relatório código × programa.

#### Scenario: Verificar reflete o escopo marcado
- **WHEN** o avaliador abre a tela Verificar
- **THEN** o escopo são os programas marcados, com chips de códigos e um relatório código × programa

#### Scenario: Códigos em duas seções com editar por linha
- **WHEN** a tela Códigos é exibida
- **THEN** há 2 seções (códigos simples × blocos), cada linha com ação "Editar" e input editável com autocomplete

### Requirement: Mockup é um painel real, sem textos explicativos
O mockup SHALL ser um painel real — apenas os elementos e o que dá para clicar. NÃO SHALL conter textos informativos, legendas didáticas nem números explicativos fora dos lugares previstos (contador de escopo no rodapé; contagem real só na janela de revisão).

#### Scenario: Sem números fora do lugar
- **WHEN** o avaliador percorre a tela Lote fora da janela de revisão
- **THEN** não há contagem de impacto ("quantos serão afetados") na lista nem textos explicativos soltos
