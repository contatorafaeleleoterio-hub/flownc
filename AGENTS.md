# AGENTS.md — FlowNC

## Stack
- App desktop Windows. Python 3.11+, PySide6 (GUI) + CLI. Código em `flownc/`.
- Build: PyInstaller (`flownc/FlowNC.spec`) → `flownc/dist/FlowNC/FlowNC.exe`.
- Verificação: pytest (verde, zero regressões — usar o venv `flownc/.venv` com PySide6 6.11.1), mypy, ruff.

## Objetivo atual
**Finalizar o FlowNC para lançamento.** O app já é funcional (4 telas, Conferir→Publicar real, incluindo Renomear programa no disco). Falta: padronizar cartões/ações, logo no rail, sincronizar mockup↔app e atualizar a documentação. Plano: `PLAN.md` (raiz). **Contexto central (LER PRIMEIRO): `docs/_canonico/02-CONTEXTO-FLOWNC.md`** — fonte de verdade única. Contrato visual: **`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`**. Estado entre sessões: `HANDOFF.md`. Detalhe de telas/fluxos: `docs/_canonico/09-GUIA-INTERACOES.md`.

> **Regra de versão:** o v4 é o único alvo. Material antigo está em `_descarte/` e não se menciona mais (ver memória `arquivar-obsoleto-versao-antiga`).

> **Regra de posicionamento (vinculante, 12/07/2026 — `08-DECISOES.md` `#16`):** a categoria oficial do produto é **"Editor CNC"**. "Edição em lote" é **diferencial/feature, nunca a categoria**. Proibido chamar o produto de "editor em lote" / "editor de G-code em lote" / "Editor CNC em lote" em texto voltado ao cliente. Fonte: `docs/pesquisas/2026-07-12-PESQUISA-CATEGORIA-MERCADO.md`.

> **Regra de processo — MOCKUP PRIMEIRO:** o mockup `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` é o **contrato** de design. Toda alteração de interface nasce **primeiro no mockup**; só depois vai ao app (`flownc/`). Divergência = dívida de sincronia a quitar.

## Estrutura
- `flownc/ui/` — interface. **A UI real é o HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` carregado no app via QWebEngine; corrigir/mudar a UI = editar esse HTML.** Shell: `web_shell.py` (carrega o HTML em `QWebEngineView`); ponte: `web_bridge.py` (`FlowNCBridge`, métodos `@Slot` que ligam os cliques à lógica Python). A UI Qt antiga (`main_window.py` + `screens/` + `components/`) é **fallback** (`FLOWNC_WEB_UI=0`), em remoção no Gate 7. Contrato da ponte: `docs/_canonico/07-ARQUITETURA.md`.
- `flownc/core/` — lógica estável (`inplace_save.py`, matcher, etc.).
- `docs/_canonico/` — **contratos protegidos** (não mudar sem autorização), numerados por importância: **`01-PAINEL-CONTRATO-VISUAL.html` ★ contrato visual**, **`02-CONTEXTO-FLOWNC.md` ★ fonte de verdade única**, `03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` + `05-MAPA-ELEMENTOS.md`, `06-PRD.md`, `07-ARQUITETURA.md`, `08-DECISOES.md`, `09-GUIA-INTERACOES.md`. Ver `docs/_canonico/00-LEIA-ME.md`.
- `docs/operacional/` — vivos: `HISTORICO-VERSOES.md`, `PROTOCOLO-DE-TESTES.md`, `PROTOCOLO-DE-LIMPEZA.md`, `PROTOCOLO-DE-REVISAO-DE-PLANO.md`, `PROTOCOLO-BUILD-EXE.md`. **Plano vivo: `PLAN.md` (raiz)** · estado: `HANDOFF.md` (raiz) · `CONTRIBUTING.md` (raiz). Índice geral: `docs/README.md`.
- `docs/` — apoio/referência (não-contrato) e `docs/operacional/` (vivos). Material antigo em `_descarte/`.
- `openspec/` — fluxo OpenSpec (propose → apply → archive).

## Continuidade — protocolos de sessão

### Início de sessão (gatilho: "continuar" ou nova tarefa)
1. Ler **apenas** este `AGENTS.md` (automático) + **`docs/_canonico/02-CONTEXTO-FLOWNC.md`** + `HANDOFF.md`. Resumir em ≤3 linhas (onde parou + próximo passo) e executar. **Não varrer o projeto**; só abrir outros arquivos se a tarefa exigir.
2. **Mesa de Trabalho (`_sessao/`):** Toda nova mudança, refatoração, planejamento ou rascunho de arquivo canônico deve nascer isolado dentro da pasta `_sessao/`. Nunca crie arquivos soltos ou temporários na raiz do projeto.

### Fim de sessão (gatilho: "fim de sessão" ou "encerrar sessão")
1. **Limpeza da Mesa e Arquivamento da Entrega:**
   - Mova/promova os arquivos aprovados de `_sessao/` para os destinos definitivos (`flownc/`, `site/`, `docs/`).
   - Mova o arquivo interativo `_sessao/entrega.html` para `docs/entregas_realizadas/YYYY-MM-DD-nome-da-tarefa.html` (histórico permanente).
   - Resete a pasta `_sessao/` para o estado limpo (`LEIA-ME-SESSAO.md` + `entrega.html` modelo zerado).
2. Atualizar `HANDOFF.md` (≤20 linhas: feito / onde parou / próximo passo).
3. **Consolidar** em `docs/_canonico/02-CONTEXTO-FLOWNC.md` o que mudou de duradouro (decisões, padrões, aprendizados, o-que-não-fazer) — enxuto, sem duplicar.
4. Registrar lição em `LESSONS.md` se houver erro/correção relevante.
5. Atualizar `MEMORY.md` se mudou o estado macro.
6. `git add` + `commit` (sem push, salvo pedido).
7. Confirmar em 2–3 linhas o que foi salvo.

## Regras de Entrega de Arquivos / Interação Canônica (`entrega.html`) — modelo v2
- **Entrega Interativa Obrigatória:** Todas as vezes que qualquer agente (Gemini, Claude, Codex) concluir uma atividade, etapa ou objetivo, ele DEVE atualizar o arquivo **`_sessao/entrega.html`** (com base no modelo canônico `docs/_canonico/11-ENTREGA-INTERATIVA.html`, **v2** — tokens do DS, temas claro/escuro, blocos tipados).
- **Economia Máxima de Tokens (Injeção via JSON):** O agente NUNCA deve recriar o HTML/CSS da página de entrega. Deve editar EXCLUSIVAMENTE o bloco `<script id="entrega-data" type="application/json">`. No v2 o JSON é uma lista de **blocos tipados** (`"blocos": [{tipo, ...}]`); o schema completo está documentado em comentário no topo do próprio canônico `11`. Payload no formato v1 antigo (`resumo_execucao`/`arquivos`/...) continua renderizando (conversão automática).
- **Bloco certo para cada tipo de output (obrigatório):**
  | Output da sessão | Bloco |
  |---|---|
  | O que foi feito (texto) | `resumo` |
  | Pergunta/decisão ao Mestre | `decisoes` (controles clicáveis: `sim_nao`=toggle · `escolha`=botões segmentados · `grau`=slider · `multi`=checkboxes) |
  | Números/indicadores/scores | `metricas` (stat tiles; campo `gauge` p/ 0–100) |
  | Plano de execução/progresso | `plano` (índice numerado da regra global, com estados feita/atual/pendente) |
  | Imagem/design/visual | `comparacao` (antes/depois ou imagem única + legenda) |
  | Trecho de código/config/diff | `codigo` |
  | Arquivos criados/alterados | `arquivos` (caminho absoluto + botões) |
  | Comandos de teste | `comandos_qa` |
  | Handoff | `proximos_passos` |
- **Decisões SEMPRE pelo painel:** quando houver 2+ decisões pendentes do Mestre, o agente monta um bloco `decisoes` (com `recomendado` marcado quando existir) em vez de pedir "digite sim ou não" no chat. O Mestre responde clicando e usa o botão **"Copiar respostas"** do painel — o texto copiado (`D1: sim · D2: A · ...`) é colado no chat e o agente aplica. Decisão única e trivial pode continuar no chat.
- **Formato de Envio no Chat:** Sempre termine a resposta do chat avisando o Mestre para atualizar (F5) a aba de entrega e forneça o link no formato de bloco de código para cópia/clique imediato:
  ```text
  file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/_sessao/entrega.html
  ```
- **Localização de Arquivos Avulsos:** Se o usuário pedir um arquivo específico ou comando, forneça sempre o caminho Windows absoluto exato (`c:\Users\USUARIO\...`) dentro de um bloco de código (```) com botão de copiar. Explique que o protocolo `flownc-cmd://` (instalável via `scripts/instalar_protocolo_entrega.ps1`) permite abrir pastas e o Bloco de Notas com 1 clique direto no navegador.
- **Componentes visuais novos:** o painel usa componentes ainda fora do DS (slider, stat tile, gauge, comparador, cartão de decisão) — catalogados como candidatos 🔶 em `docs/operacional/NOTAS-DS-ENTREGA.md`. Não inventar variações novas sem registrar lá.


