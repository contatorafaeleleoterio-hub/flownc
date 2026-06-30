# ITEM 02 — Bug de seleção + auditoria de estado

**Status:** pendente · **Tipo:** bugfix · **Prioridade:** 2 · **Depende de:** —

## Sintoma relatado
Ao **desmarcar** um programa, a interface continua indicando que ele está **sendo editado**.

## Objetivo
Corrigir esse bug e auditar todo o fluxo de **seleção / edição em lote / feedback visual** atrás de outras inconsistências de estado.

## Hipóteses / onde olhar
- `selectProgram` (`web_bridge.py`) só mexe em `selectedProgramIds`; os **chips de edição** (`p["chips"]`) vêm de `_rebuild_derived` e ligam-se às edições por **escopo de programa**, não à seleção. Desmarcar a seleção **não remove** a edição já criada para aquele programa → ele segue com chip "editado". Definir a regra correta: desmarcar deve (a) só tirar da próxima execução, ou (b) também remover edições daquele programa? **Decidir com o Mestre.**
- Conferir `removeProgramEdit` / `removeEdit` x estado visual.
- Conferir no JS: `renderFiles`, marcação (checkbox), `sel-count`, e se o chip persiste após desmarcar.

## Escopo / tarefas
- [ ] Reproduzir o bug e mapear o caminho exato (JS + bridge).
- [ ] Definir a semântica correta de "selecionado" x "editado" (decisão de produto).
- [ ] Corrigir e cobrir com teste.
- [ ] Varrer outros estados inconsistentes (seleção mestre, contadores, summary).

## Critério de conclusão
Desmarcar reflete o estado certo na hora; sem chips/indicadores fantasmas; teste de regressão cobrindo o caso.
