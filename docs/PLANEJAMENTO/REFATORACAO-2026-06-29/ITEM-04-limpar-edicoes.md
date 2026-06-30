# ITEM 04 — Botão "Limpar edições"

**Status:** pendente (plano revisado e completo) · **Tipo:** UI + comportamento · **Prioridade:** 4 · **Depende de:** ITEM 03 (`_reset_edits()` extraído)
**Revisado em 2026-06-30** após auditoria de código (`web_bridge.py`: slots 138-377, `publish` 527-564, `_rebuild_derived` 647-700; contrato `01`: `.ghost` 138-140, `resumo-bar` 1363-1382; JS `_applyState` 1625, padrão de chamada de bridge 2145-2156).

## Objetivo
Botão **"Limpar edições"** que dispara o mesmo reset do ITEM 03, mas **manual** (a qualquer momento, sem publicar): zera todas as edições e indicadores derivados (chips por programa, contadores do resumo), deixando o painel como recém-montado. **Os programas importados permanecem.**

## Meta (critério de conclusão)
Clicar "Limpar edições" → `self._edits == []`, `self._edit_seq == 0`, `_state["edits"] == []`, todo `p["chips"] == []`, `_state["summary"] == {programsWithEdits:0, plannedEdits:0, warnings:0}`, `len(_state["programs"])` inalterado. Botão **desabilitado quando não há edição** (`len(self._edits)==0`). Coberto por teste novo; suíte verde (pytest no venv `flownc/.venv`), sem regressão. Fidelidade visual conferida item a item contra contrato `01` + DS `03`.

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **Não reusa nada novo de backend:** chama o `_reset_edits()` já criado no ITEM 03. Item 04 = só a UI + um slot fino. (Se o ITEM 04 for executado antes do 03, criar `_reset_edits()` aqui e o ITEM 03 passa a reusá-lo — a função é a fronteira compartilhada.)
- **Local do botão: footer `resumo-bar`, à esquerda de "Abrir no Verificador"** (estilo `.ghost`, altura 34px). Decidido por boa prática: é onde já vivem as ações do lote e os contadores que ele zera, perto do `#btn-exec`. Reversível — se o Mestre preferir junto ao compositor, é só mover o `<button>`; não muda o backend.
- **Sem confirmação modal.** Ação reversível na prática (basta remontar as edições) e barata; um modal a mais atritaria. O botão fica desabilitado quando não há nada a limpar, evitando clique sem efeito.

## Causa raiz (validada no código)
Não há "bug" — é feature nova. Pré-condições confirmadas:
- ✔ Os indicadores são **derivados** de `self._edits` via `_rebuild_derived()` (647-700), igual ao ITEM 03 → um único `_reset_edits()` apaga tudo; nada paralelo a varrer.
- ✔ Slots seguem padrão fixo: mutam estado, `self.stateChanged.emit(self.getState())`, `return self.getState()` (ex.: 273-274, 301-302) → `clearEdits` espelha isso.
- ✔ JS chama bridge com callback `_applyState` e tem fallback mock que muta o modelo local (`selectProgram` 2145, `removeProgram` 2156) → `clearEdits` segue o mesmo molde, com fallback que esvazia as edições no modelo JS.

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **Backend: slot `clearEdits`** em `web_bridge.py`: `@Slot(result=str)` que chama `self._reset_edits()`, `self.stateChanged.emit(self.getState())`, `return self.getState()`. *Verifica:* teste unitário chamando `clearEdits()` e conferindo a Meta.
Passo 2 — **DS: confirmar o token do botão.** "Limpar edições" usa o componente `.ghost` já existente no DS `03`/`04` — não precisa criar componente novo, só registrar o uso (rótulo + estado disabled). *Verifica:* botão presente no DS sem variante nova.
Passo 3 — **Contrato `01`: adicionar o `<button class="btn ghost" id="btn-clear" onclick="clearEdits()" disabled>** no `resumo-bar` (antes do "Abrir no Verificador", ~linha 1372) + `clearEdits()` em JS: se `bridge.clearEdits`, chamar com `_applyState` e `toast('Edições limpas')`; senão fallback (esvaziar edições do modelo JS e re-render). Habilitar/desabilitar `#btn-clear` no render conforme `summary.plannedEdits>0` (espelha `#btn-exec`). *Verifica:* abrir o app, montar edição → botão habilita; clicar → chips/contadores zeram, programas ficam.
Passo 4 — **Teste de não-regressão** em `flownc/tests/`: "montou edições → clearEdits → estado zerado, programas preservados"; reusar fixtures dos testes de `publish`. Confirmar que o estado disabled inicial não regrediu.

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo não definia estado disabled do botão → resolvido (espelha `#btn-exec`, `plannedEdits>0`).
- Faltava o fallback JS para o modo sem bridge (mock) → Passo 3.
- Plano antigo deixava o local "a confirmar" → decidido (footer), com nota de reversibilidade.

### Suposições
- Presume-se que o ITEM 03 já entregou `_reset_edits()`. Se não, o Passo 1 cria a função (ver Decisões). Sem isso, o slot duplicaria as 3 linhas — aceitável, mas a fronteira é a função única.
- Presume-se que `_applyState` (1625) re-renderiza o footer e reavalia o disabled — confirmar que o render lê `summary.plannedEdits` para `#btn-clear`.

### Riscos (prob × impacto)
- **Botão ativo sem edições (baixa × baixo):** clicar sem efeito; mitigado pelo disabled vinculado a `plannedEdits`.
- **Divergência de fidelidade (média × médio):** usar `.ghost` exato (138-140), não inventar estilo — defeito se divergir do DS.
- **Fallback JS dessincronizado (baixa × médio):** se o mock não zerar tudo que `_rebuild_derived` zera, a demo enganaria; manter o fallback mínimo e marcar como só-demo.

### Pontos cegos
- **Re-render do disabled:** garantir que após `clearEdits` o próprio `#btn-clear` volte a `disabled` (estado zerado → `plannedEdits==0`).
- **Ordem ITEM 03 ↔ 04:** se 04 vier antes, esta é a origem de `_reset_edits()`; documentar para o 03 não recriar.
- **Acessibilidade:** incluir `aria-disabled` coerente com `disabled`, como nos demais botões do footer.

## Mudança central desta revisão
O item deixa de ser "criar reset" e passa a ser **só a casca de UI**: um slot fino sobre o `_reset_edits()` do ITEM 03 + um botão `.ghost` no footer com disabled espelhando o "Executar". Fecha as três indefinições (reuso, local, confirmação) por boa prática, sem inventar backend nem componente novo.

## Processo
UI → segue a cadeia do projeto: **DS (`03`/`04`, só confirmar uso de `.ghost`) → contrato `01` (botão + JS) → app (slot Python + teste)**, conferindo fidelidade item a item.

## Arquivos-chave
- `flownc/ui/web_bridge.py` — `_reset_edits()` (do ITEM 03, reuso); novo slot `clearEdits` (espelhar padrão 273-274/301-302); `getState`/`stateChanged` (138-148).
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `resumo-bar` (1363-1382, inserir `#btn-clear`); `.ghost` (138-140); `_applyState` (1625) e padrão de chamada de bridge (2145-2156); render do disabled de `#btn-exec` (espelhar p/ `#btn-clear`).
- `docs/_canonico/03-DESIGN-SYSTEM.html` (+ `04`) — componente `.ghost` (só confirmar uso/rótulo).
- `flownc/tests/` — teste de clearEdits (espelhar fixtures dos testes de `publish`).
