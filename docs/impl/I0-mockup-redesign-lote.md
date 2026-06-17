# I0 — Redesenhar as telas no protótipo visual

**Status:** ⏳ Aguarda execução (`/opsx:apply`)
**Grupo:** Pré-requisito — bloqueador de tudo
**Change OpenSpec:** `openspec/changes/mockup-redesign-lote/`

---

## O que é

Redesenhar o protótipo visual (o "rascunho HTML" que o Mestre aprova antes de qualquer código) com todas as mudanças planejadas. Inclui a tela de Lote completamente reformulada, a nova tela Verificar e ajustes nas demais telas.

## O que vai mudar no protótipo

- Menu lateral vira gaveta (abre e fecha, some quando fechado)
- 5ª tela "Verificar" aparece no menu
- Tela de Lote: layout em 2 colunas, compositor com 4 abas, lista de programas com seleção por caixinha
- Topo fica só com a logo (remove botão extra)
- Passos do fluxo visíveis (3 etapas: Configurar → Selecionar → Revisar e executar)
- Botão "Executar" no rodapé com contador de escopo

## O que NÃO muda aqui

Nenhum código do app Python. Só o arquivo HTML do protótipo.

## Quando está pronto

Mestre abre o arquivo HTML, navega pelas 5 telas e diz "aprovado" — esse é o GATE que libera todas as implementações I1–I8.

## Referências

- Proposta detalhada: `docs/PROPOSTA-REDESIGN-LOTE.md`
- Arquivo a editar: `mockups/painel_final_aprovado.html`
- Change completa: `openspec/changes/mockup-redesign-lote/proposal.md`
