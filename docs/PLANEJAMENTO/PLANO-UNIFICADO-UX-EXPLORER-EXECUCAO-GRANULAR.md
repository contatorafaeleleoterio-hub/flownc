> **REVISADO (2026-07-06)** — execução dada como 28/28 foi auditada: divergências e novas decisões do Mestre estão em `AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md` (fonte única vigente das correções; inclui remoção do Acesso rápido do Bloco C3 e exceção aceita dos testes embutidos). Este plano é referência histórica do escopo original.

# PLANO UNIFICADO - UX EXPLORER - EXECUCAO GRANULAR

**Status:** pronto para uso como roteiro de execucao em sessoes curtas
**Base:** `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`
**Objetivo:** permitir execucao por agente com janela de contexto baixa, sem perder a ordem, a qualidade nem as decisoes fechadas.

---

## 1. Regras para o agente executor

1. Leia primeiro e sempre:
   - `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`
   - esta versao granular
2. Nao rediscuta as decisoes fechadas da Secao 1 do plano-base.
3. Em cada sessao, abra **somente** os arquivos listados na etapa atual.
4. Siga a ordem abaixo sem pular dependencias.
5. Pare ao fim da etapa atual, mesmo que pareca "rapido continuar".
6. Ao fim de cada etapa:
   - rode apenas as verificacoes exigidas nela
   - atualize `HANDOFF.md`
   - informe claramente o que ficou pronto e qual e a proxima etapa
7. Qualquer divergencia nova encontrada durante a execucao volta primeiro ao plano-base antes de codar.

---

## 2. Ordem obrigatoria

Use esta ordem fixa:

1. G0 - Preparacao
2. A1a
3. A1b
4. A2
5. B1
6. B2
7. B3
8. B4
9. C1
10. C2
11. C3a
12. C3b
13. D1
14. D2
15. E1
16. E2
17. F1
18. F2
19. G1
20. G2
21. H1
22. H2
23. I1
24. I2
25. J1
26. J2
27. K1
28. Z1

---

## 3. Etapas granulares

### G0 - Preparacao do ciclo
- **Objetivo:** confirmar a ordem, os limites e os arquivos de trabalho.
- **Ler:**
  - `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`
  - `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md`
- **Fazer:**
  - registrar no `HANDOFF.md` que a execucao vai seguir este roteiro granular
  - listar a proxima etapa real a executar
- **Concluido quando:** `HANDOFF.md` aponta explicitamente a etapa seguinte.
- **Parar se:** houver conflito com decisao fechada do plano-base.

### A1a - Fechar anatomia da linha do explorer no DS
- **Objetivo:** definir a anatomia oficial da linha antes de mover colunas e acoes.
- **Ler:**
  - `docs/_canonico/03-DESIGN-SYSTEM.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - documentar no DS a ordem oficial da linha do explorer
  - fixar posicao de: checkbox, nome, tipo, avisos, indicadores, chips, editar, excluir, modificado, tamanho
  - definir o papel do estado `chip-editing`
- **Concluido quando:** o DS descreve a linha completa sem ambiguidade.
- **Parar se:** a linha ainda depender de decisao visual nao tomada.

### A1b - Catalogar os novos componentes do plano
- **Objetivo:** deixar o DS pronto para os blocos seguintes.
- **Ler:**
  - `docs/_canonico/03-DESIGN-SYSTEM.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - catalogar coluna Tipo
  - catalogar barra de acoes do explorer
  - catalogar badge de sincronizacao
  - catalogar marquee box
  - catalogar modal de bug report
- **Concluido quando:** cada componente tem nome, estados e uso descritos no DS.
- **Parar se:** algum componente exigir comportamento que ainda nao foi definido no plano-base.

### A2 - Fechar densidade e viewport
- **Objetivo:** travar as medidas para 1366x768 antes dos blocos visuais.
- **Ler:**
  - `docs/_canonico/03-DESIGN-SYSTEM.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - definir altura de linha, largura do explorer e comportamento da sidebar
  - ajustar o contrato `01` para a meta de 10 programas visiveis na lista
- **Concluido quando:** a meta de 10 programas cabe no contrato sem scroll da pagina.
- **Parar se:** a meta exigir sacrificar legibilidade.

### B1 - Adicionar metadado de Tipo no backend e renderizar a coluna
- **Objetivo:** expor `type` no estado e mostrar a nova coluna.
- **Ler:**
  - `flownc/ui/web_bridge.py`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - adicionar o campo `"type"` em `_program_from_path`
  - renderizar a coluna `.col-tp` no contrato
- **Concluido quando:** cada programa mostra um tipo coerente com sua extensao.
- **Verificar:** teste novo para formatacao de tipo.

### B2 - Mover avisos para coluna propria
- **Objetivo:** separar avisos da regiao do nome.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - mover `warn-badge` para a coluna decidida em A1a
  - manter tooltip e contagem
- **Concluido quando:** o nome nao depende mais do badge de aviso para layout.
- **Parar se:** a mudanca quebrar a anatomia definida em A1a.

### B3 - Reposicionar Editar e Excluir na linha
- **Objetivo:** estabilizar as acoes de linha sem colisoes.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - mover Editar e Excluir para as posicoes aprovadas
  - garantir alinhamento consistente em linhas curtas e longas
- **Concluido quando:** as acoes nao pulam de lugar e nao esmagam chips nem indicadores.

### B4 - Ajustar overflow dos indicadores e o estado chip-editing
- **Objetivo:** controlar compactacao com clareza.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - garantir que `+N` so apareca em overflow real
  - ajustar a compactacao do estado `chip-editing`
- **Concluido quando:** indicadores visiveis nao somem sem necessidade.

### C1 - Reescrever selecao e navegacao do explorer
- **Objetivo:** alinhar o explorer ao padrao Windows Explorer.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `flownc/ui/web_bridge.py`
- **Fazer:**
  - refazer clique simples, Ctrl+clique, Shift+clique e duplo-clique
  - adicionar navegacao por teclado
  - adicionar marquee selection
- **Concluido quando:** os quatro comportamentos funcionam sem mexer nas alteracoes planejadas.
- **Verificar:** selecao continua separada de edits.

### C2 - Trocar a busca destrutiva por jump-to-match
- **Objetivo:** manter a lista inteira visivel durante a busca.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - remover o filtro destrutivo em `renderFiles()`
  - remover o filtro destrutivo em `renderImporter()`
  - criar `jumpToFileMatch(query, listType)`
  - manter o debounce ja existente
- **Concluido quando:** buscar nao oculta itens e Enter/F3 percorre ocorrencias.

### C3a - Desenhar a barra de acoes do explorer
- **Objetivo:** criar a superficie visual antes da bridge.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - adicionar `.explorer-actions-bar`
  - adicionar acoes visuais: Acesso rapido, Copiar, Renomear, Duplicar, Apagar
- **Concluido quando:** a barra existe no contrato com estados visuais completos.

### C3b - Ligar a barra de acoes ao backend
- **Objetivo:** fazer as novas acoes funcionarem de verdade.
- **Ler:**
  - `flownc/ui/web_bridge.py`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - implementar `duplicatePrograms(ids_json)`
  - implementar `deleteProgramsFromDisk(ids_json)`
  - implementar `getQuickAccessFolders()`
  - usar escopo global temporario para Acesso rapido se G ainda nao estiver concluido
- **Concluido quando:** duplicar e apagar refletem no disco e na lista.
- **Verificar:** novo teste de bridge para as acoes do explorer.

### D1 - Criar o monitor de pasta
- **Objetivo:** detectar mudancas externas com seguranca.
- **Ler:**
  - `flownc/ui/web_bridge.py`
  - `flownc/ui/screens/editor_screen.py`
- **Fazer:**
  - criar `flownc/core/folder_monitor.py`
  - combinar watcher e polling
- **Concluido quando:** o monitor emite sinal para mudanca de conteudo da pasta.

### D2 - Aplicar merge nao destrutivo e mostrar status live
- **Objetivo:** atualizar a lista sem perder contexto do operador.
- **Ler:**
  - `flownc/ui/web_bridge.py`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - implementar `_on_folder_changed`
  - preservar selecao e edits
  - adicionar `#folder-sync-status`
- **Concluido quando:** a lista atualiza sozinha e exibe horario da ultima verificacao.

### E1 - Persistir recolhimento automatico da sidebar
- **Objetivo:** recolher o menu ao abrir o importador e lembrar a intencao do usuario.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `flownc/ui/web_bridge.py` se a fonte escolhida for bridge
- **Fazer:**
  - escolher a fonte unica de persistencia
  - aplicar o recolhimento automatico ao abrir o importador
- **Concluido quando:** o menu permanece fechado ate o usuario reabrir.

### E2 - Remover scroll da sidebar sem perder legibilidade
- **Objetivo:** fazer a sidebar caber inteira em 1366x768.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - remover `overflow-y:auto`
  - agrupar itens "em breve"
  - usar subgrupos recolhiveis se necessario
- **Concluido quando:** a sidebar cabe inteira, com rail, marca e toggle visiveis.

### F1 - Implementar o estado visual chip-editing
- **Objetivo:** impedir que o lapis destrua a chip antes de confirmar.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - criar o estado `chip-editing`
  - adicionar botoes Salvar alteracoes e Cancelar edicao
  - manter a chip original visivel ate confirmacao
- **Concluido quando:** editar chip nao remove mais a chip de imediato.

### F2 - Ajustar bridge/core para confirmar ou cancelar a edicao da chip
- **Objetivo:** fechar a semantica de confirmacao no backend.
- **Ler:**
  - `flownc/ui/web_bridge.py`
  - testes da bridge de edits
- **Fazer:**
  - adaptar `createEdit`, `removeEdit` e `removeProgramEdit` ao fluxo de confirmacao
  - preservar a ordem original no Cancelar
- **Concluido quando:** Cancelar restaura exatamente o estado anterior.

### G1 - Migrar o indice legado de maquinas
- **Objetivo:** alinhar o estado vivo ao padrao MAQ-01..05.
- **Ler:**
  - `flownc/core/machine_store.py`
  - `flownc/data/maquinas/index.json`
- **Fazer:**
  - criar rotina de migracao do indice legado
  - preservar nomes editaveis e `command: fanuc`
- **Concluido quando:** o indice vivo fica coerente com `maq-01..05`.
- **Verificar:** teste dedicado de migracao.

### G2 - Remover o stub inicial do seletor de maquinas
- **Objetivo:** fazer o cabecalho confiar apenas no estado real.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `flownc/ui/web_bridge.py`
- **Fazer:**
  - remover o stub inicial do HTML
  - renderizar o seletor a partir de `state.machines`
- **Concluido quando:** o cabecalho nao depende mais de valores hardcoded.

### H1 - Registrar a excecao da biblioteca de referencia no contexto
- **Objetivo:** destravar o bloco H sem conflito documental.
- **Ler:**
  - `docs/_canonico/02-CONTEXTO-FLOWNC.md`
  - `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`
- **Fazer:**
  - registrar que a biblioteca de referencia entra no v4 como excecao aprovada
- **Concluido quando:** o contexto deixa isso explicito.

### H2 - Implementar a superficie read-only do manual Fanuc
- **Objetivo:** entregar a referencia tecnica sem misturar com snippets operacionais.
- **Ler:**
  - `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `flownc/ui/web_bridge.py` se houver integracao
- **Fazer:**
  - criar a entrada lateral
  - criar navegacao por secoes
  - criar busca simples
- **Concluido quando:** o manual abre em superficie read-only separada da biblioteca operacional.

### I1 - Fechar o contrato do report de bugs
- **Objetivo:** evitar implementacao por inferencia no bloco de bug report.
- **Ler:**
  - `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - definir o caminho da fila JSON
  - definir os gatilhos de retry
  - definir o payload do envio
- **Concluido quando:** um agente externo consegue implementar sem escolher nada por conta propria.

### I2 - Implementar modal, fila local e envio em background
- **Objetivo:** colocar o fluxo offline-first em funcionamento.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `flownc/ui/web_bridge.py`
  - arquivos criados para a fila local
- **Fazer:**
  - criar o modal
  - gravar a fila JSON
  - criar o envio em background
- **Concluido quando:** o reporte e aceito offline e fica elegivel para envio posterior.

### J1 - Desenhar o modo guiado
- **Objetivo:** estabilizar as ancoras visuais do tutorial.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - mapear as 4 etapas
  - definir o dim de bloqueio suave
  - ligar a reinicializacao ao menu Ajuda
- **Concluido quando:** o contrato mostra claramente como cada etapa aparece e como reinicia.

### J2 - Implementar a maquina de estados do tutorial
- **Objetivo:** persistir o progresso e fechar o comportamento real.
- **Ler:**
  - `flownc/ui/web_bridge.py`
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **Fazer:**
  - implementar a persistencia do progresso
  - implementar a maquina de estados
  - aplicar o bloqueio suave nas acoes fora da etapa
- **Concluido quando:** o tutorial pode ser iniciado, concluido, interrompido e reiniciado.

### K1 - Fazer a passada final de microinteracoes
- **Objetivo:** ajustar animacoes so no fim, sobre interfaces ja estaveis.
- **Ler:**
  - `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
  - `docs/_canonico/03-DESIGN-SYSTEM.html`
  - `docs/_canonico/04-DESIGN-SYSTEM.md`
- **Fazer:**
  - listar todas as superficies animadas finais
  - ajustar motion curto e funcional
  - validar `prefers-reduced-motion`
- **Concluido quando:** cada animacao esta ligada a um evento real e catalogada no DS/contrato.

### Z1 - Fechamento e verificacao final do plano inteiro
- **Objetivo:** validar a entrega completa depois de todos os blocos.
- **Ler:**
  - `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`
  - `HANDOFF.md`
- **Fazer:**
  - rodar pytest completo do escopo
  - rodar ruff e mypy
  - rodar `qa_agent_test.py`
  - executar o roteiro manual do explorer
  - atualizar `HANDOFF.md`
- **Concluido quando:** todas as verificacoes da Secao 5 do plano-base estiverem verdes.

---

## 4. Como repartir em sessoes pequenas

Se o agente tiver contexto muito baixo, use no maximo:

- **1 etapa por sessao** para C1, C3b, D2, F2, G1, I2, J2 e Z1
- **2 etapas por sessao** para A1a+A1b, B2+B3, E1+E2 e H1+H2
- **3 etapas por sessao** apenas quando forem leves e do mesmo arquivo, por exemplo B1+B4 ou D1+D2+E1 se a etapa anterior terminou sem impasse

Nunca juntar na mesma sessao:

- C1 com C2
- C3b com G1
- F1 com F2 e qualquer outra etapa
- I2 com J1 ou J2
- K1 com qualquer etapa de implementacao estrutural

---

## 5. Resultado esperado

Ao final, o agente mais fraco consegue executar o plano:

- sem reler o projeto inteiro
- sem decidir ordem por conta propria
- sem misturar DS, contrato, bridge e core na mesma sessao quando nao for necessario
- sem perder as decisoes fechadas do Mestre
