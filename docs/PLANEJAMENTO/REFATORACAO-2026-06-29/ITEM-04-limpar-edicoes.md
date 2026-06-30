# ITEM 04 — Botão "Limpar edições"

**Status:** pendente · **Tipo:** UI + comportamento · **Prioridade:** 4 · **Depende de:** ITEM 03 (reuso da função de reset)

## Objetivo
Botão **"Limpar edições"** que faz o reset manual completo:
1. Remove todas as edições.
2. Limpa todos os indicadores visuais.
3. Reseta completamente o estado do painel.
4. Resultado: interface mostra apenas os programas, como recém-adicionados.

## Onde olhar
- Reaproveitar a função de reset criada no ITEM 03.
- Novo `@Slot` na bridge (ex.: `clearEdits`) + botão no contrato.
- Posição/estilo do botão: definir no DS primeiro (provável `.ghost` perto do compositor/resumo). **Confirmar local com o Mestre.**

## Escopo / tarefas
- [ ] DS: definir/confirmar o botão.
- [ ] Contrato `01`: adicionar o botão + handler JS.
- [ ] Bridge: `clearEdits` chamando a função de reset compartilhada.
- [ ] Teste.

## Critério de conclusão
Clicar "Limpar edições" zera edições + indicadores; programas permanecem; sem resíduo de estado.
