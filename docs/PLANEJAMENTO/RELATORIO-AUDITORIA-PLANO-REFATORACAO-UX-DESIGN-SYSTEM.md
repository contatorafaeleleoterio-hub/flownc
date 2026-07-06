> **SUPERADO (2026-07-06)** — consolidado em `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`; especificação vigente das correções: `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`. Referência histórica.

# Relatorio tecnico de auditoria - Plano de refatoracao UX / Design System do FlowNC

Data: 2026-07-05
Escopo: auditoria tecnica do plano de 14 fases anexado em `pasted-text.txt`, cruzando o plano com o estado real do repo.
Regra desta entrega: somente leitura e documentacao. Nenhuma fase foi implementada.

## Sincronizacoes realizadas

- Nenhuma sincronizacao documental foi necessaria para iniciar a auditoria. O contrato visual, o Design System e o guia de interacoes estao coerentes com o app real atual.
- Observacao importante, mas fora do escopo de correcao documental: `flownc/data/maquinas/index.json` ainda esta legado com apenas `torno-nardini`, enquanto o codigo do store ja trabalha com `maq-01` a `maq-05`. Isso afeta a Fase 11 e foi registrado em Observacoes Gerais.

## Mapa rapido

| Fase | Status tecnico resumido |
|---|---|
| 1 | Parcial. DS e contrato ja possuem a maior parte dos tokens, estados e botoes; falta consolidar a regra no app legado e alinhar o toggle de menu ao contrato unico. |
| 2 | Parcial. A base de layout existe, mas a meta de "10 programas visiveis sem scroll" ainda depende de ajuste fino de densidade e viewport. |
| 3 | Parcial, com risco de colisao semantica. O clique no lapis ja entra em modo de edicao, mas hoje ele remove a chip e nao existe modo de edicao claro com salvar/cancelar. |
| 4 | Quase pronta, com um caveat. Overflow com `+N` e avisos visiveis ja existem; o modo `.editing` ainda comprime chips em letras e precisa ser tratado com cuidado. |
| 5 | Ausente. Existe badge de aviso inline, nao coluna exclusiva. |
| 6 | Parcial. O botao Editar ainda fica na acao da direita, nao perto do nome/indicadores. |
| 7 | Parcial. O menu colapsa manualmente, mas nao recolhe automaticamente ao abrir pasta/adicionar programas e nao ha regra persistente "fechado ate pedir". |
| 8 | Ausente. Ha onboarding e dicas locais, mas nao um modo guiado de verdade, com bloqueio de etapas e reinicio. |
| 9 | Provavelmente ja atendida no contrato atual. Nao encontrei favicon/panel icon ativo no HTML canonic. |
| 10 | Parcial e com conflito real. A sidebar ainda tem `overflow-y:auto`, entao scroll continua permitido. |
| 11 | Parcial, mas com dado legado que distorce o estado inicial. O codigo suporta MAQ-01..05, o index persistido ainda expoe so `Torno Nardini`. |
| 12 | Parcial. Existe base de biblioteca operacional e um manual Fanuc em markdown, mas nao existe ainda a secao de referencia integrada. |
| 13 | Ausente. Ha stub visual, nao ha fluxo de bug report. |
| 14 | Parcial. Ha varios microfeedbacks e respeitos a reduced motion, mas ainda falta criterio de curadoria por contexto. |

## Fase 1 - Atualizacao do Design System

### Mapeamento

- `docs/_canonico/03-DESIGN-SYSTEM.html`
- `docs/_canonico/04-DESIGN-SYSTEM.md`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- `flownc/ui/web_shell.py`
- `flownc/ui/web_bridge.py`
- Fallback legado Qt: `flownc/ui/components/top_bar.py`, `flownc/ui/components/rail.py`, `flownc/ui/style.qss`

### Validacao de viabilidade

- Viavel na arquitetura atual.
- O contrato ja possui botao primario, secundario, ghost, icon buttons, estados de focus, badges, toggle do menu, seletor de maquina e a maior parte dos tokens pedidas.
- O ponto de atencao e a coexistencia com o fallback Qt. Se a mudanca nao ficar restrita ao HTML contrato e ao DS, a manutencao duplica.

### Sugestoes de resolucao

- Tratar o HTML contrato como fonte unica para os botoes e seus estados.
- Reaproveitar os componentes ja catalogados em `04-DESIGN-SYSTEM.md`, em especial `cta`, `ghost`, `iconly`, `tb-ic`, `sbnav-toggle`, `machine-select` e os badges de chip.
- Se a meta for substituir um botao circular antigo, conferir antes se o alvo real e o contrato HTML ou um resquicio do fallback Qt.

### Pendencias e duvidas em aberto

- O plano quer "um Design System novo" ou apenas consolidar o que ja existe?
- O fallback Qt precisa receber paridade visual ou pode ser considerado fora de escopo ate o Gate 7?

## Fase 2 - Regras de dimensoes do sistema

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:391`, `:411`, `:431`, `:589`, `:624`, `:1052`, `:1117`, `:1245`
- `docs/_canonico/04-DESIGN-SYSTEM.md`
- `docs/_canonico/10-RESPONSIVIDADE.md`
- `flownc/ui/web_bridge.py:198`, `:217`, `:241`, `:264`, `:629`, `:647`

### Validacao de viabilidade

- Viavel e majoritariamente de ajuste fino de layout.
- A estrutura ja limita scroll global do documento e concentra o overflow em regioes internas.
- A meta de "10 programas visiveis simultaneamente" depende do viewport alvo. Sem um viewport de referencia formal, o criterio fica subjetivo.

### Sugestoes de resolucao

- Tratar a regra como um problema de densidade: largura do explorer, altura de linha, altura do topo/rodape e estado da barra lateral.
- Reaproveitar a compactacao ja presente no contrato: `file-list-wrap`, `explorer-wrap`, `resumo-bar`, `side-panel`, `sbnav-toggle`.
- Validar contra um viewport fechado de referencia, por exemplo o menor notebook real que o time quer suportar.

### Pendencias e duvidas em aberto

- Qual viewport e a referencia oficial? 1366x768, 1600x900 ou outro?
- A exigencia "sem scroll" vale apenas para a lista de programas ou para toda a area util da tela?

## Fase 3 - Fluxo de edicao das alteracoes

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:3044`, `:3045`, `:3050`, `:3058`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:846`, `:909`, `:951`, `:3901`, `:3943`, `:4278`
- `flownc/ui/web_bridge.py:492`, `:520`, `:527`, `:581`, `:647`
- `flownc/core/models.py:43`

### Validacao de viabilidade

- Viavel, mas o estado atual ja usa `editing` para o editor 2D / layout de edicao da tela de lote.
- Hoje o lapis do chip chama `editChip(...)`, troca a aba, preenche os campos e remove a chip imediatamente, o que confirma o problema relatado pelo plano.
- Se o novo modo de edicao reutilizar o nome `editing`, vai colidir com a semantica atual da tela.

### Sugestoes de resolucao

- Separar duas ideias:
  - edicao do programa / editor 2D
  - edicao de uma configuracao ja montada no chip
- Manter a chip original ate a confirmacao de salvar, ou guardar uma copia-draft no estado de edicao.
- Reusar a ponte existente `createEdit`, `removeProgramEdit` e `removeEdit` so como backend de confirmacao, nao como sinal de "edição em progresso".

### Pendencias e duvidas em aberto

- O botao "Cancelar edicao" deve restaurar exatamente a ordem e o estado original da chip?
- "Salvar alteracoes" significa alterar a chip ja existente ou criar uma nova versao e substituir a anterior?

## Fase 4 - Indicadores das operacoes

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:454`, `:462`, `:487`, `:497`, `:508`, `:525`, `:547`, `:569`, `:909`, `:941`
- `flownc/ui/web_bridge.py:2599`, `:2601`, `:2612`, `:2677`, `:2684`, `:2751`
- `flownc/core/models.py:43`

### Validacao de viabilidade

- A regra principal do plano ja esta em boa parte implementada: indicadores nao somem quando ha espaco, avisos continuam visiveis e existe `+N` apenas para overflow real.
- O ponto sensivel e o modo `.screen#sc-lote.editing`, que compensa a visualizacao para caber em tela menor e troca os chips para letras.
- Se a interpretacao da Fase 4 for literal e absoluta, esse modo precisa ser revisado; se for apenas para o layout compacto da tela aberta no editor, o impacto e menor.

### Sugestoes de resolucao

- Tratar `+N` como excecao de largura real, nao como agrupamento de conveniencia.
- Manter `aviso` e `chip` como entidades separadas de forma renderavel.
- Revisar se a compressao por letra em `.editing` continua aceitavel agora que o plano pede clareza acima de economia de espaco.

### Pendencias e duvidas em aberto

- O modo `.editing` deve ser preservado como layout compacto ou eliminado em favor de um comportamento mais explicito?

## Fase 5 - Coluna exclusiva para avisos

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2696`, `:2700`, `:2715`, `:2717`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1135`, `:1138`
- `docs/_canonico/04-DESIGN-SYSTEM.md`

### Validacao de viabilidade

- Viavel, mas nao existente hoje.
- O contrato atual mostra o aviso inline no nome da linha, ao lado dos chips, nao em coluna propria.
- Isso e uma mudanca estrutural na grid do explorer, entao depende da fase de dimensao e precisa ser coordenada com a fase 6.

### Sugestoes de resolucao

- Reutilizar o badge `warn-badge`, mas movido para uma celula propria antes do nome do programa.
- Manter o texto de aviso curto e usar tooltip para detalhes longos.

### Pendencias e duvidas em aberto

- A nova coluna vai mostrar apenas a quantidade de avisos ou tambem o tipo principal do aviso?
- O cabeçalho deve perder outra coluna para compensar a largura extra?

## Fase 6 - Reposicionamento das acoes

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2703`, `:2710`, `:2713`, `:2717`, `:455`
- `docs/_canonico/04-DESIGN-SYSTEM.md` - referencia para botoes de acao compactos e botao rotulado
- `flownc/ui/web_bridge.py:295`, `:520`, `:527`

### Validacao de viabilidade

- Viavel.
- O botao Editar ainda fica no extremo direito da linha, entao a fase nao esta implementada no contrato atual.
- A mudanca faz sentido tecnico e visual, mas fica mais segura depois da Fase 5, para nao quebrar a nova coluna de avisos.

### Sugestoes de resolucao

- Aproximar o Editar do nome do programa ou do bloco de indicadores, reutilizando a variante compacta de botao ja catalogada no DS.
- Deixar Excluir no extremo direito, como o plano pede.

### Pendencias e duvidas em aberto

- Editar deve ficar antes ou depois dos indicadores?
- Excluir deve continuar com icone apenas ou manter rotulo em telas largas?

## Fase 7 - Comportamento do menu lateral

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:197`, `:202`, `:207`, `:244`, `:259`, `:267`, `:1430`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2498`, `:2522`
- `flownc/ui/web_bridge.py:198`

### Validacao de viabilidade

- Viavel e relativamente simples.
- O menu ja tem toggle manual e o painel direito de importacao usa `openImporter()` / `pickFolderIntoDrawer()`.
- O que nao existe e o comportamento automatizado pedido no plano: recolher ao entrar em "Adicionar Pasta" e permanecer recolhido ate o usuario pedir de volta.

### Sugestoes de resolucao

- Reusar a mesma classe de colapso da sidebar e disparar o recolhimento ao abrir o importador.
- Persistir o estado colapsado em um flag de UI, nao apenas no DOM.

### Pendencias e duvidas em aberto

- O colapso automatico deve acontecer tambem ao sair da tela de lote e voltar depois?
- A identidade do botao atual ja e suficiente ou o plano quer outro formato visual?

## Fase 8 - Modo guiado

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1884`, `:2158`, `:2164`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1052`, `:1633`, `:1948`, `:3261`, `:3262`
- `flownc/ui/web_bridge.py:165`, `:178`, `:183`

### Validacao de viabilidade

- Viavel, mas hoje ausente como produto.
- Ha boas fundacoes de microfeedback e onboarding local, porem nao existe a maquina de estados de tutorial que bloqueia acoes fora da etapa atual.

### Sugestoes de resolucao

- Construir o modo guiado como um fluxo explicito de etapas com estado persistente.
- Reaproveitar o modal de primeira execucao e a barra de ajuda apenas como superficie visual, nao como tutorial em si.
- Dims e opacidade na UI secundária precisam obedecer ao Design System para nao virar ruido visual.

### Pendencias e duvidas em aberto

- O tutorial precisa ser reiniciavel a qualquer momento ou apenas na primeira execucao?
- Acoes fora da etapa atual devem ser bloqueadas ou apenas explicadas?

## Fase 9 - Remocao de elementos desnecessarios

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`

### Validacao de viabilidade

- A fase parece trivial, mas a verificacao atual nao encontrou favicon/panel icon ativo no contrato HTML.
- Em outras palavras, nao ha alvo evidente para remover no HTML canonico atual.

### Sugestoes de resolucao

- Confirmar se o item existe em outra branch, em outro HTML ou em um asset embutido que nao apareceu na busca.
- Se a intencao era um simbolo dentro do painel e nao um favicon de pagina, a descricao precisa ser revista antes de codar.

### Pendencias e duvidas em aberto

- Qual arquivo contem exatamente o elemento a ser removido?

## Fase 10 - Menu lateral, regra de overflow

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:197`, `:198`, `:199`, `:200`, `:201`, `:207`, `:244`, `:245`, `:247`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1374`, `:1398`, `:1405`
- `docs/_canonico/04-DESIGN-SYSTEM.md`

### Validacao de viabilidade

- Viavel, mas existe conflito real com o comportamento atual.
- A sidebar hoje usa `overflow-y:auto` e inclusive estiliza scrollbar. Isso contradiz a regra do plano que proibe barra de rolagem no menu lateral.
- O agrupamento por seções ja existe, entao o problema nao e falta de estrutura - e excesso de conteudo para a largura/altura disponivel.

### Sugestoes de resolucao

- Remover o scroll interno da sidebar.
- Compactar e agrupar mais agressivamente os itens "em breve".
- Se necessario, converter grupos inteiros em subgrupos recolhiveis ao inves de exibir tudo em lista longa.

### Pendencias e duvidas em aberto

- O que fazer quando nao couber nem agrupado: esconder, comprimir ou transformar em popup de "em breve"?

## Fase 11 - Cabecalho (lista de maquinas)

### Mapeamento

- `flownc/core/machine_store.py:15`, `:22`, `:39`, `:45`, `:117`, `:142`, `:206`
- `flownc/data/maquinas/index.json`
- `flownc/ui/web_bridge.py:37`, `:49`, `:59`, `:70`, `:309`, `:313`, `:350`, `:401`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1313`, `:1316`, `:1320`, `:2082`, `:2087`

### Validacao de viabilidade

- Viavel, mas depende de dados e nao apenas de UI.
- O codigo de backend ja suporta cinco maquinas padrao editaveis.
- O estado persistido atual, porem, ainda esta legado com apenas `Torno Nardini`, entao o app real sobe com um cabecalho que nao bate com a meta do plano.

### Sugestoes de resolucao

- Migrar o `index.json` legado para o conjunto MAQ-01..05 sem perder dados por maquina.
- Manter o texto do seletor vindo de `state.machines` apenas, sem depender do stub inicial do HTML.
- Preservar a edicao de nome, mas decidir se o nome visivel e o `name` da maquina ou um alias editavel separado.

### Pendencias e duvidas em aberto

- O legado `Torno Nardini` sera descartado, renomeado para MAQ-01 ou mantido como origem historica?
- O plano quer apenas 3 maquinas visiveis por padrao ou a lista completa MAQ-01..05?

## Fase 12 - Biblioteca nova

### Mapeamento

- `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1398`, `:1400`, `:1405`, `:1410`
- `flownc/ui/web_bridge.py:37`, `:41`, `:70`, `:419`, `:466`
- `flownc/core/library_store.py`

### Validacao de viabilidade

- Viavel.
- Ha uma base real para a biblioteca operacional de snippets/codigos reutilizaveis.
- Tambem existe um manual Fanuc grande em markdown, mas ele esta como documento solto de planejamento, nao como secao navegavel da UI.

### Sugestoes de resolucao

- Separar claramente:
  - biblioteca de referencia tecnica
  - biblioteca operacional de snippets
- Evitar misturar o manual Fanuc com os snippets de edicao, porque os usos sao diferentes.
- Se a secao "Biblioteca" entrar no app, ela deve ser read-only por padrao e usar o material de conteudo como fonte, nao como motor de edicao.

### Pendencias e duvidas em aberto

- A secao Biblioteca sera nova tela, drawer ou grupo no menu lateral?
- O conteudo de manual vai viver em markdown, JSON estruturado ou ambos?

## Fase 13 - Popup para informar bugs

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1330`, `:1948`
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1823`, `:1884`
- `flownc/ui/web_bridge.py:165`, `:178`, `:183`

### Validacao de viabilidade

- Viavel, mas hoje praticamente ausente.
- O botao existe so como stub "Em breve".
- Falta superficie de formulario, persistencia, destino e regra de uso.

### Sugestoes de resolucao

- Reusar a moldura de modal do app para manter consistencia visual.
- Se a prioridade for baixa interrupcao, avaliar um drawer ou painel retratil antes de inventar outro popup pesado.

### Pendencias e duvidas em aberto

- Modal, drawer ou painel retratil?
- O reporte fica so local ou vai para alguma fila/remetente externo?
- E-mail continua opcional como no plano, ou nem precisa aparecer no primeiro corte?

## Fase 14 - Microinteracoes

### Mapeamento

- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:49`, `:51`, `:52`, `:73`, `:120`, `:164`, `:417`, `:462`, `:497`, `:521`, `:543`, `:682`, `:720`, `:789`, `:793`, `:842`, `:1048`, `:1068`, `:1121`, `:1126`, `:1245`, `:1260`, `:1884`, `:1948`
- `flownc/ui/web_bridge.py:595`, `:629`, `:647`, `:717`

### Validacao de viabilidade

- Viavel e em boa parte ja presente.
- O contrato ja tem transicoes sutis, toast com acao, feedback de salvamento, banner de stale, foco visivel e respeito a `prefers-reduced-motion`.
- O risco aqui e excesso de pequenas animacoes sem criterio, o que pode comprometer a leitura industrial do painel.

### Sugestoes de resolucao

- Curar as microinteracoes por contexto:
  - confirmacao
  - salvamento
  - stale / sincronizacao
  - status aplicado
  - onboarding
- Manter animacao curta, simples e funcional; evitar motion "decorativo" onde o usuario so quer executar a tarefa.

### Pendencias e duvidas em aberto

- Quais estados realmente merecem movimento e quais devem ficar estaticos?
- O modo guiado da Fase 8 vai exigir novas microanimacoes ou pode reutilizar as atuais?

## Observacoes gerais

- A base do FlowNC ja esta bastante adiantada para um plano de UX/design system: o contrato HTML, o Design System e a ponte Python ja cobrem muita coisa da lista.
- As fases mais caras nao sao as "visuais puras", e sim as que exigem nova semantica de estado: Fase 3, Fase 8, Fase 11, Fase 12 e Fase 13.
- `screen#sc-lote.editing` e um estado existente da UI, usado para o editor 2D e para o layout compacto da tela de lote. Nao reuse esse nome como "modo de edicao de chip" sem separar a semantica.
- O menu lateral hoje ainda permite scroll interno. Isso e o principal conflito direto com o plano.
- O contrato ja tem varias fundacoes que o plano pode reaproveitar sem reiniciar do zero: `sbnav-toggle`, `drawer-rail`, `tabs-wrap`, `warn-badge`, `chip-more`, `aviso`, `guidebar`, `stale-banner`, `save-fb`, `machine-select` e `toast/snackbar`.
- O arquivo `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md` existe como conteudo robusto, mas nao esta integrado como superficie de referencia dentro da UI.
- Se o proximo agente for transformar este audit em plano de execucao, o primeiro passo real deve ser fechar as decisoes pendentes de Fase 3, 8, 11, 12 e 13.
