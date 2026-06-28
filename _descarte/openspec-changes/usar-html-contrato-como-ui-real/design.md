## Context

O FlowNC e um app desktop Windows em Python/PySide6. O contrato visual aprovado e `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`; ele deve deixar de ser apenas mockup e passar a ser a superficie real da interface. O backend Python existente permanece responsavel por arquivos, varredura, matcher, publicacao, historico, renomear e seguranca.

## Architecture

```text
Contrato HTML canonico
        |
        v
QWebEngineView no app PySide6
        |
        v
QtWebChannel
        |
        v
FlowNCBridge
        |
        v
Backend Python existente
```

## Decisions

1. O contrato HTML canonico e carregado diretamente no app. A migracao nao aceita ports aproximados do HTML/CSS para QWidgets/QSS.
2. QWidgets atuais continuam como legado temporario e fallback enquanto a Web UI nao fechar os gates funcionais e visuais.
3. Toda nova mudanca visual nasce no contrato HTML; `flownc/ui/style.qss` nao deve receber novos ajustes que copiem manualmente o contrato.
4. JavaScript fica limitado a renderizacao, coleta de intencoes do usuario e comunicacao com Python.
5. `FlowNCBridge` recebe payloads estruturados, valida ou delega validacao ao backend Python, e retorna estado JSON ou erro estruturado.
6. A migracao deve ser vertical: primeiro shell/prova tecnica, depois estado JSON, bridge, tela Lote por flag, screenshots, demais telas, remocao do legado.

## Initial State Contract

```json
{
  "version": 1,
  "screen": "lote",
  "folder": "C:\\CNC\\FUROS",
  "programs": [],
  "edits": [],
  "selectedProgramIds": [],
  "summary": {
    "programsWithEdits": 0,
    "plannedEdits": 0,
    "warnings": 0
  },
  "modal": null
}
```

## Bridge Surface

Metodos previstos para a primeira migracao:

- `pickFolder()`
- `addPrograms(paths)`
- `selectProgram(id, selected)`
- `createEdit(payload)`
- `removeEdit(editId)`
- `openEditor(programId)`
- `saveEditor(programId, content)`
- `runCheck(payload)`
- `publish()`
- `undoLastSave()`

## Risks

- `QWebEngineView` pode aumentar o executavel: medir no build antes de remover fallback.
- HTML atual mistura demo e visual: extrair `window.FlowNC.render(state)` em passos pequenos e comparar screenshots.
- Screenshots podem variar por ambiente: fixar viewport, DPI, fontes e tolerancia documentada.
- A bridge pode virar API ad hoc: manter metodo unico por intencao e estado JSON versionado.
