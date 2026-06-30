# Arquivo morto — 2026-06-30

Material movido (não apagado) para reduzir ruído de navegação. O único plano vivo é a
**Refatoração do Painel (9 itens)** em `docs/PLANEJAMENTO/REFATORACAO-2026-06-29/`.
Nada aqui deve ser consultado nem reimplementado.

## seletor-maquina-anterior/
Plano e artefatos do "Seletor de Máquina / Refatoração Visual" anterior (loop de 29/06).
**Superado** pelos ITEM-07 (config inicial) e ITEM-08 (seletor de comando) da refatoração viva.
- `PLANO-REFAT-VISUAL.md` — estava indevidamente em `docs/_canonico/` (pasta de contratos).
- `RELATORIO-CONCLUSAO-LOOP.md`, `RELATORIO-AUDITORIA-VISUAL.md`, `PROTOCOLO-EXECUCAO-LOOP.md` — artefatos do loop encerrado.
- `change-seletor-maquina-backend/` — mudança OpenSpec (23 tarefas, 0 feitas) descartada.
- `seletor-maquina-backend.md` — ponteiro de spec correspondente.

## editor-2d/
Plano/mockups do "Editor 2D". **Superado** pela refatoração viva (já anotado no `PLAN.md`).
Os componentes aprovados foram integrados ao contrato `01-PAINEL-CONTRATO-VISUAL.html`.

## html-ui-real/
- `PLANO-EXECUCAO-HTML-COMO-UI-REAL.md` — **estratégia CONCLUÍDA**, não descartada.
  Foi a migração que fez o app renderizar o contrato HTML direto no QWebEngine (em vez de
  copiar o mockup em QWidgets). Gates 0–6 entregues; o app já roda assim hoje
  (`flownc/ui/web_shell.py` + `web_bridge.py`). **Pendente apenas o Gate 7** = remover a
  tela Qt antiga (fallback `FLOWNC_WEB_UI=0`) — fora do escopo dos 9 itens.
  A arquitetura adotada está fixada em `docs/_canonico/07-ARQUITETURA.md`.
- A change OpenSpec `usar-html-contrato-como-ui-real` estava vazia (só pasta `baseline`) e foi removida.

## pesquisa-mercado/
Material de marketing/pesquisa de mercado (não toca o código do app). Movido para limpar a raiz.
