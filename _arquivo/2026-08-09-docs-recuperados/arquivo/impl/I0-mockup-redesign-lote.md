# I0 - Redesenhar as telas no prototipo visual

> ⚠️ HISTÓRICO — refere-se a um modelo anterior. Contrato atual: `mockups/FlowNC_painel_final_aprovado.html` (refinado aprovado 24/06/2026). Não usar como base.

**Status:** ⏳ Aguarda execucao (`/opsx:apply`)
**Grupo:** Pre-requisito - bloqueador de tudo
**Change OpenSpec:** `openspec/changes/mockup-redesign-lote/`

---

## O que e

Redesenhar o prototipo visual, o rascunho HTML que o Mestre aprova antes de qualquer codigo, com todas as mudancas planejadas. Inclui a tela de Lote completamente reformulada, a nova tela Verificar e ajustes nas demais telas.

## O que vai mudar no prototipo

- Menu lateral vira gaveta (abre e fecha, some quando fechado)
- 5a tela "Verificar" aparece no menu
- Tela de Lote: layout em 2 colunas, compositor com 4 abas, lista de programas com selecao por caixinha
- Topo fica so com a logo (remove botao extra)
- Passos do fluxo visiveis (3 etapas: Configurar -> Selecionar -> Revisar e executar)
- Botao "Executar" no rodape com contador de escopo

## O que NAO muda aqui

Nenhum codigo do app Python. So o arquivo HTML do prototipo.

## Quando esta pronto

Mestre abre o arquivo HTML, navega pelas 5 telas e diz "aprovado" - esse e o GATE que libera todas as implementacoes I1-I8.

## Referencias

- Proposta detalhada: `docs/PROPOSTA-REDESIGN-LOTE.md`
- Arquivo a editar: `mockups/painel_nova_proposta.html`
- Change completa: `openspec/changes/mockup-redesign-lote/proposal.md`
