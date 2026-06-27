## 1. Gate 0 - Preparacao e congelamento

- [x] 1.1 Confirmar que `docs/operacional/PLANO-EXECUCAO-HTML-COMO-UI-REAL.md` existe com `status: pronto`.
- [x] 1.2 Criar a change OpenSpec `usar-html-contrato-como-ui-real`.
- [ ] 1.3 Validar a change com o validador OpenSpec usado no projeto.
- [x] 1.4 Registrar no contexto canonico a decisao de Web UI embarcada via `QWebEngineView`.
- [x] 1.5 Registrar que QWidgets atuais sao legado temporario e nao devem receber novo port visual manual.
- [x] 1.6 Bloquear novos ajustes visuais em `flownc/ui/style.qss` que copiem o contrato manualmente.

## 2. Gate 1 - Prova tecnica minima

- [x] 2.1 Verificar que `flownc/.venv` importa `PySide6.QtWebEngineWidgets.QWebEngineView`.
- [x] 2.2 Criar o shell experimental `flownc/ui/web_shell.py`.
- [x] 2.3 Carregar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` no shell experimental.
- [x] 2.4 Confirmar carregamento offline de assets, fontes e logo por screenshot/console.
- [x] 2.5 Abrir a janela experimental no tamanho alvo do app desktop.
- [x] 2.6 Capturar evidencias visuais da prova tecnica.

## 3. Gate 2 - Contrato visual controlado por estado

- [x] 3.1 Inventariar dados mockados do contrato.
- [x] 3.2 Criar `window.FlowNC.render(state)`.
- [x] 3.3 Extrair dados fixos para estado demo inicial.
- [x] 3.4 Preservar classes CSS, tokens e estrutura visual.
- [x] 3.5 Definir contrato JSON inicial na change.

## 4. Gate 3 - Ponte Python/JavaScript

- [x] 4.1 Criar `FlowNCBridge`.
- [x] 4.2 Registrar `FlowNCBridge` no `QtWebChannel`.
- [x] 4.3 Implementar `pickFolder()`.
- [x] 4.4 Implementar `addPrograms(paths)`.
- [x] 4.5 Implementar `selectProgram(id, selected)`.
- [x] 4.6 Implementar `createEdit(payload)`.
- [x] 4.7 Implementar `removeEdit(editId)`.
- [x] 4.8 Implementar `openEditor(programId)`.
- [x] 4.9 Implementar `saveEditor(programId, content)`.
- [x] 4.10 Implementar `runCheck(payload)`.
- [x] 4.11 Implementar `publish()`.
- [x] 4.12 Implementar `undoLastSave()`.

## 5. Gate 4 - Migracao vertical da tela Lote

- [x] 5.1 Criar flag temporaria `FLOWNC_WEB_UI=1`.
- [x] 5.2 Mapear `ProgramListV4` para estado JSON.
- [x] 5.3 Mapear `CompositorV4` para estado JSON.
- [x] 5.4 Mapear gavetas inline para estado JSON.
- [x] 5.5 Mapear rodape e resumo para estado JSON.
- [x] 5.6 Ligar importacao de programas reais ao HTML.
- [x] 5.7 Ligar chips, conflitos, selecao e resumo.
- [x] 5.8 Ligar modal de Conferir/Publicar.
- [x] 5.9 Confirmar renomeacao real no disco.
- [x] 5.10 Executar testes funcionais.

## 6. Gates seguintes

- [x] 6.1 Criar validacao visual automatizada por screenshots.
- [x] 6.2 Migrar Verificador em Lote.
- [~] 6.3 Migrar Editor. (N/A: "Editor 2D" e stub "Em breve" no contrato; editor real e o painel lateral do Lote, ja migrado no Gate 4)
- [~] 6.4 Migrar Biblioteca de Codigos. (N/A: nao existe como tela real neste contrato — "Biblioteca ISO" e "Em breve")
- [~] 6.5 Migrar Historico. (N/A: nao existe como tela real neste contrato)
- [x] 6.6 Migrar rail, topbar e rodape global. (ja sao parte do contrato HTML embarcado e renderizam no shell)
- [ ] 6.7 Remover legado visual substituido. (ENGATILHADO: aguarda conferencia geral do Mestre + "pode cortar"; ate la a UI Qt fica como fallback via FLOWNC_WEB_UI=0)
- [x] 6.8 Atualizar documentacao operacional final. (contexto canonico declara o contrato HTML executavel e a Web UI como caminho oficial/padrao)
