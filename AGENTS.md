# AGENTS.md — FlowNC

## Stack
- App desktop Windows. Python 3.11+, PySide6 (GUI) + CLI. Código em `flownc/`.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe`.
- Verificação: pytest (verde, zero regressões — usar o venv `flownc/.venv` com PySide6 6.11.1), mypy, ruff.

## Objetivo atual
**Finalizar o FlowNC para lançamento.** O app já é funcional (4 telas, Conferir→Publicar real, incluindo Renomear programa no disco). Falta: padronizar cartões/ações, logo no rail, sincronizar mockup↔app e atualizar a documentação. Plano: `PLAN.md` (raiz). **Contexto central (LER PRIMEIRO): `docs/_canonico/02-CONTEXTO-FLOWNC.md`** — fonte de verdade única. Contrato visual: **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`**. Estado entre sessões: `HANDOFF.md`. Detalhe de telas/fluxos: `docs/_canonico/09-GUIA-INTERACOES.md`.

> **Regra de versão:** o v4 é o único alvo. Material antigo está em `_descarte/` e não se menciona mais (ver memória `arquivar-obsoleto-versao-antiga`).

> **Regra de processo — MOCKUP PRIMEIRO:** o mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` é o **contrato** de design. Toda alteração de interface nasce **primeiro no mockup**; só depois vai ao app (`flownc/`). Divergência = dívida de sincronia a quitar.

## Estrutura
- `flownc/ui/` — interface. **A UI real é o HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` carregado no app via QWebEngine; corrigir/mudar a UI = editar esse HTML.** Shell: `web_shell.py` (carrega o HTML em `QWebEngineView`); ponte: `web_bridge.py` (`FlowNCBridge`, métodos `@Slot` que ligam os cliques à lógica Python). A UI Qt antiga (`main_window.py` + `screens/` + `components/`) é **fallback** (`FLOWNC_WEB_UI=0`), em remoção no Gate 7. Contrato da ponte: `docs/_canonico/07-ARQUITETURA.md`.
- `flownc/core/` — lógica estável (`inplace_save.py`, matcher, etc.).
- `docs/_canonico/` — **contratos protegidos** (não mudar sem autorização), numerados por importância: **`01-PAINEL-CONTRATO-VISUAL.html` ★ contrato visual**, **`02-CONTEXTO-FLOWNC.md` ★ fonte de verdade única**, `03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` + `05-MAPA-ELEMENTOS.md`, `06-PRD.md`, `07-ARQUITETURA.md`, `08-DECISOES.md`, `09-GUIA-INTERACOES.md`. Ver `docs/_canonico/00-LEIA-ME.md`.
- `docs/operacional/` — vivos: `HISTORICO-VERSOES.md`, `PROTOCOLO-DE-TESTES.md`, `PROTOCOLO-DE-LIMPEZA.md`, `PROTOCOLO-DE-REVISAO-DE-PLANO.md`, `PROTOCOLO-BUILD-EXE.md`. **Plano vivo: `PLAN.md` (raiz)** · estado: `HANDOFF.md` (raiz) · `CONTRIBUTING.md` (raiz). Índice geral: `docs/README.md`.
- `docs/` — apoio/referência (não-contrato) e `docs/operacional/` (vivos). Material antigo em `_descarte/`.
- `openspec/` — fluxo OpenSpec (propose → apply → archive).

## Continuidade — protocolos de sessão

### Início de sessão (gatilho: "continuar")
Ler **apenas** este `AGENTS.md` (automático) + **`docs/_canonico/02-CONTEXTO-FLOWNC.md`** + `HANDOFF.md`. Resumir em ≤3 linhas (onde parou + próximo passo) e executar. **Não varrer o projeto**; só abrir outros arquivos se a tarefa exigir. (Objetivo: economizar tokens — todo o contexto está no doc consolidado.)

### Fim de sessão (gatilho: "fim de sessão" ou "encerrar sessão")
1. Atualizar `HANDOFF.md` (≤20 linhas: feito / onde parou / próximo passo).
2. **Consolidar** em `docs/_canonico/02-CONTEXTO-FLOWNC.md` o que mudou de duradouro (decisões, padrões, aprendizados, o-que-não-fazer) — enxuto, sem duplicar.
3. Registrar lição em `LESSONS.md` se houver erro/correção relevante.
4. Atualizar `MEMORY.md` se mudou o estado macro.
5. `git add` + `commit` (sem push, salvo pedido).
6. Confirmar em 2–3 linhas o que foi salvo.

## Regras de Entrega de Arquivos / Interação
- **Localização de Arquivos:** Sempre que o usuário pedir um documento, imagem ou qualquer arquivo, forneça o **caminho absoluto e local exato** formatado obrigatoriamente dentro de um bloco de código (code block: ```). Isso garante que a interface exiba o botão de "Copiar" automático ao lado do texto. Explique que os links `file://` abrem apenas abas internas no chat e não o Windows Explorer diretamente, sendo o caminho no bloco de código a forma ideal para copiar e colar no Explorer do Windows.


