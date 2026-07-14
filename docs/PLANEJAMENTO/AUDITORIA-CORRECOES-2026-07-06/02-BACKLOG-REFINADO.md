# Backlog REFINADO (vigente) — 2026-07-06

> **Este documento SUBSTITUI o `01-BACKLOG.md`** após a entrevista de refinamento com o Mestre. Todas as decisões estão fechadas — nenhuma tarefa depende de suposição. Executar na ordem, uma por sessão, gate "pode seguir".
> Regras transversais: MOCKUP PRIMEIRO (DS `03/04` → contrato `01` → app), pytest/ruff/mypy verdes no venv `flownc/.venv`, revisão visual ao fim de tarefas visuais.

## ⚠️ Aviso de verificação de anchors (checado em 14/07/2026, disambiguation)

As tarefas abaixo foram escritas em 06/07 citando IDs, classes CSS e números de linha específicos de `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. Uma checagem em 14/07 (8 dias de trabalho depois, incluindo o Redesign Geral P1–P4) achou **divergência real** entre o que o backlog descreve e o arquivo atual. Antes de iniciar qualquer tarefa desta lista, **relocalizar os elementos por conteúdo (grep), nunca confiar nos números de linha citados** — eles são só uma pista de 06/07, não uma referência atual. Achados específicos:
- **Tarefa 1** (remover Acesso rápido do contrato): grep em 14/07 por `explorer-quick-btn`, `explorer-quick-menu`, `toggleQuickAccessMenu`, `explorer-actions-bar__quick` e pelos botões "Copiar/Renomear/Duplicar/Apagar" da barra de ações **não encontrou nenhuma ocorrência** no contrato atual. O alvo desta tarefa pode já ter sido removido (ou a barra foi reestruturada por outro trabalho). **Antes de mexer: confirmar visualmente na tela Lote se ainda existe algum resíduo de Acesso rápido; se não existir, esta tarefa já está feita do lado do contrato — reportar ao Mestre em vez de executar às cegas.**
- **Tarefa 2** (remover `getQuickAccessFolders` da bridge): anchors CONFIRMADOS válidos em 14/07 — `flownc/ui/web_bridge.py`: `getQuickAccessFolders` (linha 348), `openQuickAccessFolder` (linha 365), `_remember_quick_access` (linha 1184), `_quick_access_folders` (linha 188). Esta tarefa segue necessária independente do resultado da tarefa 1.
- **Tarefa 3** (reordenar colunas + coluna Tipo): a função `renderFiles()` está hoje na **linha 2754** (não mais ~3324-3361). A estrutura atual da linha da lista tem só **5 colunas de grid** (`.exprow{grid-template-columns:28px minmax(0,1fr) 116px 76px 176px}`, linha 442): Checkbox(28px) · **Nome+Indicadores juntos** numa única célula `.nm-line` (linha 2789, contém nome + badges de `execBadge()`/`warnBadge()` + `.chips-cell`) · Modificado(116px) · Tamanho(76px) · Ações (Editor2D+Excluir já juntos numa única célula `.act`, linha 2792). **Não existe coluna Tipo hoje.** O valor já vem pronto do backend (`f.type`, ex. "NC"/"TXT" — `flownc/ui/web_bridge.py:141`), só falta renderizar. A ordem oficial da decisão ("Área dos indicadores" **separada** de "Programa") implica separar o que hoje é uma célula única (`.nm-line`) em duas colunas de grid — isso é uma mudança estrutural, não um simples reposicionamento. **Se essa separação não for a intenção real, confirmar com o Mestre antes de implementar** (alternativa: manter indicadores dentro da célula Programa e só adicionar a coluna Tipo).
- **Tarefa 4** (botão textual "Editor 2D"): grep em 14/07 mostra que o botão da linha **já é textual** — `<button class="btn-rowedit lbl" onclick="openEditor(${fi})" title="Editar no Editor 2D">Editor2D</button>` (linha 2792), sem ícone de lápis. **Esta tarefa parece já concluída no contrato.** Confirmar visualmente antes de reabrir trabalho aqui.
- **Tarefa 5** (alinhamento vertical dos indicadores): a classe `warn-slot` citada **não existe** — os indicadores de aviso/execução são gerados pelas funções `execBadge()` (linha 2702) e `warnBadge()` (linha 2732), renderizados inline dentro de `.nm-line` junto com `.chips-cell` (linha 453). Usar essas funções/classe como referência real, não `warn-slot`.
- **Tarefa 7** (menus de ações fora do Editor 2D): a "barra de ações do Lote" citada como referência de comparação não foi localizada com o nome `explorer-actions-bar` (mesma divergência da tarefa 1) — confirmar visualmente qual é a barra de ações atual antes de comparar com `.editwrap` (linha 945/1605, este anchor confirmado válido).
- **Tarefas 6, 8, 9, 10, 11, 14**: anchors principais conferidos e ainda válidos (`.explorer-wrap` linha 430/1591, `.sbnav-toggle` linha 258/1434, `#empty-state` linha 402/1549, texto "Adicionar pasta" linha 1737). Pequeno desvio de linha (±20) é esperado, sem impacto de estrutura.
- **Tarefas 12 e 13** (guia automático + revisão do guia): 🗄️ **arquivadas em 14/07 a pedido do Mestre** — o guia de primeiros passos não será adicionado agora. Deixaram de fazer parte do plano ativo; conteúdo preservado nas seções `### 12.`/`### 13.` como referência, caso seja retomado no futuro.

**Definição de termo:** "Indicadores" (usado nas tarefas 3, 5, 9, 11) = os badges/chips que aparecem ao lado do nome do programa: badge de execução (`execBadge()`), badge de aviso (`warnBadge()`) e os chips de alteração (`.chips-cell`, tipo "Substituir X→Y"). Hoje os três ficam juntos, dentro da mesma célula do nome (`.nm-line`).

## Índice de acompanhamento (fonte única — riscar ao concluir, nunca remover nem renumerar)

1. Remover Acesso rápido do contrato — Tirar botão/menu/JS/CSS do `01`; barra permanece. — **Modelo pequeno**
2. Remover quick access da bridge — Excluir `getQuickAccessFolders` + testes. — **Modelo pequeno**
3. Reordenar colunas da lista + coluna Tipo — Aplicar ordem oficial da grade no `01`/DS. — **Modelo avançado**
4. Botão textual "Editor 2D" — Substituir o lápis pelo rótulo textual. — **Modelo pequeno**
5. Alinhamento vertical dos indicadores — Slots fixos; indicador menor não desloca os demais. — **Modelo intermediário**
6. Altura da lista (10 programas) + topo — Travar densidade e reorganizar o topo do painel. — **Modelo intermediário**
7. Menus de ações fora do Editor 2D — Verificar/remover réplica indevida. — **Modelo pequeno**
8. Botão do menu retrátil retangular — Redondo → retangular sutil, replicado no DS. — **Modelo pequeno**
9. Estado inicial minimalista — Textos curtos, botão redimensionado, tela limpa. — **Modelo intermediário**
10. Pulsação laranja no botão principal — Animação lenta até a primeira pasta. — **Modelo pequeno**
11. Hierarquia visual inicial — Controles discretos + sidebar recolhida por padrão. — **Modelo pequeno**
~~12. Guia automático pós-boas-vindas — Iniciar guia sozinho com mensagem de introdução. — **Modelo intermediário**~~ 🗄️ arquivado 14/07 — guia de primeiros passos adiado, decisão do Mestre
~~13. Revisão das etapas do guia — Corrigir etapa final e coerência do fluxo. — **Modelo intermediário**~~ 🗄️ arquivado 14/07 — guia de primeiros passos adiado, decisão do Mestre
14. Atualizar DS e plano-base — Barra sem quick access + exceção dos testes. — **Modelo pequeno**
~~15. Restaurar/arquivar ANALISE-MELHORIAS-UX — `git restore` + mover ao arquivo morto. — **Modelo pequeno**~~ ✅ 06/07
~~16. Cabeçalhos SUPERADO — Marcar os 2 planos de origem. — **Modelo pequeno**~~ ✅ 06/07
~~17. Arquivar planos concluídos + .bak — Lista aprovada → `_arquivo/2026-07-06/` (mantidos c/ ressalva: PLANO-VERIFICACAO-REFATORACAO, PLANO-CAPTURA-EMAIL, PLANO-UNIFICADO-UX-EXPLORER*). — **Modelo pequeno**~~ ✅ 06/07
~~18. Sincronizar PLAN.md e HANDOFF.md — Estado real + frente ativa = este backlog. — **Modelo pequeno**~~ ✅ 06/07

---

## Decisões fechadas na entrevista (06/07)

- **Barra de ações:** permanece, só o botão **Acesso rápido** sai.
- **Lista de programas — ordem oficial das colunas:** Checkbox · Programa · Área dos indicadores · **Tipo do arquivo** · Data de modificação · Tamanho · Botão **Editor 2D** · Botão Excluir. (Tipo imediatamente antes de Modificado.)
- **Botão de edição da linha:** deixa de ser só ícone de lápis; vira botão **textual "Editor 2D"** (consistência com o menu). Excluir permanece como está.
- **Menus de ações (editar/copiar etc.):** pertencem SÓ ao painel Editor lotes; **não podem existir no Editor 2D** — verificar e remover réplicas.
- **Altura da lista:** ≥10 programas visíveis; reorganizar/otimizar o topo do painel de configurações para liberar área, sem desorganizar a interface.
- **Indicadores:** alinhamento vertical idêntico em todas as linhas — indicador menor não pode deslocar os demais (colunas/slots fixos; qualquer abordagem estável serve).
- **Botão do menu retrátil:** hoje redondo; deve ser **retangular sutil**, replicado no Design System.
- **Estado inicial (sem pastas):** minimalista — textos curtos e diretos ("Adicionar pasta"), sem parágrafos explicativos; botão principal em destaque com **pulsação lenta em tom alaranjado** (aparece/desaparece) até a primeira pasta ser adicionada; demais controles discretos/levemente opacos; **menu lateral recolhido por padrão** na primeira utilização.
- **Guia de primeiros passos:** decisão original — após a tela de boas-vindas ser confirmada, o guia inicia **automaticamente** (sem depender do botão de ajuda); começa com mensagem de introdução ("primeira utilização guiada" — texto ajustável); revisar TODAS as etapas — a **etapa final está incorreta/confusa** (destaques, botão esperado, sequência, coerência instrução↔interface). 🗄️ **Arquivada em 14/07** — não será implementada agora (decisão do Mestre); tarefas 12/13 removidas do plano ativo.
- **Testes:** aceitar cobertura embutida em `test_web_bridge.py` como está; apenas registrar a exceção no plano-base.

## Tarefas (ordem de execução)

> Cada tarefa abaixo foi quebrada em passos atômicos (1 verbo de ação por passo + 1 critério de conclusão mensurável, sem inferência). Executar um passo por vez, na ordem N.1 → N.2 → ...; o critério de conclusão de cada passo é o que decide se pode avançar para o próximo.
> Cada tarefa tem um bloco **Resiliência** com o que fazer se algum passo falhar e como confirmar sucesso antes de avançar para a próxima tarefa do índice. Passos marcados **[CRÍTICO]** tocam arquivo compartilhado (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` ou `flownc/ui/web_bridge.py`) ou são pré-requisito estrutural de outras tarefas — falha ali exige parar e resolver antes de continuar, nunca seguir em frente com o arquivo quebrado.
> **Regra geral de parada segura:** se qualquer passo de edição deixar o contrato sem carregar, gerar erro no console, ou quebrar `pytest`/`ruff`/`mypy`, reverter o arquivo tocado com `git diff <arquivo>` (revisar) seguido de `git checkout -- <arquivo>` (descartar), nunca commitar um estado quebrado, e reportar ao Mestre antes de tentar de novo.

### 1. Remover o "Acesso rápido" do contrato — Modelo pequeno — ⚠️ verificar primeiro
Alvo original: `#explorer-quick-btn`, `#explorer-quick-menu`, `toggleQuickAccessMenu`, CSS `explorer-actions-bar__quick`/`explorer-quick-menu` em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. Botões Copiar/Renomear/Duplicar/Apagar não são tocados. Não tocar na bridge (isso é a tarefa 2).
1. **Verificar** — rodar `grep -ri quick docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`. Critério: comando executado, resultado (vazio ou com ocorrências) anotado.
2. **Decidir** — se o passo 1 voltou vazio, marcar esta tarefa como já concluída no contrato e parar aqui, sem editar nada; se voltou com ocorrências, seguir para o passo 3. Critério: decisão registrada.
3. **Remover** — apagar do contrato `01` cada elemento (HTML, função JS, regra CSS) encontrado no passo 1. **[CRÍTICO — edita o contrato compartilhado]** Critério: `grep -ri quick docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` retorna vazio.
4. **Verificar** — abrir a tela Lote no app e checar o console de erros. Critério: nenhum erro de JavaScript relacionado a quick access no console.

**Resiliência:** se o passo 3 quebrar o carregamento da tela Lote ou o passo 4 mostrar erro no console, reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --` e refazer a remoção elemento a elemento (não em bloco). Sucesso antes de avançar para a tarefa 2: passo 4 sem erro no console E grep do passo 3 vazio.

### 2. Remover `getQuickAccessFolders` da bridge e testes — Modelo pequeno — depende da 1
Anchors confirmados em `flownc/ui/web_bridge.py`: `getQuickAccessFolders` (linha 348), `openQuickAccessFolder` (linha 365), `_remember_quick_access` (linha 1184), `_quick_access_folders` (linha 188).
1. **Remover** — apagar de `flownc/ui/web_bridge.py` os métodos/atributos `getQuickAccessFolders`, `openQuickAccessFolder`, `_remember_quick_access`, `_quick_access_folders` e toda chamada a eles. **[CRÍTICO — edita a bridge compartilhada]** Critério: `grep -ri quick flownc/ui/web_bridge.py` retorna vazio.
2. **Remover** — apagar de `flownc/tests/test_web_bridge.py` os testes que cobrem quick access. Critério: `grep -ri quick flownc/tests/test_web_bridge.py` retorna vazio.
3. **Verificar** — rodar `pytest` no venv `flownc/.venv`. **[CRÍTICO — gate de regressão]** Critério: suíte passa, 0 falhas.

**Resiliência:** se o passo 3 (pytest) falhar, não avançar para a tarefa 3; reverter `flownc/ui/web_bridge.py` e `flownc/tests/test_web_bridge.py` com `git checkout --`, reler quais testes quebraram e refazer a remoção de forma incremental (um método por vez). Sucesso antes de avançar: pytest com 0 falhas E grep vazio nos dois arquivos.

### 3. Reordenar colunas da lista e exibir a coluna Tipo — Modelo avançado — **[CRÍTICO]**
Estrutura atual (checada 14/07): `.exprow`/`.exphead` (CSS linha 433/442) têm 5 colunas de grid; `renderFiles()` está na linha 2754. Nome e Indicadores hoje ficam juntos numa única célula `.nm-line` (linha 2789); Editor2D e Excluir já ficam juntos numa única célula `.act` (linha 2792). Não existe coluna Tipo. O valor do tipo já vem pronto em `f.type` do backend (`web_bridge.py:141`/148, ex. "NC"/"TXT").
1. **Perguntar** — confirmar com o Mestre: "Indicadores" vira coluna de grid própria (separada de "Programa"), ou continua dentro da mesma célula, só acrescentando a coluna Tipo? Critério: resposta do Mestre registrada (uma das duas opções).
2. **Editar** — atualizar `grid-template-columns` de `.exprow` e `.exphead` no contrato `01` para incluir a coluna Tipo (e a coluna Indicadores, se o passo 1 escolheu separá-la). **[CRÍTICO]** Critério: contrato renderiza sem sobreposição de colunas.
3. **Editar** — em `renderFiles()` (contrato `01`), adicionar a célula que renderiza `f.type` na nova coluna Tipo. **[CRÍTICO]** Critério: cada linha da lista mostra o texto do tipo (ex.: "NC", "TXT").
4. **Reordenar** — ajustar a ordem das células em `renderFiles()` para: Checkbox · Programa · Indicadores · Tipo · Modificado · Tamanho · Editor2D · Excluir. **[CRÍTICO]** Critério: inspeção visual confirma essa ordem exata.
5. **Editar** — atualizar a anatomia da linha no DS (`03`/`04`) para espelhar a nova ordem de colunas. Critério: DS mostra a mesma ordem do contrato.
6. **Verificar** — rodar `pytest`, `ruff` e `mypy` no venv `flownc/.venv`. **[CRÍTICO — gate de regressão]** Critério: os três passam sem erro.
7. **Verificar** — comparar contrato renderizado com o DS lado a lado. Critério: aprovação visual registrada do Mestre.

**Resiliência:** se o passo 1 não obtiver resposta do Mestre, parar aqui — não presumir qual das duas opções usar (é uma decisão estrutural, não estética). Se qualquer edição dos passos 2–4 quebrar o layout (colunas sobrepostas, lista não renderiza, `renderFiles()` lança erro no console), reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --` e refazer os passos um de cada vez, testando no navegador entre cada um. Se o passo 6 falhar, não avançar para a tarefa 4; corrigir o CSS/JS até os três verdes. Sucesso antes de avançar: passo 6 verde E passo 7 aprovado pelo Mestre.

### 4. Substituir o lápis pelo botão textual "Editor 2D" — Modelo pequeno — ⚠️ pode já estar feito
Anchor: `.btn-rowedit` no contrato `01`, hoje linha 2792. Depende do resultado da tarefa 3 (posição final da coluna de ações).
1. **Verificar** — abrir o contrato `01` e checar se `.btn-rowedit` já exibe o texto "Editor2D" sem ícone de lápis. Critério: confirmação visual sim/não anotada.
2. **Decidir** — se o passo 1 confirmou que já está textual, pular para o passo 4; se ainda mostra ícone de lápis, seguir para o passo 3. Critério: decisão registrada.
3. **Editar** — trocar o ícone de lápis por texto "Editor 2D" em `.btn-rowedit` no contrato `01`. **[CRÍTICO]** Critério: botão exibe só texto, sem `<svg>` de lápis.
4. **Editar** — atualizar o componente de botão de linha no DS (`03`/`04`) para a versão textual. Critério: DS mostra o mesmo botão textual do contrato.
5. **Verificar** — checar que o botão Excluir da linha não foi alterado. Critério: Excluir mantém o mesmo ícone e `onclick` de antes.

**Resiliência:** se o passo 3 remover o `onclick="openEditor(...)"` junto com o ícone (perda de função, não só de visual), reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --` e refazer trocando só o conteúdo visual do botão, preservando o atributo `onclick`. Sucesso antes de avançar: passo 5 confirma Excluir intacto E o botão mostra o texto "Editor 2D" com a função de abrir o editor funcionando (clicar realmente abre o Editor 2D).

### 5. Alinhamento vertical fixo dos indicadores — Modelo intermediário — depende da 3
Fontes reais dos indicadores (a classe `warn-slot` citada originalmente não existe): `execBadge()` (linha 2702), `warnBadge()` (linha 2732), `.chips-cell` (CSS linha 453) — hoje todos dentro de `.nm-line` (linha 2789).
1. **Editar** — definir largura fixa (slot estável) para a área que contém `execBadge()`, `warnBadge()` e `.chips-cell` no contrato `01` (dentro de `.nm-line`, ou dentro da coluna Indicadores se a tarefa 3 a criou separada). **[CRÍTICO]** Critério: regra CSS de largura fixa presente no arquivo.
2. **Testar** — no navegador, colocar lado a lado uma linha com indicador curto e outra com indicador longo. Critério: as colunas Modificado/Tamanho/Ações permanecem alinhadas verticalmente entre as duas linhas.
3. **Verificar** — checar o overflow `+N` (`chip-more`) e o estado `chip-editing` após a mudança. Critério: `+N` aparece quando há mais chips do que cabem; o estado de edição continua visualmente distinto.
4. **Verificar** — rodar `pytest` no venv `flownc/.venv`. **[CRÍTICO — gate de regressão]** Critério: suíte passa sem falhas novas.

**Resiliência:** se o passo 1 quebrar o overflow `+N` ou o estado `chip-editing` (detectado no passo 3), reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --` e refazer com uma largura de slot diferente, testando o passo 3 de novo antes de seguir. Se o passo 4 falhar, não avançar para a tarefa 6. Sucesso antes de avançar: passos 2 e 3 confirmados visualmente E pytest verde.

### 6. Altura da lista: 10 programas visíveis + reorganização do topo — Modelo intermediário — depende das 1, 3, 4 e 5 — **[CRÍTICO]**
1. **Editar** — travar `height`/`min-height` de `.exprow` e da área `.explorer-wrap` (CSS linha 430) no contrato `01`. **[CRÍTICO]** Critério: medindo em resolução 1366×768, 10 linhas de programa ficam visíveis sem rolagem da página.
2. **Reorganizar** — ajustar o layout do topo do painel (busca, barra de ações, cabeçalhos) no contrato `01` para liberar a altura necessária ao passo 1. **[CRÍTICO]** Critério: nenhum controle do topo fica sobreposto ou inacessível.
3. **Editar** — registrar as medidas finais (altura de linha, altura do topo) no DS (`03`/`04`). Critério: DS lista os valores numéricos usados.
4. **Verificar** — revisão visual em 1366×768. Critério: aprovação registrada do Mestre.

**Resiliência:** esta tarefa é pré-requisito de nenhuma outra tarefa restante, mas mexe na área usada por todas — se os passos 1–2 quebrarem a densidade (menos de 10 linhas) ou sobrepuserem controles do topo, reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --` e ajustar as medidas de novo antes de pedir revisão. Sucesso antes de avançar: passo 4 aprovado pelo Mestre em 1366×768 (não avançar com aprovação pendente).

### 7. Garantir que os menus de ações não existam no Editor 2D — Modelo pequeno
`.editwrap` é o anchor confirmado (CSS linha 945, markup linha 1605). O nome "barra de ações do Lote" precisa ser confirmado visualmente (o nome `explorer-actions-bar` citado originalmente não foi encontrado em 14/07).
1. **Verificar** — abrir a tela Lote e anotar o nome de classe/ID real da barra de ações atual (usar o inspetor do navegador/QWebEngine). Critério: nome de classe/ID anotado.
2. **Verificar** — abrir a superfície do Editor 2D (`.editwrap`) e checar se algum item da barra identificada no passo 1 foi replicado ali. Critério: lista de elementos replicados anotada (pode ser vazia).
3. **Decidir** — se a lista do passo 2 está vazia, marcar a tarefa como concluída e parar aqui; se não, seguir para o passo 4. Critério: decisão registrada.
4. **Remover** — apagar de dentro de `.editwrap` (contrato `01`) os elementos replicados encontrados no passo 2. **[CRÍTICO]** Critério: `.editwrap` não contém mais esses elementos.
5. **Verificar** — confirmar que as ações de arquivo (editar/copiar etc.) só aparecem no painel Editor lotes. Critério: inspeção visual confirma ausência delas no Editor 2D.

**Resiliência:** se o passo 4 remover um elemento que na verdade era necessário no Editor 2D (funcionalidade quebrada, ex.: um botão que o Editor 2D usa de verdade e não é réplica), reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --`, reclassificar item a item (réplica vs. uso legítimo) antes de remover de novo. Sucesso antes de avançar: passo 5 confirma ausência no Editor 2D E o Editor 2D continua funcionando normalmente (abrir, editar, salvar).

### 8. Botão do menu retrátil retangular sutil — Modelo pequeno
Anchor confirmado: `.sbnav-toggle` (contrato `01`, CSS linha 258, markup linha 1434).
1. **Editar** — trocar `border-radius` de `.sbnav-toggle` no contrato `01` de redondo para retangular sutil, mantendo posição no meio da divisão, rotação do ícone (`.sbnav-toggle.is-collapsed svg`) e persistência de estado. Critério: botão renderiza com cantos retangulares suaves, no lugar de antes.
2. **Editar** — atualizar o componente "gaveta retrátil" no DS (`03`) com o novo formato. Critério: DS mostra o mesmo formato do contrato.
3. **Verificar** — mostrar o resultado ao Mestre. Critério: aprovação visual registrada.

**Resiliência:** se o passo 1 quebrar a função do botão (toggle não abre/fecha a sidebar, ícone não gira mais), reverter `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` com `git checkout --` e refazer só a propriedade `border-radius`, sem tocar em `onclick`/JS. Sucesso antes de avançar: passo 3 aprovado pelo Mestre E o toggle continua funcional (clicar recolhe/expande a sidebar).

### 9. Estado inicial minimalista (sem pastas) — Modelo intermediário
Anchor confirmado: `#empty-state` (contrato `01`, CSS linha 402, markup linha 1549); texto atual "Adicionar pasta" já existe na linha 1737.
1. **Editar** — reduzir o texto da superfície `#empty-state` no contrato `01` para uma instrução curta (ex.: "Adicionar pasta"), removendo qualquer parágrafo explicativo longo. Critério: texto do estado vazio tem no máximo 1 linha curta, sem parágrafo `<p>` explicativo.
2. **Editar** — redimensionar o botão principal do estado vazio conforme o novo destaque desejado. Critério: botão redimensionado, visível na revisão.
3. **Verificar** — revisão visual da tela vazia. Critério: aprovação registrada do Mestre.

**Resiliência:** mudança cosmética e isolada (não quebra funcionalidade) — se o Mestre não aprovar na revisão do passo 3, ajustar texto/tamanho e repetir o passo 3, sem precisar reverter via git. Sucesso antes de avançar: passo 3 aprovado.

### 10. Pulsação laranja no botão principal até a primeira pasta — Modelo pequeno — depende da 9
1. **Editar** — criar uma regra `@keyframes` de pulsação (variação de `opacity`, tom alaranjado da marca) e aplicá-la ao botão "Adicionar pasta" no contrato `01`. Critério: a animação usa só `transform`/`opacity`, em loop lento (aparece/desaparece).
2. **Editar** — adicionar `@media (prefers-reduced-motion: reduce)` desativando essa animação. **[CRÍTICO — requisito de acessibilidade, não opcional]** Critério: com a preferência ativada no navegador, o botão não pulsa.
3. **Editar** — condicionar a animação a rodar só enquanto não houver pasta adicionada (JS do estado vazio). Critério: depois de adicionar a primeira pasta, o botão para de pulsar.
4. **Editar** — documentar a animação (nome, duração, propriedades) no DS. Critério: DS lista a animação com esses parâmetros.

**Resiliência:** não considerar esta tarefa concluída se o passo 2 falhar (animação sem respeitar `prefers-reduced-motion` é regressão de acessibilidade, não detalhe estético). Se o passo 3 não parar a animação após adicionar pasta, revisar a condição de estado antes de seguir — não deixar rodando indefinidamente. Sucesso antes de avançar: passos 2 e 3 testados manualmente (alternar a preferência do SO/navegador e simular adicionar uma pasta).

### 11. Hierarquia visual inicial + menu recolhido por padrão — Modelo pequeno — depende da 9
1. **Editar** — aplicar opacidade reduzida aos controles secundários do painel (contrato `01`) enquanto não houver pasta adicionada. Critério: controles secundários visivelmente mais discretos que o botão "Adicionar pasta".
2. **Editar** — definir que a sidebar inicia recolhida por padrão apenas na primeira utilização, sem sobrescrever preferência salva depois. **[CRÍTICO — risco de sobrescrever preferência salva de usuário existente]** Critério: numa instalação nova a sidebar abre recolhida; numa sessão com preferência já salva, a preferência salva prevalece.
3. **Verificar** — rodar `pytest` no venv `flownc/.venv`. **[CRÍTICO — gate de regressão]** Critério: suíte passa sem falhas novas.

**Resiliência:** se o passo 2 sobrescrever a preferência salva de uma sessão existente (regressão detectável testando com uma sidebar já expandida e preferência salva antes da mudança), reverter e corrigir a condição para checar `preferência já existe?` antes de aplicar o padrão de "recolhida". Se pytest (passo 3) falhar, não avançar para a tarefa 14. Sucesso antes de avançar: os dois cenários do critério do passo 2 testados manualmente E pytest verde.

### 12. Guia automático após a tela de boas-vindas — Modelo intermediário — 🗄️ ARQUIVADA (14/07), fora do plano atual
**Não faz parte do plano ativo.** O Mestre decidiu em 14/07 que o guia de primeiros passos não será adicionado agora. Conteúdo abaixo preservado só como referência, caso seja retomado no futuro — não executar.

**Achado da checagem de 14/07:** o modal de boas-vindas existe (`#modal-firstrun`, linha 1910, fechado por `closeFirstRun()` linha 2564), mas **não há nenhum "guia de primeiros passos" / tutorial / tour no contrato atual** — grep por `tutorial`, `guia`, `onboarding`, `walkthrough`, `coach`, `spotlight`, `data-step`, `tourStep` não retornou nada em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` nem em `flownc/`. O botão "Ajuda" da topbar (linha 1334) existe visualmente mas **não tem `onclick`** — é um botão morto hoje. Não presumir que o guia existia antes (regra "Anti-histórico" do `CLAUDE.md`); a próxima ação obrigatória é perguntar ao Mestre.
1. **Perguntar** — levar ao Mestre a pergunta: (a) existe uma implementação do guia em outro lugar (mockup, versão anterior) que deve ser trazida de volta para o contrato `01`? ou (b) esta tarefa vira "construir o guia do zero", com proposta própria em `docs/operacional/PROTOCOLO-DE-MELHORIAS.md` em vez de item deste backlog? Critério: resposta do Mestre registrada (opção a ou b).
2. **[se resposta = a] Restaurar** — trazer a implementação indicada pelo Mestre para o contrato `01`. Critério: o guia (tour/tutorial) renderiza no app ao ser acionado manualmente.
2. **[se resposta = b] Registrar** — criar a proposta em `docs/operacional/PROTOCOLO-DE-MELHORIAS.md` e sair deste backlog; os passos 3–4 abaixo ficam suspensos até essa proposta ser concluída em outro fluxo. Critério: proposta criada, e as tarefas 12/13 marcadas como "movidas para proposta separada" neste arquivo.
3. **Editar** — conectar `closeFirstRun()` (contrato `01`, linha 2564) para chamar o início automático do guia, com a mensagem de introdução ("primeira utilização guiada"). Critério: ao clicar "Começar" no modal de boas-vindas, o guia inicia sozinho, sem precisar clicar em Ajuda.
4. **Verificar** — clicar no botão Ajuda depois do primeiro uso. Critério: o guia reabre do início pelo botão Ajuda.

### 13. Revisão e correção das etapas do guia — Modelo intermediário — 🗄️ ARQUIVADA (14/07), fora do plano atual
**Não faz parte do plano ativo** (depende da 12, que também foi arquivada). Conteúdo abaixo preservado só como referência — não executar.
1. **Aguardar** — confirmar que a tarefa 12 está concluída antes de iniciar. Critério: tarefa 12 marcada concluída neste arquivo.
2. **Revisar** — percorrer cada etapa do guia no app real, anotando destaques, botão esperado, sequência e coerência instrução↔interface. Critério: lista de inconsistências encontradas registrada (pode ser vazia).
3. **Corrigir** — corrigir a etapa final do guia (comportamento incorreto/confuso relatado pelo Mestre). Critério: a etapa final funciona sem o comportamento incorreto relatado.
4. **Verificar** — rodar o fluxo completo do guia início→fim no app real. Critério: nenhuma inconsistência da lista do passo 2 permanece.

### 14. Atualizar DS e plano-base (Acesso rápido + exceção de testes) — Modelo pequeno — depende das 1 e 2
1. **Editar** — remover a referência ao Acesso rápido do card da barra de ações no DS (`03`/`04`). Critério: DS não menciona mais Acesso rápido.
2. **Editar** — adicionar em `PLANO-UNIFICADO-UX-EXPLORER.md` uma nota de revisão datada: "C3 sem quick access". Critério: nota presente no arquivo, com data.
3. **Editar** — registrar no plano-base a exceção aceita de cobertura de testes embutida em `flownc/tests/test_web_bridge.py`. Critério: exceção documentada no plano-base, com o motivo (cobertura aceita como está).

**Resiliência:** tarefa só de documentação, sem risco de regressão de código — se algum dos arquivos-alvo (DS, `PLANO-UNIFICADO-UX-EXPLORER.md`, plano-base) tiver sido movido/arquivado desde 06/07, localizar o novo caminho antes de editar (não recriar do zero). Sucesso antes de marcar concluída: os 3 arquivos mostram as notas descritas nos passos 1–3.

### 15. Restaurar e arquivar a pasta ANALISE-MELHORIAS-UX — Modelo pequeno
`git restore` dos 26 arquivos apagados sem commit + `git mv` para `docs/_arquivo/2026-07-06/` + `MANIFESTO.md`. Nada apagado.

### 16. Cabeçalhos SUPERADO nos planos de origem — Modelo pequeno
Topo de `PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` e `RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md`: `SUPERADO — ver PLANO-UNIFICADO-UX-EXPLORER.md`.

### 17. Arquivar planos concluídos e backup solto — Modelo pequeno
Propor lista final (PEND-07.3/.4: planos concluídos + `03-DESIGN-SYSTEM.html.bak.ciclo-1-tentativa-1`), aprovar com o Mestre, `git mv` para `docs/_arquivo/2026-07-06/` + manifesto. Planos UX Explorer só após as tarefas 1-14.

### 18. Sincronizar PLAN.md e HANDOFF.md — Modelo pequeno
Estado real + frente ativa = este backlog (`02-BACKLOG-REFINADO.md`). HANDOFF ≤20 linhas.
