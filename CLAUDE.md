# CLAUDE.md — FlowNC
> **FONTE ÚNICA DA VERDADE — PAINEL.** O contrato visual é `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (refinado aprovado 24/06/2026). Os tokens/componentes vêm de `docs/_canonico/03-DESIGN-SYSTEM.html`, alinhado a esse mockup. Qualquer divergência (app, doc ou outro HTML) é dívida a quitar contra este par. Material anterior vive em `_descarte/` e **não deve ser consultado nem implementado**.

## Stack
- App desktop Windows. Python 3.11+, PySide6 (GUI) + CLI. Código em `flownc/`.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe`.
- Verificação: pytest (verde, zero regressões — usar o venv `flownc/.venv` com PySide6 6.11.1), mypy, ruff.

## Objetivo atual
**Finalizar o FlowNC para lançamento.** O app já é funcional (4 telas, Conferir→Publicar real, incluindo Renomear programa no disco). Falta: padronizar cartões/ações, logo no rail, sincronizar mockup↔app e atualizar a documentação. Plano: `PLAN.md` (raiz). **Contexto central (LER PRIMEIRO): `docs/_canonico/02-CONTEXTO-FLOWNC.md`** — fonte de verdade única. Contrato visual: **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`**. Estado entre sessões: `HANDOFF.md`. Detalhe de telas/fluxos: `docs/_canonico/09-GUIA-INTERACOES.md`.

> **Regra de versão:** o v4 é o único alvo. Material antigo está em `_descarte/` e não se menciona mais (ver memória `arquivar-obsoleto-versao-antiga`).

> **Regra anti-histórico (NÃO IGNORAR):** a verdade do que fazer está SOMENTE em `HANDOFF.md` + `PLAN.md` + `docs/PLANEJAMENTO/` (planos pendentes, ex.: `PLANO-VERIFICACAO-REFATORACAO.md`). **Proibido reconstruir tarefas a partir do histórico do git** ou de mockups/changes fora de `docs/_canonico/` — `mockups/painel_final_aprovado.html`, a change `mockup-redesign-lote` e planos antigos de "Editor 2D" estão **superados**. Em dúvida, perguntar ao Mestre — nunca inventar item a partir de commits antigos.

> **Regra de processo — MOCKUP PRIMEIRO:** o mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` é o **contrato** de design (refinado aprovado em 24/06/2026 — material anterior em `_descarte/`, não consultar). Toda alteração de interface nasce **primeiro no mockup**; só depois vai ao app (`flownc/`). Divergência = dívida de sincronia a quitar.

> **★ REGRA DE FIDELIDADE VISUAL (inegociável — vale para QUALQUER nova implementação, a qualquer momento):** todo código da parte visual e toda edição de design devem ser **fiéis ao contrato** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` **e às regras do Design System** `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04-DESIGN-SYSTEM.md`). **Proibido "port aproximado":** se o código divergir do contrato/DS em layout, espaçamento, cor, tipografia, componente, estado ou comportamento, isso é **defeito a corrigir** — não uma variação aceitável. Antes de fechar qualquer tarefa visual, conferir **item a item** contra o contrato + DS. Quem mudou o contrato e não re-sincronizou o app deixou dívida; quem implementa UI re-verifica a fidelidade sempre.

## Estrutura
- `flownc/ui/` — interface. **A UI real é o HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` carregado no app via QWebEngine; corrigir/mudar a UI = editar esse HTML.** Shell: `web_shell.py` (carrega o HTML em `QWebEngineView`); ponte: `web_bridge.py` (`FlowNCBridge`, métodos `@Slot` que ligam os cliques à lógica Python). A UI Qt antiga (`main_window.py` + `screens/` + `components/`) é **fallback** (`FLOWNC_WEB_UI=0`), em remoção no Gate 7. Contrato da ponte: `docs/_canonico/07-ARQUITETURA.md`.
- `flownc/core/` — lógica estável (`inplace_save.py`, matcher, etc.).
- `docs/_canonico/` — **contratos protegidos** (não mudar sem autorização), numerados por importância: **`01-PAINEL-CONTRATO-VISUAL.html` ★ contrato visual**, **`02-CONTEXTO-FLOWNC.md` ★ fonte de verdade única**, `03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` + `05-MAPA-ELEMENTOS.md`, `06-PRD.md`, `07-ARQUITETURA.md`, `08-DECISOES.md`, `09-GUIA-INTERACOES.md`. Ver `docs/_canonico/00-LEIA-ME.md`.
- `docs/marketing/` — **contratos CANÔNICOS de vendas/marketing** (página de vendas `site/`): `01-COPY-PAGINA.md` ★ contrato da copy (todo texto no ar), `02-DS-PAGINA.md` (contrato visual do site), `03-SPEC-IMAGENS.md` (contrato das imagens), `04-PESQUISA-PAGINA-VENDAS.md` (estratégia), `05-BANCO-DE-COPY.md` (repositório de headlines/dores/CTAs). **Toda alteração na página de vendas/marketing passa por esses docs** (propor no doc → Mestre aprova → aplicar em `site/`; proibido editar texto direto no HTML). Ver `docs/marketing/00-LEIA-ME.md`.
- `docs/operacional/` — vivos: `HISTORICO-VERSOES.md`, **`PROTOCOLO-DE-TESTES.md` (testes práticos/QA — só abrir quando o Mestre pedir testes)**, **`PROTOCOLO-DE-LIMPEZA.md` (arquivar docs antigos — só abrir quando o Mestre pedir limpeza)**. **Plano vivo: `PLAN.md` (raiz)** · estado: `HANDOFF.md` (raiz) · `CONTRIBUTING.md` (raiz). Índice geral: `docs/README.md`.
- `docs/` — apoio/referência (não-contrato) e `docs/operacional/` (vivos). Material antigo em `_descarte/`.
- `openspec/` — fluxo OpenSpec (propose → apply → archive).

## Continuidade — protocolos de sessão

### Início de sessão (gatilho: "continuar")
Ler **apenas** este `CLAUDE.md` (automático) + **`docs/_canonico/02-CONTEXTO-FLOWNC.md`** + `HANDOFF.md`. Resumir em ≤3 linhas (onde parou + próximo passo) e executar. **Não varrer o projeto**; só abrir outros arquivos se a tarefa exigir. (Objetivo: economizar tokens — todo o contexto está no doc consolidado.)

### Página de vendas / marketing (gatilho: "página de vendas", "site", "copy", "marketing", "landing")
Ler **apenas** `docs/marketing/00-LEIA-ME.md` + o contrato relevante (`01-COPY-PAGINA.md` para texto · `02-DS-PAGINA.md` para visual · `03-SPEC-IMAGENS.md` para imagem). Fluxo: propor no contrato → aprovação do Mestre → aplicar em `site/` (desktop E mobile) → changelog. Plano de execução vivo: `docs/PLANEJAMENTO/PLANO-EXECUCAO-PAGINA-VENDAS.md`.

### Testes práticos / QA (gatilho: "fazer os testes", "testar o app", "rodar o QA")
**Só então** abrir **`docs/operacional/PROTOCOLO-DE-TESTES.md`** (fora desse pedido, não ler — economia de contexto). Esse doc diz o que já foi testado, como rodar de forma otimizada (1 comando), o que evitar e o histórico. Resumo: rodar `flownc/.venv/Scripts/python.exe flownc/tests/qa_agent_test.py`, ler `flownc/tests/_qa_findings.json` + `screenshots/`, reportar em lista simples sem jargão e **só corrigir bug após aprovação do Mestre**.

### Limpeza / arquivamento (gatilho: "limpar o projeto", "limpeza de arquivos", "arquivar documentos antigos", "organizar a documentação")
**Só então** abrir **`docs/operacional/PROTOCOLO-DE-LIMPEZA.md`** (fora desse pedido, não ler). Resumo: varrer docs candidatos a obsoletos, **propor a lista com motivos e esperar aprovação**, e só então **mover** (nunca apagar) para `_arquivo/AAAA-MM-DD/` com `git mv` + `MANIFESTO.md`. Lista de protegidos (canônicos, guias vivos, código) é sagrada.

### Revisão/refinamento de plano (gatilho: "revisar/refinar o plano do item N", "rodar o protocolo de revisão no item N")
**Só então** abrir **`docs/operacional/PROTOCOLO-DE-REVISAO-DE-PLANO.md`** (fora desse pedido, não ler). Ele diz exatamente o que ler (só os *Arquivos-chave* do item, ≤6 leituras), as 5 ações de impacto, o template de saída e o que descartar. Resultado: o `ITEM-0N-*.md` reescrito completo e salvo, sem relatório nem feedback — o Mestre abre e confere. Token mínimo, retorno máximo.

### Análise, implementação e verificação de melhorias (gatilho: "analisar e implementar as melhorias...", "executar o protocolo de melhorias de UX...", "diagnóstico e execução de melhorias...")
**Só então** abrir **`docs/operacional/PROTOCOLO-DE-MELHORIAS.md`** (fora desse pedido, não ler). Resumo: ciclo completo ordenado de diagnóstico arquitetural, planejamento por mapa de dependências, implementação pelo fluxo DS ➔ Contrato ➔ Bridge ➔ Core e verificação contínua (automatizada/manual).

### Revisão visual pós-implementação (gatilho: "rodar a revisão visual", "revisar a fidelidade visual" — e **sugerir sempre ao fim de implementações com componente visual**)
**Só então** abrir **`docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md`** (fora desse pedido, não ler). Resumo: inspeção lado a lado app↔contrato `01` só nas áreas tocadas; checklists de layout/tokens/interatividade; homologação = ruff+mypy+pytest verdes + comparação validada; reportar em lista simples e **só corrigir divergência após aprovação do Mestre**. Implementação visual não está "pronta" sem esta revisão — o agente deve sugerir a execução ao concluir.

### Atualizar/gerar o .exe (gatilho: "atualizar o exe", "gerar o exe", "buildar", "empacotar")
**Só então** abrir **`docs/operacional/PROTOCOLO-DE-BUILD-EXE.md`** (fora desse pedido, não ler). Regra de ouro: local **único** de entrega = `flownc/dist/FlowNC/` (proibido `dist/` na raiz, `dist-onefile/` ou cópias soltas). Porteiro obrigatório antes do build: `flownc/.venv/Scripts/python.exe tools/verificar_projeto.py` (bloqueia duplicata de `dist`, contrato não-commitado e HTML embutido desatualizado). Build só a partir de código commitado; conferir HTML embutido pós-build; entregar só o caminho único. Essa mesma verificação é a **camada de organização** a cada ciclo de alterações (planos concluídos ganham `Remover até:` e vão para `docs/_arquivo/`).

### Fim de sessão (gatilho: "fim de sessão" ou "encerrar sessão")
1. Atualizar `HANDOFF.md` (≤20 linhas: feito / onde parou / próximo passo).
2. **Consolidar** em `docs/_canonico/02-CONTEXTO-FLOWNC.md` o que mudou de duradouro (decisões, padrões, aprendizados, o-que-não-fazer) — enxuto, sem duplicar.
3. Registrar lição em `LESSONS.md` se houver erro/correção relevante.
4. Atualizar `MEMORY.md` se mudou o estado macro.
5. `git add` + `commit` (sem push, salvo pedido).
6. Rodar `flownc/.venv/Scripts/python.exe tools/verificar_projeto.py` e reportar os avisos — inclusive o radar de **.exe desatualizado** (se acusar, sugerir build+publicação ao Mestre na hora, sem esperar ele lembrar).
7. Confirmar em 2–3 linhas o que foi salvo.

## Regras de Entrega de Arquivos / Interação
- **Localização de Arquivos:** Sempre que o usuário pedir um documento, imagem ou qualquer arquivo, forneça o **caminho absoluto e local exato** formatado obrigatoriamente dentro de um bloco de código (code block: ```). Isso garante que a interface exiba o botão de "Copiar" automático ao lado do texto. Explique que os links `file://` abrem apenas abas internas no chat e não o Windows Explorer diretamente, sendo o caminho no bloco de código a forma ideal para copiar e colar no Explorer do Windows.


