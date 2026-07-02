# ITEM 02 — Bug de seleção + auditoria de estado

**Status:** pendente (plano revisado e completo) · **Tipo:** bugfix · **Prioridade:** 2 · **Depende de:** —
**Revisado em 2026-06-30** após auditoria de código (`web_bridge.py`, `01-PAINEL-CONTRATO-VISUAL.html`).

## Sintoma relatado
Ao **desmarcar** um programa, a interface continua indicando que ele está **sendo editado** (o chip de edição na linha permanece).

## Objetivo
Definir e implementar a semântica correta de "selecionado" × "editado", eliminar o indicador fantasma e auditar o resto do fluxo de estado (contadores, seleção-mestre, summary) atrás de outras inconsistências.

## Meta (critério de conclusão)
Desmarcar reflete o estado certo na hora, sem chip/indicador fantasma. Teste de regressão novo cobrindo o caso (cria edição → desmarca → verifica chips). Suite pytest verde no venv `flownc/.venv`, zero regressões. mypy/ruff limpos nos arquivos tocados.

## Causa raiz (validada no código)
- ✔ **Seleção e escopo de edição são estruturas independentes.** `selectProgram` (`web_bridge.py:218-227`) só mexe em `selectedProgramIds`; nunca toca em `self._edits`.
- ✔ **O chip "editado" vem do escopo da edição, não da seleção.** `_rebuild_derived` (`web_bridge.py:658-694`) monta `p["chips"]` testando `no_escopo(ed, name)` — o escopo `ed.programas` é congelado **na criação** a partir de `targets` (`web_bridge.py:388-389`, fallback `selectedProgramIds`). Desmarcar depois não altera esse escopo → chip persiste.
- ✔ **No JS os dois campos são separados.** `normalizeProgram` (`01-PAINEL-CONTRATO-VISUAL.html:1660-1671`): `sel` vem de `selectedProgramIds` (controla o checkbox), `chips` vem de `p.chips` (controla o indicador "editado"). Por isso desmarcar limpa o checkbox mas não o chip. Comportamento é **coerente com o modelo de dados** — o "bug" é de semântica de produto, não de sincronização.
- ✎ **Já existe a operação correta de remover edição por programa:** `removeProgramEdit` (`web_bridge.py:407-423`) tira UM programa do escopo de UMA edição e descarta a edição se o escopo esvaziar. É a primitiva a reusar (ver Passo 2-B).

## Decisão de produto (semântica selecionado × editado)
Duas opções coerentes; **executar a recomendada (B) salvo o Mestre dizer A no início do item** (gate único, sem ida-e-volta no meio):

- **(A) Conceitos separados.** Seleção = alvo de NOVAS edições. Desmarcar não remove edição existente; o chip persiste e isso é correto. Remover edição = só pelo ✕ do chip. Custo baixo, mas mantém o que o Mestre percebeu como bug → exige tornar legível ("selecionado" ≠ "editado").
- **(B — RECOMENDADA) Desmarcar cancela a edição daquele programa.** Mais intuitivo p/ usuário não técnico ("desmarquei, logo não edita mais"). Ao desmarcar, aplicar a lógica de `removeProgramEdit` para cada edição cujo escopo contém o programa. Re-selecionar **não** restaura (edição foi descartada) — comportamento previsível e anunciado.

## Plano de execução (ordem: barato/seguro → caro/condicional)
**Passo 1 — Travar a decisão (gate).** Confirmar A ou B com o Mestre na 1ª resposta do item. Default = B. · *verifica:* decisão escrita antes de codar.

**Passo 2 — Implementar a semântica escolhida em `selectProgram`.**
- **2-B (se B):** ao desmarcar (`selected=False`), além de remover de `selectedProgramIds`, varrer `self._edits` removendo o programa do escopo de cada edição (mesma lógica de `removeProgramEdit:413-421`: recompor `programas` sem `program_id`; descartar edição de escopo vazio) e chamar `_rebuild_derived()`. · *verifica:* após desmarcar, `getState()` não traz chip para o programa.
- **2-A (se A):** não mudar a lógica; ajustar só o texto/affordance que sugere "editado=selecionado" (rótulo da coluna / tooltip do chip no contrato `01`). · *verifica:* chip e checkbox visualmente distintos, sem implicar dependência.

**Passo 3 — Teste de regressão (pytest).** Novo teste no diretório de testes da bridge: monta programas, cria edição com escopo, desmarca um programa, assere o estado de `chips` conforme a decisão (B: chip some / edição de escopo vazio descartada; A: chip permanece). · *verifica:* teste novo passa, suite verde.

**Passo 4 — Varredura de estados (auditoria leve, mesmo turno).** Conferir `_recompute_summary` (`web_bridge.py:714-720`: `with_edits`/`planned`/`warnings` contam por `chips`) e o checkbox-mestre (`#chk-all`/`toggleAll`) reagem corretamente após o Passo 2. Corrigir só divergência comprovada por `arquivo:linha`. · *verifica:* contadores batem com os chips visíveis após desmarcar.

**Passo 5 — (Condicional)** Só se a decisão for B e existir caminho que recrie o escopo a partir da seleção (ex.: re-render que repopula `targets`): blindar para não "ressuscitar" a edição ao re-selecionar. Disparar apenas se o Passo 3 expuser regressão.

## Auditoria (dentro do plano)
### Lacunas
- Item original não fixava a semântica (A/B) nem o critério mensurável — resolvido aqui.
- Faltava apontar a primitiva reusável `removeProgramEdit` (`web_bridge.py:407`).
- Faltava teste de regressão nomeado.

### Suposições
- Presume que `_paths` mapeia ids→caminho na hora do desmarque (usado p/ casar `ed.programas` por `Path(p).name`, como em `removeProgramEdit:416`). Validar que o id de programa = nome de arquivo nesse casamento.

### Riscos (prob × impacto)
- **Médio × médio:** opção B perde edição ao desmarcar por engano (sem undo). Mitigar com Passo 5 e/ou confirmar comportamento com o Mestre no gate.
- **Baixo × médio:** mexer em `selectProgram` pode afetar `targets` de criação de edição (`web_bridge.py:388`) → cobrir com teste.

### Pontos cegos
- `stateChanged.emit`/`getState` precisam refletir o novo estado para o JS re-renderizar (não basta mudar `_edits` sem `_rebuild_derived`).
- Seleção-mestre (`toggleAll` no JS) pode reintroduzir ids e, em B, recriar expectativa de edição — verificar no Passo 4.

## Mudança central desta revisão
O item virou de "investigar bug" para "decidir semântica e implementar". A causa não é dessincronização: seleção e escopo de edição são, por design, independentes (`web_bridge.py:218` vs `:658`); o chip persistir é coerente. A revisão fecha a decisão de produto (recomenda B), aponta a primitiva a reusar (`removeProgramEdit`) e define teste + critério mensurável, deixando o item executável sem nova investigação.

## Processo
Bugfix de comportamento na ponte Python (`web_bridge.py`) + ajuste mínimo no contrato `01` apenas se decisão A. Sem novo componente de DS.

## Arquivos-chave
- `flownc/ui/web_bridge.py` — `selectProgram:218`, `createEdit:378-398` (origem do escopo `targets:388`), `removeEdit:401`, `removeProgramEdit:407-423` (primitiva), `_rebuild_derived:647-700` (monta `chips`), `_recompute_summary:714-720`.
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — `normalizeProgram:1660-1671` (`sel` vs `chips`), `renderFiles:2075`, `#chk-all`/`toggleAll`, `#sel-count:1260`.
- Testes da bridge (diretório `flownc/tests/`) — adicionar caso de regressão de desmarque.
