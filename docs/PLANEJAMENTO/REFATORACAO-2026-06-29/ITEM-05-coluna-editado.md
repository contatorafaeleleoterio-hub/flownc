# ITEM 05 — Coluna "Editado" (indicador discreto)

**Status:** pendente · **Tipo:** UI · **Prioridade:** 5 · **Depende de:** noção de "programa editado" (compartilha com 03/04)

## Objetivo
Nova coluna **"Editado"** na lista de programas. Programa que recebeu alteração mostra um indicador **discreto** (✓ ou similar), sem poluir a interface.

## Onde olhar
- DS primeiro: definir o indicador (ícone ✓, cor, tamanho, estado vazio). Provável reuso de token semântico verde do DS.
- Contrato `01`: `renderFiles` (~2075) — montar a coluna no cabeçalho e na linha; ligar ao fato de o programa ter `chips`/edições.
- Bridge: já há `programsWithEdits`; o "editado" por programa deriva de `p["chips"]` não-vazio (ou flag dedicada após publicar — alinhar com ITEM 03).

## Escopo / tarefas
- [ ] DS: componente do indicador "Editado".
- [ ] Contrato: coluna + indicador por linha.
- [ ] Garantir que o reset (03/04) limpa o indicador.
- [ ] Conferir fidelidade visual + teste.

## Critério de conclusão
Programa com edição mostra ✓ discreto na coluna "Editado"; some no reset; sem poluição visual.

## Atenção
Definir se "Editado" = "tem edição planejada" (antes de publicar) ou "foi gravado" (após publicar) ou ambos com estados distintos. **Decidir com o Mestre.**
