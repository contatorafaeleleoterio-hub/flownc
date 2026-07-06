> **REVISADO (2026-07-06)** — execução dada como 28/28 foi auditada: divergências e novas decisões do Mestre estão em `AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md` (fonte única vigente das correções; inclui remoção do Acesso rápido do Bloco C3 e exceção aceita dos testes embutidos). Este plano é referência histórica do escopo original.

# PLANO UNIFICADO - UX / DESIGN SYSTEM + EDITOR EM LOTE PADRAO EXPLORER

**Status:** Aguardando aprovacao do Mestre ("pode seguir")
**Data:** 05/07/2026
**Origem:** consolidacao de `RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md` (05/07 - base principal) + `PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` (04/07 - 6 modulos incorporados). Apos aprovacao, os dois documentos de origem recebem cabecalho `SUPERADO` apontando para este plano.
**Execucao em sessoes curtas:** usar `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md` como roteiro operacional para agente com janela de contexto baixa.
**Verificado no codigo em 05/07:** o filtro destrutivo de busca ainda existe em `01-PAINEL-CONTRATO-VISUAL.html:2672`; ainda nao existem monitor de pasta, coluna Tipo, barra de acoes nem marquee. Em maquinas, ha estado misto: o `machine_store` ja trabalha com `maq-01..05`, mas o `index.json` vivo ainda esta legado (`torno-nardini` + `centro-romi`, com `command: fanuc`).

---

## 1. Decisoes fechadas (nao rediscutir)

### Decisoes do Mestre (05/07/2026)
- **Maquinas (Fase 11):** migrar para **MAQ-01..05**. Mapear `torno-nardini` -> MAQ-01 e `centro-romi` -> MAQ-02 **preservando os dados por maquina** (incl. `command: fanuc`); nomes continuam editaveis pelo usuario.
- **Modo guiado (Fase 8):** reiniciavel a qualquer momento (menu Ajuda) + **bloqueio suave** - acoes fora da etapa ficam esmaecidas e explicadas, nao travadas de verdade.
- **Report de bugs (Fase 13):** padrao **offline-first store-and-forward** - modal salva o reporte em fila local (JSON na pasta de dados); ao detectar internet, envia ao backend do site (mesmo pipeline Cloudflare Worker/D1 dos leads) para o Mestre acessar no painel admin. Retry silencioso; nunca trava o app offline.
- **Fase 9 (favicon/icone a remover):** **DESCARTADA** - a auditoria nao encontrou o alvo no contrato. Se o elemento aparecer, o Mestre aponta o arquivo e vira item novo.

### Decisoes tecnicas (fechadas nesta consolidacao)
- **Viewport de referencia:** 1366x768. A meta "10 programas visiveis sem scroll" vale para a lista de programas, nao para a tela inteira.
- **Edicao de chip (Fase 3):** novo estado com nome proprio **`chip-editing`** - proibido reusar `.editing` (que pertence ao editor 2D/layout compacto). A chip original permanece na tela ate **Salvar**; **Cancelar** restaura exatamente o estado e a ordem originais; **Salvar** altera a chip existente (nao cria outra).
- **Fallback Qt:** fora de escopo (remocao ja prevista no Gate 7). Fonte unica de UI = contrato `01` + DS `03/04`.
- **Biblioteca (Fase 12):** referencia tecnica (manual Fanuc) **separada** da biblioteca operacional de snippets; entrada no menu lateral abrindo superficie **read-only**; fonte = `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md`. Esta e uma excecao ja aprovada ao estado "em breve" das funcoes futuras e deve ser consolidada no contexto antes da execucao do bloco H.

---

## 2. Principios inegociaveis (herdados dos dois planos)

1. **MOCKUP PRIMEIRO:** toda alteracao visual nasce no contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e no DS `03/04-DESIGN-SYSTEM`; so depois vai ao app.
2. **Fluxo por bloco:** DS -> Contrato -> Bridge -> Core, fechando com pytest/ruff/mypy verdes (venv `flownc/.venv`).
3. **Zero regressao:** selecao nunca cria/apaga/reordena alteracao (Principio 6 do PRD); o motor de gravacao atomica SHA-256 permanece intocado.
4. **Atualizacao automatica nao destrutiva:** merge inteligente nunca desmarca a selecao do operador nem descarta edicoes sem conflito.
5. Blocos com componente visual terminam sugerindo o **protocolo de revisao visual**.

---

## 3. Blocos de execucao (ordem obrigatoria A -> K)

### Bloco A - Fundacao (Design System + dimensoes)
- **A1 (Fase 1 - DS):** consolidar o DS como fonte unica. Catalogar em `03/04-DESIGN-SYSTEM` os componentes novos que os blocos abaixo criam: coluna Tipo, coluna de avisos, barra de acoes do explorer, badge de sincronizacao, marquee box, estado `chip-editing`, modal de bug report. Cada peca nova deve sair deste bloco com nome, estados, anatomia, comportamento, exemplos e mapeamento claro para o contrato `01`. Reusar o que ja existe: `cta`, `ghost`, `iconly`, `warn-badge`, `chip-more`, `machine-select`, `sbnav-toggle`, toast/snackbar, `stale-banner`, `save-fb`.
- **A2 (Fase 2 - dimensoes):** regras de densidade contra viewport 1366x768 - largura do explorer, altura de linha, topo/rodape, estado da sidebar. Criterio: 10 programas visiveis na lista sem scroll da pagina.

### Bloco B - Grade do explorer (mesma grid; ordem evita retrabalho)
- **B1 (Modulo 6 - coluna Tipo):** backend: adicionar ao `flownc/ui/web_bridge.py` (`_program_from_path`) um campo `"type"` derivado da extensao do arquivo, com rotulos industriais por extensao (.cnc/.prg/.nc/.iso/.gcode/.txt etc.). Nao assumir helper existente. UI: celula `.col-tp` entre Nome e Modificado, largura fixa definida no DS.
- **B2 (Fase 5 - coluna de avisos):** antes de alterar o contrato, fechar no Bloco A a nova anatomia da linha do explorer no `03/04`: posicao da coluna de avisos, relacao com nome, indicadores, chips e acoes. So depois mover `warn-badge` para celula exclusiva antes do nome; mostrar contagem e tooltip para detalhe longo.
- **B3 (Fase 6 - reposicionar acoes):** seguir a anatomia aprovada no Bloco A. Criterio deste item: Editar e Excluir ficam em posicoes estaveis, sem colidir com nome, indicadores nem chips, e o contrato `01` permanece alinhado ao DS.
- **B4 (Fase 4 - indicadores):** indicadores nunca somem quando ha espaco; `+N` so para overflow real de largura; revisar a compactacao do novo estado `chip-editing` a luz da regra "clareza acima de economia de espaco".

### Bloco C - Interacao padrao Windows Explorer
- **C1 (Modulo 1 - selecao/navegacao):** refazer `rowEdit(fi, event)`: clique simples = selecao unica; Ctrl+clique = toggle; Shift+clique = intervalo desde `lastSelectedFi`; duplo-clique = abrir no editor 2D. Setas cima/baixo (+Shift para expandir) com `scrollIntoView({block:'nearest'})`, ignoradas com input/modal ativo. Marquee selection (`.marquee-box`) em `#file-rows` com `user-select:none` e auto-scroll nas bordas.
- **C2 (Modulo 2 - busca jump-to-match):** remover o filtro destrutivo em `renderFiles()` (linha ~2672) e `renderImporter()`; criar `jumpToFileMatch(query, listType)` - lista sempre completa, seleciona e rola ate o primeiro match; Enter/F3 = proxima ocorrencia; setas continuam a navegacao. **Preservar o debounce do ITEM-06.**
- **C3 (Modulo 3 - barra de acoes de arquivo):** barra `.explorer-actions-bar` acima do explorer com **Acesso rapido**, **Copiar**, **Renomear** (abre a aba Renomear do compositor), **Duplicar** (sufixo `_copia`, importa ao lote) e **Apagar** (modal de confirmacao DS; remove do disco e da lista). Dependencia: o escopo definitivo de **Acesso rapido por maquina** so fecha depois do Bloco G; se C3 vier antes, implementar primeiro em escopo global de UI e promover para escopo por maquina ao concluir G. Bridge: slots `duplicatePrograms(ids_json)`, `deleteProgramsFromDisk(ids_json)` (bloqueia se houver edicao pendente conflitante), `getQuickAccessFolders()`.

### Bloco D - Sincronizacao de pasta ao vivo
- **D1 (Modulo 4 - monitor):** criar `flownc/core/folder_monitor.py` (`FolderMonitor(QObject)`): `QFileSystemWatcher` + polling de 3 s (snapshot nome/tamanho/`st_mtime` - redes SMB nao emitem eventos confiaveis). Sinal `folderContentChanged` -> `_on_folder_changed` na bridge com **merge nao destrutivo** (mantem selecao e edicoes; apagados externamente ganham alerta).
- **D2 (Modulo 5 - indicadores live):** badge `#folder-sync-status` no topo da tabela: bolinha de status, rotulo e "Ultima verificacao: HH:MM:SS". Mudanca externa -> pulso suave + "Lista atualizada externamente" por 4 s. Animacoes obedecem a curadoria do Bloco K e a `prefers-reduced-motion`.

### Bloco E - Menu lateral
- **E1 (Fase 7 - recolhimento automatico):** recolher a sidebar ao abrir o importador/"Adicionar Pasta"; estado persistido fora do DOM (fonte unica a definir no inicio do bloco: `state`, `localStorage` ou bridge) com semantica "fechado ate o usuario pedir de volta".
- **E2 (Fase 10 - sem scroll):** remover `overflow-y:auto` da sidebar; compactar/agrupar itens "em breve" (subgrupos recolhiveis se necessario) ate caber sem barra de rolagem. Criterio mensuravel: em 1366x768 a sidebar inteira cabe sem scroll com o rail, a marca e o toggle visiveis.

### Bloco F - Fluxo de edicao de chip (Fase 3)
- Estado `chip-editing` com botoes **Salvar alteracoes** / **Cancelar edicao**; hoje o lapis (`editChip`) remove a chip imediatamente - passar a manter a original (ou copia-draft) ate confirmar. `createEdit`/`removeEdit`/`removeProgramEdit` viram backend de confirmacao, nao sinal de "em edicao". Criterio: **Cancelar** restaura exatamente o estado e a ordem originais.

### Bloco G - Maquinas (Fase 11)
- Fechar a camada de compatibilidade de maquinas: o `machine_store` ja usa `maq-01..05`, mas o `flownc/data/maquinas/index.json` vivo ainda esta legado. Este bloco converte o indice legado para MAQ-01..05 preservando dados por maquina (mapa da Secao 1), nomes editaveis e `command: fanuc`; adiciona rotina de migracao com teste dedicado; e faz o seletor do cabecalho ler **somente** `state.machines` (eliminar stub inicial do HTML).

### Bloco H - Biblioteca de referencia (Fase 12)
- Nova entrada no menu lateral abrindo superficie read-only com o manual Fanuc; navegacao por secoes + busca simples; sem misturar com os snippets operacionais (`library_store`). Pre-condicao de execucao: registrar no `02-CONTEXTO-FLOWNC.md` a excecao aprovada de que esta superficie sai do estado "em breve" e entra no v4 como referencia tecnica.

### Bloco I - Report de bugs (Fase 13)
- Modal DS (reaproveitar moldura de modal existente): descricao + contexto automatico (versao, maquina ativa, tela). Definir neste bloco, antes de codar, o contrato minimo do store-and-forward: caminho exato da fila JSON na pasta de dados, gatilho de retry (boot, retorno de conectividade e tentativa periodica) e payload enviado ao Worker/D1. Criterio: nunca trava offline, nunca perde o reporte aceito pelo modal.

### Bloco J - Modo guiado (Fase 8)
- Maquina de estados de tutorial com etapas persistentes (Adicionar pasta -> montar edicao -> Conferir -> Publicar); reiniciavel pela Ajuda; bloqueio suave com dim conforme DS. Reaproveita modal de primeira execucao e guidebar so como superficie visual. Definir neste bloco a persistencia do progresso e o criterio de aceite por etapa. **Por ultimo entre as features** - precisa da UI estabilizada para ancorar as etapas.

### Bloco K - Microinteracoes (Fase 14 - transversal final)
- Curadoria por contexto: confirmacao, salvamento, stale/sincronizacao, status aplicado, onboarding. Motion curto e funcional; nada decorativo; `prefers-reduced-motion` respeitado em 100% dos casos. Criterio: cada superficie animada deste bloco fica listada nominalmente no DS/contrato e tem comportamento verificavel ligado a um evento real.

---

## 4. Matriz de risco (herdada e ampliada)

| Risco | Prob. | Impacto | Mitigacao |
|---|---|---|---|
| Colisao de atalhos de teclado (setas) | Media | Medio | Listeners checam `event.target` (input/textarea/modal ativo -> ignora) |
| Rede SMB sem eventos de arquivo | Alta | Alto | Polling de 3 s como garantia alem do watcher |
| Perda de selecao/edicoes na sincronizacao | Media | Alto | Merge inteligente preservando `selectedProgramIds` e edicoes |
| Marquee x scroll/selecao de texto | Baixa | Medio | `user-select:none`, `preventDefault()`, auto-scroll nas bordas |
| Colisao semantica `.editing` x edicao de chip | Alta | Alto | Nome novo `chip-editing`; semanticas separadas (decisao fechada) |
| Migracao de maquinas perder dados | Media | Alto | Rotina de migracao com teste dedicado; dados por maquina preservados |

---

## 5. Verificacao (por bloco e final)

1. **Automatizada:** `pytest flownc/tests/ -v` 100% verde a cada bloco (+ novos testes: `test_folder_monitor.py`, `test_web_bridge_explorer_actions.py`, `test_file_type_formatting.py`, teste de migracao de maquinas); ruff + mypy limpos.
2. **QA de interface:** `flownc\\.venv\\Scripts\\python.exe flownc/tests/qa_agent_test.py` sem regressao.
3. **Manual (roteiro do plano Explorer, Secao 4.C original):** selecao/teclado/marquee com 15 programas; busca "258" sem ocultar nada; duplicar/apagar refletindo no disco; criar `O9999.cnc` fora do app -> tabela atualiza em <=3 s com pulso e horario.
4. **Revisao visual:** protocolo `PROTOCOLO-DE-REVISAO-VISUAL.md` ao fim de cada bloco visual (B, C, D, E, F, H, I, J, K).

---

## 6. Governanca

- Um bloco por vez, com gate **"pode seguir"** do Mestre entre blocos.
- Este documento e a referencia principal de implementacao; divergencia descoberta durante a execucao volta aqui antes de codar.
- Ao concluir cada bloco: atualizar `HANDOFF.md`; ao concluir o plano: consolidar aprendizados em `02-CONTEXTO-FLOWNC.md` e arquivar este doc conforme protocolo de limpeza.
