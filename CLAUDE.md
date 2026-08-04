# CLAUDE.md — FlowNC

**Editor CNC** desktop Windows (categoria oficial de mercado), especializado em **edição em lote** de G-code (diferencial competitivo — nunca a categoria; ver `docs/_canonico/08-DECISOES.md` `#16`). Objetivo atual: **finalizar o FlowNC para lançamento** (app já funcional — 4 telas, Conferir→Publicar real). Falta padronizar cartões/ações, logo no rail, sincronizar mockup↔app e atualizar docs.

**LER PRIMEIRO:** `docs/_canonico/02-CONTEXTO-FLOWNC.md` (fonte de verdade única) + `HANDOFF.md` (estado atual) + `PLAN.md` (plano vivo, raiz).

## Stack
- Python 3.11+, PySide6 (GUI) + CLI. Código em `flownc/`.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe`.
- Verificação: pytest + mypy + ruff, sempre verdes (venv `flownc/.venv`, PySide6 6.11.1).

## Structure
- `flownc/ui/` — a UI real é o HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` carregado via QWebEngine. Corrigir a UI = editar esse HTML. Shell: `web_shell.py`; ponte: `web_bridge.py` (`FlowNCBridge`, `@Slot`). UI Qt antiga (`main_window.py` + `screens/`) é fallback (`FLOWNC_WEB_UI=0`), em remoção no Gate 7.
- `flownc/core/` — lógica estável (`inplace_save.py`, matcher).
- `docs/_canonico/` — contratos protegidos (não mudar sem autorização): `01-PAINEL-CONTRATO-VISUAL.html` (contrato visual), `02-CONTEXTO-FLOWNC.md` (fonte de verdade), `03-DESIGN-SYSTEM.html`/`04`/`05`, `06-PRD`, `07-ARQUITETURA`, `08-DECISOES`, `09-GUIA-INTERACOES`.
- `docs/marketing/` — contratos de vendas/site (`01-COPY-PAGINA.md` = todo texto no ar, `02-DS`, `03-SPEC-IMAGENS`, `04-PESQUISA`, `05-BANCO-DE-COPY`).
- `docs/operacional/` — docs vivos (protocolos, histórico). `openspec/` — fluxo OpenSpec.
- Material antigo vive em `_descarte/` e não se consulta.

## Conventions
- **Fidelidade visual (inegociável):** todo código de UI deve ser fiel ao contrato `01-PAINEL-CONTRATO-VISUAL.html` e ao Design System `03`/`04`. Divergência em layout, espaço, cor, tipografia, componente, estado ou comportamento é defeito a corrigir — não variação aceitável. Proibido "port aproximado".
- **Mockup primeiro:** toda mudança de UI nasce no mockup `01`; só depois vai ao app. Divergência = dívida de sincronia.
- **Anti-histórico:** o que fazer está SOMENTE em `HANDOFF.md` + `PLAN.md` + `docs/PLANEJAMENTO/`. Proibido reconstruir tarefas do histórico do git ou de mockups/planos fora de `docs/_canonico/`. Em dúvida, perguntar ao Mestre — nunca inventar item de commit antigo.
- v4 é o único alvo; material anterior está superado.
- **Versão sobe a cada commit que afeta o app (regra vinculante):** toda alteração commitada que toque `flownc/` ou o contrato visual `01-PAINEL-CONTRATO-VISUAL.html` deve subir a versão **+1 no patch** (ex.: `4.0.1-beta` → `4.0.2-beta`). Fonte única do valor = `flownc/core/beta_guard.py` (`VERSION`); o resto do app e os testes leem daí. Commit de doc/marketing puro não bumpa. O porteiro `tools/verificar_projeto.py` **bloqueia o build** se a versão não subiu. Nunca ignorar.
- **Categoria oficial = "Editor CNC" (decisão vinculante 12/07/2026, `08-DECISOES.md` `#16`).** "Edição em lote" é diferencial/feature, **nunca** a categoria. Proibido descrever o produto como "editor em lote" / "editor de G-code em lote" / "Editor CNC em lote" em qualquer texto voltado ao cliente (copy, meta, tagline, pitch). Menção a "edição em lote" como feature/benefício é permitida.
- **Achou erro factual → varra os irmãos:** ao corrigir um dado/rótulo errado (cidade, número, caminho, nome), procurar as mesmas ocorrências no repo inteiro (`grep`) antes de dar por resolvido — nunca só o arquivo óbvio.
- **Abordagem disponível ≠ regra:** ao documentar algo que o Mestre não quer normatizar, usar linguagem de contexto ("pode", "está disponível"), nunca de obrigação ("deve", "toda X parte de").

## Workflow — protocolos de sessão
Cada gatilho abre **só** o doc indicado (fora disso, não ler — economia de contexto). Fluxo padrão: propor → Mestre aprova → aplicar → registrar.

**Entrega interativa (regra permanente):** ao concluir cada etapa/objetivo, atualizar `_sessao/entrega.html` (só o JSON `entrega-data`; modelo canônico `docs/_canonico/11-ENTREGA-INTERATIVA.html` v2 — blocos tipados) e avisar o Mestre para dar F5, entregando o `file:///...` em bloco de código. Decisões com 2+ perguntas vão no bloco `decisoes` (controles clicáveis + "Copiar respostas"), nunca "digite sim/não" no chat. Regra completa: `AGENTS.md` §Regras de Entrega.

| Gatilho | Abrir | Resumo |
|---|---|---|
| `continuar` | `02-CONTEXTO-FLOWNC.md` + `HANDOFF.md` | resumir ≤3 linhas (onde parou + próximo) e executar; não varrer o projeto |
| `descoberta` / `refatoração do painel` / `responder o agente` | `docs/operacional/BRIEFING-DESCOBERTA-ISOLADA.md` | entra no meio da entrevista de descoberta do painel sem o Mestre reexplicar nada; ensina o relay pelo `DIALOGO.md` e a regra de zero vazamento |
| página de vendas / site / copy / marketing | `docs/marketing/00-LEIA-ME.md` + contrato relevante | texto só muda via contrato → aprovação → aplicar em `docs/site/index.html` (`mobile.html` é só redirect) |
| criar/reformar página de vendas estruturalmente (blueprint seção a seção) | `docs/operacional/protocolo_pagina_vendas_flownc/PROTOCOLO.md` | ficha do produto pré-preenchida, branches fixos, 2 gates do Mestre (blueprint → contratos 🔶 → HTML) |
| criar roteiro de vídeo / animação / demo / tutorial | `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md` | Fase 0 (perguntas) obrigatória → ler contrato/DS → roteiro fiel ao real → validar → entregar |
| fazer os testes / testar o app / QA | `docs/operacional/PROTOCOLO-DE-TESTES.md` | rodar 1 comando; reportar em lista simples; só corrigir bug após aprovação |
| limpar / arquivar docs | `docs/operacional/PROTOCOLO-DE-LIMPEZA.md` | propor lista com motivos → aprovar → `git mv` para `_arquivo/` (nunca apagar) |
| revisar/refinar/criticar um plano (item N ou plano de construção) | `docs/operacional/PROTOCOLO-DE-REVISAO-DE-PLANO.md` | 2 modos: A = plano de código (`ITEM-0N-*.md`) · B = plano de construção (mockup/doc, ancorado no doc de decisões); ≤6 leituras, edita dentro do próprio plano, sem relatório |
| implementar melhorias / UX | `docs/operacional/PROTOCOLO-DE-MELHORIAS.md` | ciclo DS → Contrato → Bridge → Core + verificação |
| está travando/lento / otimizar desempenho / reduzir CPU | `docs/operacional/PROTOCOLO-DE-DESEMPENHO.md` | diagnosticar caminho quente → críticas com evidência → corrigir em loops → benchmark antes/depois até a meta |
| revisão visual (sugerir sempre pós-UI) | `docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md` | app↔contrato só nas áreas tocadas; homologa com ruff+mypy+pytest verdes |
| atualizar/gerar o exe / buildar | `docs/operacional/PROTOCOLO-DE-BUILD-EXE.md` | entrega única = `flownc/dist/FlowNC/`; porteiro `tools/verificar_projeto.py` antes |
| abrir arquivo/entrega no navegador ou abrir pasta no Explorer | `docs/operacional/PROTOCOLO-DE-ABERTURA-DE-ENTREGA.md` | seguir os comandos exatos do protocolo (não "simular" abertura) |

### Fim de sessão (gatilho: "fim de sessão" / "encerrar sessão")
0. Atualizar `_sessao/entrega.html` com a entrega final da sessão; depois movê-la para `docs/entregas_realizadas/AAAA-MM-DD-nome-da-tarefa.html` e resetar `_sessao/` (LEIA-ME + entrega zerada do canônico `11`).
1. Atualizar `HANDOFF.md` (≤20 linhas: feito / onde parou / próximo).
2. Consolidar o duradouro em `docs/_canonico/02-CONTEXTO-FLOWNC.md` (enxuto, sem duplicar).
3. Registrar lição em `LESSONS.md` se houver; atualizar `MEMORY.md` se mudou o estado macro.
4. `git add` + `commit` (sem push, salvo pedido).
5. Rodar `flownc/.venv/Scripts/python.exe tools/verificar_projeto.py` e reportar avisos — inclusive o radar de .exe desatualizado (se acusar, sugerir build na hora).

## Referências
- Preferências pessoais do Mestre (comunicação, entrega de arquivos): `CLAUDE.local.md`.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- For codebase questions, first run `graphify query "<question>"` when graphify-out/graph.json exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, rebuild with `graphify . --code-only` (AST local, sem chave de API, custo zero). **Nunca usar `graphify update .`** — ele ignora o `.graphifyignore` e polui o grafo com `_arquivo/` e `docs/site/` (2.687 nós viram 8.211 e o `graph.html` para de gerar). Se acontecer: apagar `graphify-out/` e refazer o build completo.
- O grafo cobre **só o código** (157 arquivos). Os contratos em `docs/_canonico/` e `docs/marketing/` **não** estão no grafo — continuam sendo lidos direto, como sempre (incluí-los exigiria chave de API paga).
