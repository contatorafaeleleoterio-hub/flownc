# CLAUDE.md — FlowNC
> **FONTE ÚNICA DA VERDADE — PAINEL.** O contrato visual é `mockups/FlowNC_painel_final_aprovado.html` (refinado aprovado 24/06/2026). Os tokens/componentes vêm de `docs/_canonico/design-system.html`, alinhado a esse mockup. Qualquer divergência (app, doc ou outro HTML) é dívida a quitar contra este par. Material anterior vive em `_descarte/` e **não deve ser consultado nem implementado**.

## Stack
- App desktop Windows. Python 3.11+, PySide6 (GUI) + CLI. Código em `flownc/`.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe`.
- Verificação: pytest (verde, zero regressões — usar o venv `flownc/.venv` com PySide6 6.11.1), mypy, ruff.

## Objetivo atual
**Finalizar o FlowNC para lançamento.** O app já é funcional (4 telas, Conferir→Publicar real). Falta: Renomear programa, padronizar cartões/ações, logo no rail, sincronizar mockup↔app e atualizar a documentação. Plano: `PLAN.md` (raiz). **Contexto central (LER PRIMEIRO): `docs/_canonico/CONTEXTO-FLOWNC.md`** — fonte de verdade única. Contrato visual: **`mockups/FlowNC_painel_final_aprovado.html`**. Estado entre sessões: `HANDOFF.md`. Detalhe de telas/fluxos: `docs/CONTEXTO-IA.md`.

> **Regra de versão:** o v4 é o único alvo. Material antigo está em `_descarte/` e não se menciona mais (ver memória `arquivar-obsoleto-versao-antiga`).

> **Regra de processo — MOCKUP PRIMEIRO:** o mockup `mockups/FlowNC_painel_final_aprovado.html` é o **contrato** de design (refinado aprovado em 24/06/2026 — material anterior em `_descarte/`, não consultar). Toda alteração de interface nasce **primeiro no mockup**; só depois vai ao app (`flownc/`). Divergência = dívida de sincronia a quitar.

## Estrutura
- `flownc/ui/` — interface v4: `main_window.py` (maestro: topo + rail + `QStackedWidget`), `components/` (`rail.py`, `top_bar.py`, `code_combo.py`), `screens/` (Lote/Editor/Códigos/Histórico), `editor_panel.py` (motor de edição, adaptado no Bloco 7).
- `flownc/core/` — lógica estável (`inplace_save.py`, matcher, etc.).
- `docs/_canonico/` — **contratos protegidos** (não mudar sem autorização): **`CONTEXTO-FLOWNC.md` ★ fonte de verdade única**, `ARQUITETURA.md`, `design-system.html` + `DESIGN-SYSTEM.md` + `MAPA-ELEMENTOS.md`, `PRD.md`, `DECISOES.md`, `MONETIZACAO.md`, `PAGINA-DE-VENDAS.md`, `PLANO-NOVA-PROPOSTA-PAINEL.md`, `guia-design-painel-industrial.md`. Ver `docs/_canonico/LEIA-ME.md`.
- `docs/operacional/` — vivos: `HISTORICO-VERSOES.md`. **Plano vivo: `PLAN.md` (raiz)** · estado: `HANDOFF.md` (raiz) · `CONTRIBUTING.md` (raiz). Índice geral: `docs/README.md`.
- `docs/` — apoio/referência (não-contrato): `CONTEXTO-IA.md` (telas/fluxos), etc. Material antigo em `_descarte/`.
- `openspec/` — fluxo OpenSpec (propose → apply → archive).

## Continuidade — protocolos de sessão

### Início de sessão (gatilho: "continuar")
Ler **apenas** este `CLAUDE.md` (automático) + **`docs/_canonico/CONTEXTO-FLOWNC.md`** + `HANDOFF.md`. Resumir em ≤3 linhas (onde parou + próximo passo) e executar. **Não varrer o projeto**; só abrir outros arquivos se a tarefa exigir. (Objetivo: economizar tokens — todo o contexto está no doc consolidado.)

### Fim de sessão (gatilho: "fim de sessão" ou "encerrar sessão")
1. Atualizar `HANDOFF.md` (≤20 linhas: feito / onde parou / próximo passo).
2. **Consolidar** em `docs/_canonico/CONTEXTO-FLOWNC.md` o que mudou de duradouro (decisões, padrões, aprendizados, o-que-não-fazer) — enxuto, sem duplicar.
3. Registrar lição em `LESSONS.md` se houver erro/correção relevante.
4. Atualizar `MEMORY.md` se mudou o estado macro.
5. `git add` + `commit` (sem push, salvo pedido).
6. Confirmar em 2–3 linhas o que foi salvo.

## Regras de Entrega de Arquivos / Interação
- **Localização de Arquivos:** Sempre que o usuário pedir um documento, imagem ou qualquer arquivo, forneça o **caminho absoluto e local exato** formatado obrigatoriamente dentro de um bloco de código (code block: ```). Isso garante que a interface exiba o botão de "Copiar" automático ao lado do texto. Explique que os links `file://` abrem apenas abas internas no chat e não o Windows Explorer diretamente, sendo o caminho no bloco de código a forma ideal para copiar e colar no Explorer do Windows.


