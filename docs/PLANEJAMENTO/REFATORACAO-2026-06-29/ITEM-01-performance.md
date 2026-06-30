# ITEM 01 — Performance (lentidão geral)

**Status:** pendente · **Tipo:** técnico/UI · **Prioridade:** 1 (base) · **Depende de:** —

## Objetivo
Eliminar a lentidão na abertura do editor, os travamentos de tela e a demora ao listar pastas com muitos programas — **sem trocar a tecnologia base** (QWebEngine permanece).

## Causa raiz (ver análise em `00-INDICE-E-ANALISE.md §A`)
1. Editor desenha o arquivo inteiro de uma vez + ouvinte de clique por código/linha (`renderEditor2D`, contrato ~2489).
2. Cada clique relê todos os arquivos do disco (`_rebuild_derived`/`_scan_lote`, `web_bridge.py`).
3. Lista de programas redesenhada inteira (`renderFiles`/`renderImporter`).

## Escopo / tarefas
- [ ] **Medir baseline** (abrir editor de arquivo grande; carregar ~500 arquivos). Registrar números.
- [ ] **Adotar CodeMirror 6** (MIT, offline, embarcado em `flownc/assets/`) no editor 2D, no lugar do renderizador manual. Manter coloração por famílias de código (mapear para o tema do DS) e "ir para linha" (Ctrl+G).
- [ ] **Cache de leitura no Python:** ler cada arquivo uma vez, guardar em memória; reprocessar só o que muda; evitar reserializar o estado inteiro a cada clique.
- [ ] **Virtualizar/renderizar em pedaços** a lista de programas e a gaveta de importação.
- [ ] **Medir depois** e comparar; documentar ganho.

## Critério de conclusão
Editor abre arquivo grande sem travar (alvo: < ~300 ms); marcar/criar edição instantâneo com centenas de arquivos; listar pasta grande sem engasgo. Testes verdes, sem regressão.

## Riscos / atenção
- Embarcar CodeMirror offline (sem CDN) e empacotar no `FlowNC.spec`.
- Preservar contrato visual/DS (cores, tipografia mono, gutter).
- Não quebrar a ponte `openEditor`/`saveEditor`.

## Processo
DS (tokens de cores do editor) → contrato `01` (trocar a área do editor) → app/empacotamento. Conferir fidelidade.
