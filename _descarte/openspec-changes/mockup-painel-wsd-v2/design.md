## Context

O painel de Lote do FlowNC passou por refino zona-a-zona com o Mestre em 23/06/2026, resultando na direção **WSD v2.0**, registrada no canônico descritivo `docs/_canonico/PAINEL-LOTE-WSD-v2.md` (24 decisões + guia de interações). A change anterior `mockup-redesign-lote` materializava uma direção diferente (gaveta, stepper, Compositor+Receita, espelho ao vivo) e está obsoleta.

Esta change entrega **apenas o mockup-contrato HTML** — FASE 1, sem código de app. O artefato é estático/simulado (sem backend), mas precisa demonstrar fluxo e todos os estados para validar a direção antes do GATE. Fonte de verdade visual: `docs/_canonico/design-system.html`. O documento canônico e o mockup são **espelhos**: qualquer divergência é dívida a quitar na mesma sessão.

## Goals / Non-Goals

**Goals:**
- Produzir `docs/_canonico/FlowNC_painel_final_aprovado.html` em alta fidelidade, tema claro operacional, consumindo só tokens/componentes do DS.
- Materializar o modelo "foco no programa": editor de lote no topo, chips na linha, fila estática, painel direito de G-code, barra de resumo.
- Demonstrar todos os estados obrigatórios (vazio → relatório final) com dados simulados honestos (`O2500`–`O2503`).
- Permitir aprovação parte-a-parte pelo Mestre e travar o contrato da FASE 2.

**Non-Goals:**
- Nenhum código Python / alteração de `flownc/`.
- Sem espelho ao vivo de pasta, sem watcher, sem persistência real.
- Sem portar a paleta nova para `flownc/theme.py` (dívida da FASE 2).
- Editor completo (tela Editor do menu) fica apenas esqueletado; o foco é o Lote + o Editar rápido (painel direito).

## Decisions

**1. Reutilizar a estrutura de zonas do canônico §2 literalmente.** Menu (esquerda) · Editor de Lote (topo central) · Área de Trabalho (centro-inferior) · Painel direito (recolhido) · Barra de resumo (rodapé). *Por quê:* o layout já foi aprovado; o mockup é espelho, não reinterpretação.

**2. Chips na linha, não lista separada.** Cada edição é chip (ícone + palavra: Substituir/Inserir/Renomear/Remover) na linha do programa; clique expande detalhe inline (`.exprow-expand`) com `.rmchip` + `.rx`; colapso `+N` a partir de 3 chips; conflito = âmbar + alerta. *Alternativa descartada:* a Receita em coluna própria da v1 — abandonada por contrariar o foco no programa.

**3. Fila estática importada.** `[+ Importar]` simula o seletor nativo; a fila só muda por importar/remover. *Alternativa descartada:* espelho ao vivo da pasta (v1) — removido por complexidade e imprevisibilidade.

**4. Editor de Lote = segmented control de 4 abas fixas.** Abas sempre visíveis, só a área de campos troca; botão "Adicionar edição aos arquivos" fixo, desabilitado sem seleção (tooltip). *Por quê:* altura previsível, sem empilhar.

**5. Painel direito = editor individual do G-code.** Desliza da direita (slide-in ~150–200ms, overlay leve), mostra estado real, busca/substituir ocorrência, Salvar grava imediato, fecha sem perder contexto. Realce de sintaxe por família (G azul `--info`, M laranja `--accent`, X/Y/Z verde `--ok`, F/S/T dourado `--warn`, comentário cinza `--tx-3` itálico). *Por quê:* a v2 reserva a direita ao programa individual.

**6. Tudo simulado em HTML/CSS + JS mínimo.** Interações (selecionar, anexar chip, expandir, abrir painel, confirmar/executar, relatório) por JS leve; sem framework. *Por quê:* protótipo navegável e leve, fácil de revisar.

**7. Estados via dados de exemplo honestos.** Contagens da barra de resumo derivam da fila visível; nada decorativo. Os 10 estados obrigatórios demonstráveis no próprio HTML (ou variações comentadas).

## Risks / Trade-offs

- [Divergência mockup ↔ canônico] → ao fim, conferir as 24 decisões (§3) e o guia (§4) do canônico contra o HTML; atualizar o que faltar na mesma sessão.
- [Reaproveitar CSS legado de mockups antigos arrasta paleta velha] → começar do DS (`design-system.html`), não de `painel_nova_proposta.html` nem de mockups descartados.
- [Escopo inflar para virar app] → manter FASE 1: HTML simulado, GATE antes de qualquer código.
- [Confusão com a change antiga `mockup-redesign-lote`] → marcar a antiga como obsoleta e arquivá-la após o GATE.

## Migration Plan

1. Construir o HTML por zonas (menu → editor de lote → área de trabalho → painel direito → rodapé → fluxo Executar/relatório).
2. Apresentar parte-a-parte ao Mestre (regra "pausar a cada finalização").
3. Conferir contra o canônico e o DS; sincronizar doc espelho se algo mudar.
4. GATE: aprovação do Mestre. Sem rollback de código (não há código). Reverter = descartar/editar o HTML.
5. Pós-GATE: arquivar `mockup-redesign-lote`, atualizar `PLAN.md`/`HANDOFF.md`, seguir para a FASE 2.

## Open Questions

- A change antiga `mockup-redesign-lote` deve ser arquivada via `/opsx:archive` ou movida para `_descarte/`? (decidir no GATE).
- O esqueleto das demais telas (Editor completo, Códigos, Histórico, Verificação) entra neste mockup ou em arquivo à parte? Proposta: stubs mínimos no mesmo HTML para travar menu/navegação, detalhamento depois.
