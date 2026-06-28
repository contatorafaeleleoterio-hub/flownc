## Why

O contrato visual aprovado em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` virou a fonte unica de layout do FlowNC, mas o app ainda carrega uma reproducao visual em QWidgets/QSS. Isso cria dois sistemas visuais concorrentes e torna cada ajuste de fidelidade caro, aproximado e sujeito a regressao.

Esta change oficializa e inicia a migracao para uma Web UI embarcada: o app desktop PySide6 deve renderizar diretamente o contrato HTML canonico em `QWebEngineView`, usando `QtWebChannel` para enviar intencoes ao backend Python existente.

## What Changes

- Criar uma prova tecnica minima com `QWebEngineView` carregando o contrato HTML canonico.
- Registrar que QWidgets/QSS de UI visual passam a ser legado temporario durante a migracao.
- Definir o contrato JSON inicial da Web UI e a ponte Python/JavaScript como caminho oficial.
- Migrar verticalmente a tela Lote por flag temporaria antes de remover qualquer legado.
- Criar validacao visual por screenshots para impedir divergencia entre contrato e UI real.

## Non-Goals

- Nao recriar o contrato visual em QWidgets.
- Nao mover material para `_descarte/`.
- Nao alterar regra de negocio critica para JavaScript.
- Nao remover a UI atual antes de a Web UI provar fluxo real e testes funcionais.
- Nao alterar o contrato visual canonico salvo quando a fase exigir uma decisao visual duradoura.

## Success Criteria

- `QWebEngineView` carrega `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` no app.
- A Web UI se comunica com Python por uma bridge unica e versionada.
- Python continua dono de scan, matcher, publicacao, historico, renomear, gravacao segura e validacoes criticas.
- A tela Lote pode ser aberta pela Web UI atras de `FLOWNC_WEB_UI=1`.
- Screenshots de contrato e Web UI passam por comparacao automatizada documentada.
- O legado visual substituido deixa de ser importado quando a migracao terminar.
