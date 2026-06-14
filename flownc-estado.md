# Estado FlowNC

## Atual

- Produto: FlowNC.
- Pasta de codigo: `flownc/`.
- Documentacao ativa: `docs/README.md` como entrada unica.
- Mockup v4 `mockups/painel-final.v4.html`: **aprovado** (contrato visual de telas e lógica).
- Editor integrado por arquivo: **implementado** (`core/inplace_save.py` + `ui/editor_panel.py` + integração no `main_window`).
- EXE novo: **gerado** em `flownc/dist/FlowNC/FlowNC.exe` (contém o editor). Atenção: ainda tem o **visual antigo** — o redesenho v4 está em andamento na Fase 2.
- OpenSpec pendente: `motor-contagem-e-publicacao` (proposta+validada; renomeada — a parte "Retirar" saiu do escopo).
- **Plano de execução vigente: `PLAN.md` (raiz).** Termos e definições em `docs/CONTEXTO.md`.
- **Design antigo: descartado.** Única referência válida para o app é o mockup v4.
- **Plano de Landing Page:** Aprovado e consolidado em `docs/PLANO-LANDING-PAGE.md` (repositório local na pasta `site/`).

## Proximo passo imediato

**Execução da Landing Page do FlowNC (Pasta `site/`).**
O plano de implementação da página de vendas de alta conversão está aprovado em `docs/PLANO-LANDING-PAGE.md`. Ao iniciar uma nova sessão de desenvolvimento, deve-se **iniciar imediatamente a codificação do site** (criar os arquivos `site/index.html`, `site/style.css` e `site/js/main.js`), incorporando a simulação interativa baseada no visual do mockup v4 e as diretrizes de cores/tipografia.

A Fase 2 (redesenho visual do app) e smoke tests adicionais serão retomados após a conclusão da Landing Page.

