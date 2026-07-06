> **SUPERADO (2026-07-06)** — consolidado em `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER.md`; especificação vigente das correções: `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`. Referência histórica.

# PLANO DE EXECUÇÃO — REFATORAÇÃO DO PAINEL EDITOR EM LOTE (PADRÃO WINDOWS EXPLORER)

**Status:** Pendente de aprovação (Plano revisado, ancorado em código e pronto para execução)  
**Data:** 04/07/2026  
**Área:** Interface Visual, Ponte de Comunicação (`web_bridge.py`) e Motor de Monitoramento de Arquivos (`core/`)  
**Meta Principal:** Reduzir drasticamente a curva de aprendizado do operador de chão de fábrica, tornando a navegação, pesquisa, seleção, ações rápidas e atualização de pasta do Editor em Lote 100% equivalentes ao comportamento nativo do Explorador de Arquivos do Windows (Windows Explorer).

---

## 0. Resumo Executivo & Princípios Arquiteturais

A presente refatoração eleva a experiência de uso do **Editor em Lote** do FlowNC para um padrão de familiaridade imediata. O operador industrial, ao abrir a tela de lote, encontrará uma interface que se comporta exatamente como o Windows Explorer que ele já utiliza diariamente em seu computador.

### Princípios Inegociáveis (Alinhados ao `02-CONTEXTO-FLOWNC.md` e `PROTOCOLO-DE-MELHORIAS.md`)
1. **MOCKUP PRIMEIRO & DESIGN SYSTEM ESPELHO:** Toda alteração visual e comportamental (colunas, destaques de seleção, barra de ações rápidas, badge de sincronização) nasce primeiro em cópia/proposta do contrato canônico (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`) e no Design System (`docs/_canonico/03-DESIGN-SYSTEM.html`), antes de ser integrada à lógica da aplicação real.
2. **ANCORAGEM ESTREITA EM CÓDIGO (`arquivo:linha`):** Todas as análises de causa raiz e planos de ação citam as linhas exatas envolvidas nas estruturas atuais da aplicação (Bridge JS/Python, UI HTML e Core).
3. **ZERO REGRESSÃO & GRAVAÇÃO SEGURA:** A navegação e seleção no padrão Explorer não devem interferir na lógica de planejamento de edições (o Princípio 6 do PRD foi respeitado: *"A seleção não comanda alteração — marcar/desmarcar nunca cria, apaga ou reordena alteração"*). O motor de gravação atômica com conferência dupla SHA-256 permanece intocado.
4. **DESEMPENHO & TOKEN MÍNIMO:** O monitoramento de pasta e a busca sem ocultação ("jump-to-match") são projetados para máxima leveza de CPU/memória, suportando centenas de programas CNC sem travas na thread de interface.

---

## 1. Mapeamento de Dependências e Ordem Global de Execução

Para garantir uma implementação segura sem quebrar funcionalidades existentes, os 6 módulos solicitados foram organizados pela ordem lógica de dependência (Fundação de Dados → Ponte de Sincronização → Interface Visual e Interação):

```mermaid
flowchart TD
    A[Módulo 6: Coluna de Tipo de Arquivo<br>Backend + Contrato UI] --> B[Módulo 1: Navegação e Seleção Windows Explorer<br>Mouse, Setas, Shift, Ctrl e Marquee]
    A --> C[Módulo 2: Pesquisa de Arquivos Jump-to-Match<br>Sem ocultar arquivos]
    B --> D[Módulo 3: Barra Lateral de Ações Explorer<br>Copiar, Duplicar, Renomear, Apagar e Acesso Rápido]
    C --> E[Módulo 4: Atualização Automática da Pasta<br>QFileSystemWatcher + Polling Híbrido]
    E --> F[Módulo 5: Indicadores de Atualização Ao Vivo<br>Badge de Sincronização e Horário]
```

### Ordem Sequencial de Desenvolvimento
1. **Módulo 6 (Coluna Tipo de Arquivo):** Enriquecimento do schema JSON do programa no backend (`_program_from_path`) e ajuste de colunas na tabela HTML. (Baixo risco, fundação visual).
2. **Módulo 1 (Navegação e Seleção):** Reformulação dos event listeners de clique e teclado em `01-PAINEL-CONTRATO-VISUAL.html` para comportamento idêntico ao Explorer.
3. **Módulo 2 (Pesquisa Jump-to-Match):** Substituição do filtro destrutivo por busca contínua com rolagem e seleção automática do primeiro match.
4. **Módulo 3 (Barra Lateral de Ações):** Criação da barra de ferramentas operacionais de arquivo e implementação dos slots de disco na bridge.
5. **Módulo 4 (Monitoramento de Pasta):** Implementação do serviço de vigia de pasta (`QFileSystemWatcher` + polling leve de rede) acoplado ao estado da bridge.
6. **Módulo 5 (Indicadores de Sincronização):** Roteamento dos eventos do monitoramento para o badge de status e relógio em tempo real no topo da interface.

---

## 2. Detalhamento Técnico por Módulo (Análise, Causa Raiz e Plano de Execução)

### Módulo 1 — Navegação e Seleção no Padrão Windows Explorer
* **Objetivo:** Tornar a seleção por clique simples, teclas de seta (Cima/Baixo), Shift (seleção em intervalo), Ctrl (toggle individual) e arrasto de mouse (seleção por área / *rubber band*) idênticas ao Explorador de Arquivos do Windows.
* **Comportamento Atual & Causa Raiz [CONFIRMADA ✔]:**
  * Em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2909-2937` (`function rowEdit(fi, event)`), o clique no corpo da linha hoje é tratado de forma ambígua: se `activeEditorFileIdx !== null`, ele força a abertura do arquivo no Editor 2D (`openEditor(fi)`). Se o editor está fechado, ele faz um toggle simples do checkbox (`toggleSel(fi)`), não selecionando a linha como item único ativo.
  * Em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2666`, a linha (`.exprow`) carece de event handlers para navegação por teclado (`onkeydown` / `onkeyup`) e não distingue visualmente *foco de navegação* de *item checado*.
  * Não há mecanismo de seleção por área de arrasto (*marquee selection*) no container de listagem (`#explorer-wrap` / `#file-rows`).
* **Plano de Implementação (Passo a Passo):**
  * **Passo 1.1 (Reestruturação do Clique — Explorer Standard):** Modificar `rowEdit(fi, event)` em `01-PAINEL-CONTRATO-VISUAL.html:2909`:
    * *Clique simples (sem modificadores):* Desmarca todos os arquivos do lote (`f.sel = false` para todos) e marca exclusivamente o item clicado (`files[fi].sel = true`), definindo `lastSelectedFi = fi`.
    * *Ctrl + Clique:* Alterna o estado de seleção apenas do item clicado (`files[fi].sel = !files[fi].sel`), preservando os demais selecionados.
    * *Shift + Clique:* Seleciona de forma contínua todos os arquivos entre `lastSelectedFi` (ou índice 0) e `fi`, inclusive.
    * *Clique duplo (`ondblclick`):* Mantém a ação de abrir o arquivo no Editor 2D (separando claramente seleção de edição).
  * **Passo 1.2 (Navegação por Setas do Teclado):** Adicionar handler global de teclado (integração em `01-PAINEL-CONTRATO-VISUAL.html:2079` ou no `keydown` global):
    * Capturar `ArrowUp` e `ArrowDown` quando o foco estiver na lista ou quando não houver modal/input ativo.
    * Ao pressionar `ArrowDown`: desmarcar a seleção atual, selecionar o item `currentIndex + 1` (com limite no total de arquivos), rolar suavemente para mantê-lo visível (`scrollIntoView({ block: 'nearest' })`) e atualizar o resumo.
    * Ao pressionar `Shift + ArrowDown/Up`: expandir ou contrair o intervalo selecionado a partir do `lastSelectedFi`.
  * **Passo 1.3 (Seleção por Área — Marquee / Rubber Band):** Inserir lógica de arrasto no container `#file-rows` (`01-PAINEL-CONTRATO-VISUAL.html:1568`):
    * No `mousedown` no fundo vazio da lista: instanciar elemento flutuante `.marquee-box` (borda pontilhada azul `--brand-blue`, fundo azul semitransparente).
    * No `mousemove`: calcular retângulo de arrasto e testar intersecção (`getBoundingClientRect`) contra cada linha `.exprow`. Os itens interceptados recebem `f.sel = true` em tempo real.
    * No `mouseup`: remover a `.marquee-box`, consolidar a lista de selecionados e chamar `updateStats()`.
* **Critério de Conclusão Mensurável:** 100% dos cliques (simples, Ctrl, Shift), setas de teclado e arrasto de mouse comportam-se exatamente como o Windows Explorer. Zero quebra na contagem de arquivos e edições planejadas em `pytest` e `qa_agent_test.py`.

---

### Módulo 2 — Pesquisa de Arquivos "Jump-to-Match" (Sem Ocultar Arquivos)
* **Objetivo:** Substituir o atual comportamento de pesquisa que oculta arquivos incompatíveis por um sistema de busca estilo Explorer: toda a lista permanece visível, o sistema localiza o primeiro arquivo correspondente, move a seleção para ele e permite continuar navegando pelas setas.
* **Comportamento Atual & Causa Raiz [CONFIRMADA ✔]:**
  * Em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2640-2642` (dentro de `renderFiles()`), o código atual executa um filtro destrutivo no array visual:
    ```javascript
    if (query && !f.name.toLowerCase().includes(query)) {
      return; // Oculta o arquivo da lista renderizada!
    }
    ```
  * Em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:2514` (`renderImporter()`), ocorre exatamente o mesmo filtro de ocultação para a barra de pesquisa da gaveta de importação (`#imp-search-input` na linha 1747).
* **Plano de Implementação (Passo a Passo):**
  * **Passo 2.1 (Remoção do Filtro de Ocultação):** Eliminar a instrução `if (query && !f.name.toLowerCase().includes(query)) return;` tanto em `renderFiles()` (`01-PAINEL-CONTRATO-VISUAL.html:2640`) quanto em `renderImporter()` (`01-PAINEL-CONTRATO-VISUAL.html:2514`). A listagem completa deve ser sempre gerada no DOM.
  * **Passo 2.2 (Implementação do Jump-to-Match Inteligente):** Criar a função `jumpToFileMatch(query, listType)` no contrato JS:
    * Acionada no evento `oninput` e `onkeydown` (Enter ou F3 para saltar para a próxima ocorrência) dos campos `#file-search-input` (`01-PAINEL-CONTRATO-VISUAL.html:1556`) e `#imp-search-input` (`01-PAINEL-CONTRATO-VISUAL.html:1747`).
    * Ao digitar (ex.: `O257`), o algoritmo varre o array `files` a partir da posição atual e localiza o primeiro índice cujo atributo `name` contenha ou inicie com a string digitada.
    * Ao encontrar: desmarca os arquivos anteriores, define `files[matchIndex].sel = true`, atualiza a renderização com destaque visual contínuo (borda de foco + fundo selecionado) e executa `rowElement.scrollIntoView({ block: 'nearest', behavior: 'smooth' })`.
    * O operador pode imediatamente pressionar a Seta para Baixo ou Seta para Cima para navegar pelos arquivos adjacentes sem perder a posição na lista completa.
* **Critério de Conclusão Mensurável:** Digitar qualquer texto em `#file-search-input` ou `#imp-search-input` mantém 100% dos arquivos visíveis na tela, seleciona instantaneamente o primeiro match e rola a tela até ele com perfeição.

---

### Módulo 3 — Barra Lateral de Ações Rápida (Padrão Windows Explorer)
* **Objetivo:** Implementar no painel do Editor em Lote uma barra lateral/superior operacional de comandos sempre visíveis: **Acesso rápido**, **Copiar programa**, **Renomear programa**, **Duplicar programa** e **Apagar programa**, eliminando menus ocultos e reproduzindo o fluxo do Windows.
* **Comportamento Atual & Causa Raiz [CONFIRMADA ✔]:**
  * A barra de ferramentas superior (`.work-toolbar` em `01-PAINEL-CONTRATO-VISUAL.html:1530-1544`) hoje abriga apenas comandos do ciclo de *alterações de código* ("Adicionar edição", "Conferir", "Publicar", "Limpar edições"). Não existem botões para manipulação de arquivos físicos no disco ou gestão de pastas.
  * Em `flownc/ui/web_bridge.py:292` (`removeProgram`), o método atual apenas remove o programa da memória da área de trabalho (`self._state["programs"]`), sem oferecer funcionalidade nativa para apagar ou duplicar o arquivo real no disco ou acessar pastas frequentes.
* **Plano de Implementação (Passo a Passo):**
  * **Passo 3.1 (Especificação no Design System & Contrato HTML):**
    * Adicionar ao Design System (`03-DESIGN-SYSTEM.html` / `04-DESIGN-SYSTEM.md`) e ao cabeçalho do Editor em Lote (`01-PAINEL-CONTRATO-VISUAL.html:1555`, logo acima de `#explorer-wrap`) a barra `.explorer-actions-bar` (estilo ribalta/ribbon limpo, fundo neutro `--surface-2`, botões com ícones SVGs claros e legendas em português do chão de fábrica).
    * *Botões da Barra:*
      1. **Acesso Rápido:** Dropdown/popover listando as últimas 5 pastas abertas pela máquina ativa e atalho para "Escolher nova pasta..." (`pickFolder`).
      2. **Copiar Programa:** Copia o caminho/conteúdo dos programas selecionados para a área de transferência do Windows ou solicita pasta destino para cópia física.
      3. **Renomear Programa:** Abre diretamente a aba de lote "Renomear" no compositor ou aciona renomeio rápido para item único.
      4. **Duplicar Programa:** Cria uma cópia física idêntica do arquivo selecionado na mesma pasta com o sufixo `_copia` (ou `_copia2`), importando-a automaticamente para o lote.
      5. **Apagar Programa:** Exibe modal de confirmação do Design System (`#modal-clear-confirm` adaptado); se confirmado, remove o arquivo físico do disco e da listagem.
  * **Passo 3.2 (Implementação dos Slots de Disco na Bridge `web_bridge.py`):**
    * Criar métodos `@Slot(str, result=str)` em `FlowNCBridge`:
      * `duplicatePrograms(self, ids_json: str) -> str`: Lê cada programa, grava novo arquivo no disco usando `salvar_no_lugar` ou `shutil.copy2` preservando permissões, e aciona `_rebuild_derived()`.
      * `deleteProgramsFromDisk(self, ids_json: str) -> str`: Valida se não há edições pendentes bloqueantes, remove os arquivos do disco através de `path.unlink()` e limpa do estado `self._state["programs"]`.
      * `getQuickAccessFolders(self) -> str`: Retorna lista de pastas salvas nas preferências do perfil da máquina em `data/maquinas/<slug>/library.json`.
* **Critério de Conclusão Mensurável:** Botões sempre visíveis, alinhados com tokens `--brand-blue` / `--accent`. Ações de duplicar e apagar modificam o sistema de arquivos local com segurança e refletem no app em < 100ms.

---

### Módulo 4 — Atualização Automática da Pasta (Monitoramento Contínuo)
* **Objetivo:** Monitorar continuamente a pasta de trabalho aberta (local ou em rede compartilhada). Qualquer alteração externa (criação, exclusão, renomeação ou alteração de conteúdo) deve atualizar a interface automaticamente, sem intervenção manual.
* **Comportamento Atual & Causa Raiz [CONFIRMADA ✔]:**
  * Em `flownc/ui/web_bridge.py`, não há monitoramento de diretório. A lista de arquivos em `self._state["programs"]` é populada estaticamente quando o usuário clica em "Adicionar programas" (`addPrograms` na linha 215) ou "Importar" (`importPrograms` na linha 239).
  * O `QFileSystemWatcher` do Qt não está instanciado. Além disso, em ambientes industriais, pastas compartilhadas via rede SMB/CIFS frequentemente falham em enviar eventos nativos de notificação ao sistema operacional do cliente Windows, tornando um watcher puro insuficiente.
* **Plano de Implementação (Passo a Passo):**
  * **Passo 4.1 (Motor de Monitoramento Híbrido em `core/folder_monitor.py`):**
    * Criar módulo `flownc/core/folder_monitor.py` contendo a classe `FolderMonitor(QObject)`.
    * *Mecanismo 1 (Event-driven):* Instanciar `QFileSystemWatcher` para monitorar a pasta ativa e seus arquivos `.cnc` / `.nc` / etc.
    * *Mecanismo 2 (Polling de Rede Resiliente):* Instanciar um `QTimer` de baixo consumo de recursos rodando a cada **3.000 ms (3 segundos)**. Em cada ciclo, varre o diretório ativo, compara um hash de lista de arquivos (nomes, tamanhos e `st_mtime`) com o último snapshot conhecido.
    * Se detectar divergência (arquivo adicionado, removido, renomeado ou modificado no disco por outro computador ou CAM), emite sinal interno `folderContentChanged(dict)`.
  * **Passo 4.2 (Integração na Bridge e Atualização Não-Destrutiva):**
    * Em `flownc/ui/web_bridge.py`, conectar o sinal do monitor ao método `_on_folder_changed(self, new_snapshot)`.
    * O método compara os arquivos existentes na área de trabalho:
      * Arquivos apagados externamente são marcados com status de alerta ou removidos da listagem com aviso.
      * Arquivos criados ou alterados têm seus metadados (`mod`, `size`) atualizados através de `_program_from_path()`.
      * **Regra Anti-Regressão:** A atualização automática **nunca desmarca a seleção atual do operador** nem descarta edições planejadas que não tenham entrado em conflito.
    * Emitir sinal para o front-end: `self.stateChanged.emit(json.dumps(self.get_current_state()))`.
* **Critério de Conclusão Mensurável:** Criar, deletar ou modificar um arquivo `.cnc` via Windows Explorer fora do app (em pasta local ou rede simulada) faz o FlowNC atualizar a tabela em no máximo 3 segundos sem piscar a tela ou perder a seleção do usuário.

---

### Módulo 5 — Indicadores de Atualização da Pasta (Live Status)
* **Objetivo:** Adicionar indicadores visuais claros informando que a pasta recebeu uma atualização externa e exibindo o horário da última verificação/atualização realizada.
* **Comportamento Atual & Causa Raiz [CONFIRMADA ✔]:**
  * Em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1561` (`#explorer-wrap` e `.exphead`), não existe nenhum elemento de interface destinado a relatar o status da conexão com a pasta ou o histórico de sincronização temporal.
* **Plano de Implementação (Passo a Passo):**
  * **Passo 5.1 (Estrutura Visual no Contrato `01-PAINEL-CONTRATO-VISUAL.html`):**
    * Adicionar na barra de status superior da tabela de arquivos (`.exphead-main` em `01-PAINEL-CONTRATO-VISUAL.html:1563` ou em nova barra `.explorer-status-bar` abaixo dos filtros) os elementos:
      ```html
      <div class="folder-sync-status" id="folder-sync-status">
        <span class="sync-dot active" id="sync-dot" title="Monitorando pasta contínuamente"></span>
        <span class="sync-label" id="sync-label">Pasta atualizada</span>
        <span class="sync-timestamp" id="sync-timestamp">Última verificação: 14:40:15</span>
      </div>
      ```
    * Estilizar no CSS com tokens nativos: `--text-muted`, fonte em `--sans` 11px, bolinha verde discreta `--success` ou azul `--brand-blue` para status ativo.
  * **Passo 5.2 (Reatividade JS & Animação de Alerta de Sincronização):**
    * No método `renderFiles()` ou no handler de recepção de `stateChanged`, atualizar o texto de `#sync-timestamp` com o horário formatado (`HH:MM:SS`) fornecido pelo backend no payload de estado (`state.lastSyncTime`).
    * Quando o `state.folderUpdatedFlag` for verdadeiro (indicando que uma mudança externa acabou de ocorrer):
      * Adicionar classe de animação `.sync-pulse` no `#folder-sync-status` (brilho suave azul `--brand-blue` e ícone 🔄).
      * Exibir mensagem temporária em `#sync-label`: *"✨ Lista atualizada externamente"*.
      * Após 4.000 ms, remover a classe de destaque e reverter o texto para *"✓ Pasta sincronizada"*.
* **Critério de Conclusão Mensurável:** O horário da última sincronização é exibido com precisão. Alterações na pasta disparam o feedback visual de pulso suave em conformidade com o Design System em 100% das vezes.

---

### Módulo 6 — Coluna de Tipo de Arquivo
* **Objetivo:** Adicionar uma nova coluna à tabela de listagem contendo a identificação amigável do tipo do arquivo (ex.: Programa CNC, Código G, Arquivo ISO, etc.).
* **Comportamento Atual & Causa Raiz [CONFIRMADA ✔]:**
  * Em `flownc/ui/web_bridge.py:106-122` (`_program_from_path`), o dicionário gerado para o front-end possui apenas as chaves: `"id"`, `"name"`, `"path"`, `"mod"`, `"size"`, `"chips"`. O tipo ou extensão não é serializado.
  * Em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html:1561` (cabeçalho `.exphead`) e `2668` (corpo `.exprow` em `renderFiles()`), são desenhadas apenas 3 colunas: Nome (`.nm-line`), Modificado (`.col-dt`) e Tamanho (`.col-sz`).
* **Plano de Implementação (Passo a Passo):**
  * **Passo 6.1 (Backend - Mapeamento Semântico de Extensões CNC em `web_bridge.py`):**
    * Em `flownc/ui/web_bridge.py:115` (`_program_from_path`), adicionar o campo `"type": _fmt_file_type(path)`.
    * Criar função auxiliar `_fmt_file_type(path: Path) -> str`:
      ```python
      def _fmt_file_type(path: Path) -> str:
          """Retorna rótulo industrial amigável para a coluna Tipo."""
          suffix = path.suffix.lower()
          if suffix == "":
              return "Programa CNC"
          elif suffix in {".cnc", ".prg", ".eia", ".pgm", ".din", ".dnc"}:
              return f"Programa CNC ({suffix})"
          elif suffix in {".nc", ".iso", ".tap", ".ngc", ".mpf", ".spf", ".ptp", ".min", ".h"}:
              return f"Arquivo ISO ({suffix})"
          elif suffix == ".gcode":
              return "Código G (.gcode)"
          elif suffix == ".txt":
              return "Documento de Texto (.txt)"
          return f"Arquivo ({suffix})"
      ```
  * **Passo 6.2 (Contrato UI HTML - Inserção da Coluna no Layout):**
    * Em `01-PAINEL-CONTRATO-VISUAL.html:1564` (`.exphead`), adicionar `<div class="col-tp">Tipo</div>` entre a coluna Nome e Modificado.
    * Em `01-PAINEL-CONTRATO-VISUAL.html:2668` (dentro do template string de `renderFiles()`), adicionar a célula:
      `<div class="tp col-tp">${f.type || 'Programa CNC'}</div>`.
    * Ajustar o grid/flexbox CSS das classes `.exphead` e `.exprow` para definir largura fixa harmoniosa (ex.: `width: 140px; flex-shrink: 0;`), evitando amontoamento de colunas (conforme aprendizado §17.2: *"Colunas com auto amontoam → usar larguras fixas"*).
* **Critério de Conclusão Mensurável:** A coluna "Tipo" aparece perfeitamente alinhada entre Nome e Modificado, com textos descritivos claros e sem truncamento indevido ou quebra de layout em resoluções padrão (1280x720 ou superior).

---

## 3. Matriz de Risco & Mitigações

| Risco Técnico | Probabilidade | Impacto | Estratégia de Mitigação (Prevista no Plano) |
| :--- | :---: | :---: | :--- |
| **1. Colisão de Atalhos de Teclado (Setas Cima/Baixo)** | Média | Médio | Os listeners de teclado no JS verificarão `event.target`. Se o usuário estiver digitando dentro de um `<input>`, `<textarea>` ou com um modal aberto (`.modal-overlay.on`), as setas de navegação da lista serão ignoradas, preservando o comportamento normal do form. |
| **2. Falha em Notificação de Pasta em Rede SMB/CIFS** | Alta | Alto | O monitoramento não confiará unicamente no `QFileSystemWatcher`. A implementação do **polling de 3 segundos** em `folder_monitor.py` é a garantia de que mesmo em servidores de rede antigos ou em mapeamentos de unidade do Windows a interface atualizará sem falha. |
| **3. Perda de Seleção/Edições durante Sincronização Automática** | Média | Alto | A atualização da lista na bridge (`_on_folder_changed`) fará um **merge inteligente**: manterá no estado JSON os IDs atualmente marcados em `selectedProgramIds` e preservará intacto o array de edições (`self._edits`), revalidando o escopo silenciosamente. |
| **4. Conflito Visual entre Marquee Selection e Scroll** | Baixa | Médio | O arrasto de mouse para seleção por área (`.marquee-box`) precaverá o comportamento padrão de seleção de texto do navegador (`user-select: none` e `event.preventDefault()`) e acionará auto-scroll suave quando o cursor atingir as bordas superior ou inferior do painel `#explorer-wrap`. |

---

## 4. Plano de Verificação & Testes de Aceitação

A validação da refatoração seguirá o protocolo estrito de zero regressões estabelecido no projeto FlowNC.

### A. Testes Automatizados (Zero Regressão Backend & Bridge)
Antes de qualquer submissão ou encerrar de etapa, rodar a suíte completa no terminal:
```powershell
# 1. Validação unitária e de integração do core e ponte (deve manter 100% verde nos >250 testes)
pytest flownc/tests/ -v

# 2. Executar teste de verificação específico de contratos de arquivo e tipagem
pytest flownc/tests/test_file_handler.py flownc/tests/test_matcher.py -v
```

*Novos Testes Automatizados a Adicionar em `flownc/tests/`:*
* `test_folder_monitor.py`: Validar se a classe `FolderMonitor` emite corretamente o sinal quando arquivos simulados em diretório temporário (`tmp_path`) são criados, deletados, renomeados ou tocados (modificados no `st_mtime`).
* `test_web_bridge_explorer_actions.py`: Validar os novos slots da bridge (`duplicatePrograms`, `deleteProgramsFromDisk`, `getQuickAccessFolders`) verificando a persistência no sistema de arquivos temporário e a integridade do estado JSON resultante.
* `test_file_type_formatting.py`: Verificar se `_fmt_file_type(path)` retorna corretamente as strings industriais para as 18 extensões de `_CNC_SUFFIXES` e arquivos sem extensão.

### B. Teste Automatizado de Interface (QA Agent)
Executar o simulador ponta a ponta de interface do FlowNC:
```powershell
flownc\.venv\Scripts\python.exe flownc/tests/qa_agent_test.py
```
*Critério:* Todos os fluxos (17/17 ou superior) devem passar sem regressão no tempo de resposta da UI.

### C. Roteiro de Verificação Manual (Presencial no App Real)
1. **Verificação de Seleção & Teclado:**
   * Abrir o app e carregar uma pasta com 15 programas CNC.
   * Clicar no 3º programa: verificar se fica destacado.
   * Pressionar Seta para Baixo 4 vezes: verificar se a seleção desce para o 4º, 5º, 6º e 7º programa, desmarcando os anteriores e rolando a tela suavemente.
   * Pressionar `Shift + Clique` no 12º programa: verificar se todos os itens do 7º ao 12º ficam marcados e com contador "6 selecionados".
   * Pressionar `Ctrl + Clique` no 9º programa: verificar se apenas o 9º é desmarcado, mantendo o restante do intervalo selecionado.
   * Arrastar o mouse desenhando uma caixa azul no espaço vazio sobre 4 programas: verificar se são marcados instantaneamente ao soltar o clique.
2. **Verificação de Busca Jump-to-Match:**
   * Digitar "258" na barra de pesquisa superior (`#file-search-input`).
   * Verificar se **nenhum arquivo desaparece** da lista.
   * Verificar se o primeiro programa contendo "258" (ex.: `O2580.cnc`) é automaticamente selecionado e focado na tela.
   * Pressionar Seta para Baixo: verificar se a navegação continua normalmente a partir do `O2580.cnc`.
   * Repetir o teste na barra de pesquisa da gaveta "Importar".
3. **Verificação da Barra Lateral de Ações:**
   * Selecionar 2 programas e clicar no novo botão **"Duplicar programa"**: verificar se os arquivos `..._copia.cnc` aparecem imediatamente na lista e no disco.
   * Clicar em **"Apagar programa"**, confirmar no modal: verificar se o arquivo é removido do disco local e desaparece da listagem da UI em < 100ms.
4. **Verificação de Atualização Automática & Sincronização:**
   * Com o FlowNC aberto e a lista visível, abrir o Windows Explorer (ou Bloco de Notas) fora do app.
   * Criar um arquivo chamado `O9999.cnc` na mesma pasta do projeto no disco.
   * Aguardar no máximo 3 segundos e observar o FlowNC:
     * O indicador superior `#folder-sync-status` deve pulsar com brilho azul.
     * A mensagem *"✨ Lista atualizada externamente"* deve aparecer por 4 segundos.
     * O programa `O9999.cnc` deve aparecer automaticamente na listagem, com a coluna Tipo marcando `"Programa CNC (.cnc)"`.
     * O relógio de "Última verificação" deve atualizar para o horário exato do evento.

---

## 5. Cronograma de Entrega e Checklist de Tarefas

O desenvolvimento será executado pelo agente em estrita observância a este plano após a autorização com o comando **"pode seguir"**:

- [ ] **Fase 1: Fundação Backend & Schema (Módulo 6 & 3)**
  - [ ] Adicionar formatação industrial de tipos de arquivo em `web_bridge.py` (`_fmt_file_type`).
  - [ ] Implementar métodos `@Slot` para duplicação, exclusão física de disco e acesso rápido em `web_bridge.py`.
  - [ ] Escrever e rodar testes unitários no `pytest` para formatação e novos slots.
- [ ] **Fase 2: Motor de Monitoramento de Pasta (Módulo 4)**
  - [ ] Criar módulo `flownc/core/folder_monitor.py` com watcher nativo + polling de 3s para SMB/rede.
  - [ ] Conectar sinais do monitor ao método `_on_folder_changed` em `web_bridge.py` com merge inteligente de seleção e edições.
  - [ ] Adicionar testes em `test_folder_monitor.py` e validar sem regressão.
- [ ] **Fase 3: Contrato Visual & Design System (Módulo 6, 3 e 5)**
  - [ ] Criar cópia de trabalho do contrato `01-PAINEL-CONTRATO-VISUAL.html` e documentar novos tokens em `03-DESIGN-SYSTEM.html`.
  - [ ] Adicionar coluna "Tipo" (`.col-tp`) no cabeçalho e linhas da tabela HTML.
  - [ ] Desenhar a barra lateral/superior de ações Explorer (`.explorer-actions-bar`) com botões Acesso Rápido, Copiar, Renomear, Duplicar e Apagar.
  - [ ] Adicionar barra/badge de status de sincronização ao vivo (`#folder-sync-status`) com animação de pulso.
- [ ] **Fase 4: Interações JS Padrão Explorer (Módulo 1 & 2)**
  - [ ] Atualizar `rowEdit` no contrato HTML para suportar clique simples de seleção única, Ctrl+clique e Shift+clique.
  - [ ] Adicionar handlers de teclado (`ArrowUp`, `ArrowDown`, `Shift+ArrowUp/Down`) com rolagem automática suave.
  - [ ] Implementar seleção por arrasto de mouse (*marquee / rubber band selection*) com caixa flutuante `.marquee-box`.
  - [ ] Remover filtros destrutivos de ocultação em `renderFiles()` e `renderImporter()`.
  - [ ] Implementar busca contínua "Jump-to-Match" (`jumpToFileMatch`) focando e selecionando a primeira ocorrência sem ocultar itens.
- [ ] **Fase 5: Sincronização Final, Sincronização com App Real & Verificação**
  - [ ] Transferir modificações validadas do contrato HTML para `flownc/ui/web_bridge.py` e arquivos estáticos empacotados.
  - [ ] Executar suíte completa de regressão (`pytest flownc/tests/` + `qa_agent_test.py`).
  - [ ] Realizar teste manual completo no executável Windows conforme roteiro da Seção 4.C.
  - [ ] Atualizar `HANDOFF.md` e registrar conclusão no `02-CONTEXTO-FLOWNC.md`.
