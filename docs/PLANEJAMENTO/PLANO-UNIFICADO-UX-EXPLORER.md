# PLANO UNIFICADO — UX / DESIGN SYSTEM + EDITOR EM LOTE PADRÃO EXPLORER

**Status:** Aguardando aprovação do Mestre ("pode seguir")
**Data:** 05/07/2026
**Origem:** consolidação de `RELATORIO-AUDITORIA-PLANO-REFATORACAO-UX-DESIGN-SYSTEM.md` (05/07 — base principal) + `PLANO-REFATORACAO-EDITOR-EM-LOTE-EXPLORER.md` (04/07 — 6 módulos incorporados). Após aprovação, os dois documentos de origem recebem cabeçalho `SUPERADO` apontando para este plano.
**Verificado no código em 05/07:** nada dos dois planos foi implementado (filtro destrutivo de busca ainda em `01-PAINEL-CONTRATO-VISUAL.html:2672`; sem monitor de pasta, coluna Tipo, barra de ações ou marquee). O `index.json` de máquinas hoje tem `torno-nardini` + `centro-romi` (`command: fanuc`).

---

## 1. Decisões fechadas (não rediscutir)

### Decisões do Mestre (05/07/2026)
- **Máquinas (Fase 11):** migrar para **MAQ-01..05**. Mapear `torno-nardini`→MAQ-01 e `centro-romi`→MAQ-02 **preservando os dados por máquina** (incl. `command: fanuc`); nomes continuam editáveis pelo usuário.
- **Modo guiado (Fase 8):** reiniciável a qualquer momento (menu Ajuda) + **bloqueio suave** — ações fora da etapa ficam esmaecidas e explicadas, não travadas de verdade.
- **Report de bugs (Fase 13):** padrão **offline-first store-and-forward** — modal salva o reporte em fila local (JSON na pasta de dados); ao detectar internet, envia ao backend do site (mesmo pipeline Cloudflare Worker/D1 dos leads) para o Mestre acessar no painel admin. Retry silencioso; nunca trava o app offline.
- **Fase 9 (favicon/ícone a remover):** **DESCARTADA** — a auditoria não encontrou o alvo no contrato. Se o elemento aparecer, o Mestre aponta o arquivo e vira item novo.

### Decisões técnicas (fechadas nesta consolidação)
- **Viewport de referência:** 1366×768. A meta "10 programas visíveis sem scroll" vale para a lista de programas, não para a tela inteira.
- **Edição de chip (Fase 3):** novo estado com nome próprio **`chip-editing`** — proibido reusar `.editing` (que pertence ao editor 2D/layout compacto). A chip original permanece na tela até **Salvar**; **Cancelar** restaura exatamente o estado e a ordem originais; **Salvar** altera a chip existente (não cria outra).
- **Fallback Qt:** fora de escopo (remoção já prevista no Gate 7). Fonte única de UI = contrato `01` + DS `03/04`.
- **Biblioteca (Fase 12):** referência técnica (manual Fanuc) **separada** da biblioteca operacional de snippets; entrada no menu lateral abrindo superfície **read-only**; fonte = `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md`.

---

## 2. Princípios inegociáveis (herdados dos dois planos)

1. **MOCKUP PRIMEIRO:** toda alteração visual nasce no contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e no DS `03/04-DESIGN-SYSTEM`; só depois vai ao app.
2. **Fluxo por bloco:** DS ➔ Contrato ➔ Bridge ➔ Core, fechando com pytest/ruff/mypy verdes (venv `flownc/.venv`).
3. **Zero regressão:** seleção nunca cria/apaga/reordena alteração (Princípio 6 do PRD); o motor de gravação atômica SHA-256 permanece intocado.
4. **Atualização automática não destrutiva:** merge inteligente nunca desmarca a seleção do operador nem descarta edições sem conflito.
5. Blocos com componente visual terminam sugerindo o **protocolo de revisão visual**.

---

## 3. Blocos de execução (ordem obrigatória A → K)

### Bloco A — Fundação (Design System + dimensões)
- **A1 (Fase 1 — DS):** consolidar o DS como fonte única. Catalogar em `03/04-DESIGN-SYSTEM` os componentes novos que os blocos abaixo criam: coluna de avisos, barra de ações do explorer, badge de sincronização, marquee box, estado `chip-editing`, modal de bug report. Reusar o que já existe: `cta`, `ghost`, `iconly`, `warn-badge`, `chip-more`, `machine-select`, `sbnav-toggle`, toast/snackbar, `stale-banner`, `save-fb`.
- **A2 (Fase 2 — dimensões):** regras de densidade contra viewport 1366×768 — largura do explorer, altura de linha, topo/rodapé, estado da sidebar. Critério: 10 programas visíveis na lista sem scroll da página.

### Bloco B — Grade do explorer (mesma grid; ordem evita retrabalho)
- **B1 (Módulo 6 — coluna Tipo):** backend: campo `"type"` via `_fmt_file_type(path)` em `flownc/ui/web_bridge.py` (`_program_from_path`), com rótulos industriais por extensão (.cnc/.prg/.nc/.iso/.gcode/.txt etc.). UI: célula `.col-tp` entre Nome e Modificado, largura fixa (colunas `auto` amontoam — aprendizado §17.2).
- **B2 (Fase 5 — coluna de avisos):** mover `warn-badge` para célula exclusiva antes do nome; mostrar contagem, tooltip para detalhe longo.
- **B3 (Fase 6 — reposicionar ações):** Editar junto ao nome/indicadores (variante compacta do DS); Excluir no extremo direito.
- **B4 (Fase 4 — indicadores):** indicadores nunca somem quando há espaço; `+N` só para overflow real de largura; revisar a compressão por letra do modo `.editing` à luz da regra "clareza acima de economia de espaço".

### Bloco C — Interação padrão Windows Explorer
- **C1 (Módulo 1 — seleção/navegação):** refazer `rowEdit(fi, event)`: clique simples = seleção única; Ctrl+clique = toggle; Shift+clique = intervalo desde `lastSelectedFi`; duplo-clique = abrir no editor 2D. Setas ↑↓ (+Shift para expandir) com `scrollIntoView({block:'nearest'})`, ignoradas com input/modal ativo. Marquee selection (`.marquee-box`) em `#file-rows` com `user-select:none` e auto-scroll nas bordas.
- **C2 (Módulo 2 — busca jump-to-match):** remover o filtro destrutivo em `renderFiles()` (linha ~2672) e `renderImporter()`; criar `jumpToFileMatch(query, listType)` — lista sempre completa, seleciona e rola até o primeiro match; Enter/F3 = próxima ocorrência; setas continuam a navegação. **Preservar o debounce do ITEM-06.**
- **C3 (Módulo 3 — barra de ações de arquivo):** barra `.explorer-actions-bar` acima do explorer com **Acesso rápido** (últimas 5 pastas da máquina ativa + "Escolher nova pasta..."), **Copiar**, **Renomear** (abre a aba Renomear do compositor), **Duplicar** (sufixo `_copia`, importa ao lote) e **Apagar** (modal de confirmação DS; remove do disco e da lista). Bridge: slots `duplicatePrograms(ids_json)`, `deleteProgramsFromDisk(ids_json)` (bloqueia se houver edição pendente conflitante), `getQuickAccessFolders()`.

### Bloco D — Sincronização de pasta ao vivo
- **D1 (Módulo 4 — monitor):** criar `flownc/core/folder_monitor.py` (`FolderMonitor(QObject)`): `QFileSystemWatcher` + polling de 3 s (snapshot nome/tamanho/`st_mtime` — redes SMB não emitem eventos confiáveis). Sinal `folderContentChanged` → `_on_folder_changed` na bridge com **merge não destrutivo** (mantém seleção e edições; apagados externamente ganham alerta).
- **D2 (Módulo 5 — indicadores live):** badge `#folder-sync-status` no topo da tabela: bolinha de status, rótulo e "Última verificação: HH:MM:SS". Mudança externa → pulso suave + "Lista atualizada externamente" por 4 s. Animações obedecem à curadoria do Bloco K e a `prefers-reduced-motion`.

### Bloco E — Menu lateral
- **E1 (Fase 7 — recolhimento automático):** recolher a sidebar ao abrir o importador/"Adicionar Pasta"; estado persistido em flag de UI ("fechado até o usuário pedir de volta"), não só no DOM.
- **E2 (Fase 10 — sem scroll):** remover `overflow-y:auto` da sidebar; compactar/agrupar itens "em breve" (subgrupos recolhíveis se necessário) até caber sem barra de rolagem.

### Bloco F — Fluxo de edição de chip (Fase 3)
- Estado `chip-editing` com botões **Salvar alterações** / **Cancelar edição**; hoje o lápis (`editChip`) remove a chip imediatamente — passar a manter a original (ou cópia-draft) até confirmar. `createEdit`/`removeEdit`/`removeProgramEdit` viram backend de confirmação, não sinal de "em edição".

### Bloco G — Máquinas (Fase 11)
- Migração do `flownc/data/maquinas/index.json` para MAQ-01..05 preservando dados por máquina (mapa da Seção 1); rotina de migração no `machine_store` com teste; seletor do cabeçalho lê **somente** `state.machines` (eliminar stub inicial do HTML).

### Bloco H — Biblioteca de referência (Fase 12)
- Nova entrada no menu lateral abrindo superfície read-only com o manual Fanuc; navegação por seções + busca simples; sem misturar com os snippets operacionais (`library_store`).

### Bloco I — Report de bugs (Fase 13)
- Modal DS (reaproveitar moldura de modal existente): descrição + contexto automático (versão, máquina ativa, tela). Fila local em JSON na pasta de dados → envio ao Worker/D1 quando online → painel admin. Retry silencioso em background.

### Bloco J — Modo guiado (Fase 8)
- Máquina de estados de tutorial com etapas persistentes (Adicionar pasta → montar edição → Conferir → Publicar); reiniciável pela Ajuda; bloqueio suave com dim conforme DS. Reaproveita modal de primeira execução e guidebar só como superfície visual. **Por último entre as features** — precisa da UI estabilizada para ancorar as etapas.

### Bloco K — Microinterações (Fase 14 — transversal final)
- Curadoria por contexto: confirmação, salvamento, stale/sincronização, status aplicado, onboarding. Motion curto e funcional; nada decorativo; `prefers-reduced-motion` respeitado em 100% dos casos.

---

## 4. Matriz de risco (herdada e ampliada)

| Risco | Prob. | Impacto | Mitigação |
|---|---|---|---|
| Colisão de atalhos de teclado (setas) | Média | Médio | Listeners checam `event.target` (input/textarea/modal ativo → ignora) |
| Rede SMB sem eventos de arquivo | Alta | Alto | Polling de 3 s como garantia além do watcher |
| Perda de seleção/edições na sincronização | Média | Alto | Merge inteligente preservando `selectedProgramIds` e edições |
| Marquee × scroll/seleção de texto | Baixa | Médio | `user-select:none`, `preventDefault()`, auto-scroll nas bordas |
| Colisão semântica `.editing` × edição de chip | Alta | Alto | Nome novo `chip-editing`; semânticas separadas (decisão fechada) |
| Migração de máquinas perder dados | Média | Alto | Rotina de migração com teste dedicado; dados por máquina preservados |

---

## 5. Verificação (por bloco e final)

1. **Automatizada:** `pytest flownc/tests/ -v` 100% verde a cada bloco (+ novos testes: `test_folder_monitor.py`, `test_web_bridge_explorer_actions.py`, `test_file_type_formatting.py`, teste de migração de máquinas); ruff + mypy limpos.
2. **QA de interface:** `flownc\.venv\Scripts\python.exe flownc/tests/qa_agent_test.py` sem regressão.
3. **Manual (roteiro do plano Explorer, Seção 4.C original):** seleção/teclado/marquee com 15 programas; busca "258" sem ocultar nada; duplicar/apagar refletindo no disco; criar `O9999.cnc` fora do app → tabela atualiza em ≤3 s com pulso e horário.
4. **Revisão visual:** protocolo `PROTOCOLO-DE-REVISAO-VISUAL.md` ao fim de cada bloco visual (B, C, D, E, F, H, I, J, K).

---

## 6. Governança

- Um bloco por vez, com gate **"pode seguir"** do Mestre entre blocos.
- Este documento é a referência principal de implementação; divergência descoberta durante a execução volta aqui antes de codar.
- Ao concluir cada bloco: atualizar `HANDOFF.md`; ao concluir o plano: consolidar aprendizados em `02-CONTEXTO-FLOWNC.md` e arquivar este doc conforme protocolo de limpeza.
