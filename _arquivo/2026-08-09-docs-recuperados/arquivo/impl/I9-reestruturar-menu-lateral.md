# I9 — Reestruturar o menu lateral

> Atividade de execução. Decisões e detalhe de comportamento: `docs/GUIA-INTERACOES.md` §3.
> **Status:** 🔒 Aguarda GATE (mockup primeiro — nasce no `mockups/FlowNC_painel_final_aprovado.html`, depois vai ao app).
> **Origem:** decisão do Mestre em 2026-06-17 (modelo de menu agrupado trazido por ele — só a *ideia* de estrutura; **paleta v4 mantida**, azul=marca / laranja #E85D04=ação/seleção).

## O quê
Trocar o menu de 5 itens soltos por um **menu agrupado em seções** (títulos cinza), renomear telas e mover itens que não fazem sentido como navegação para dentro do Editor em Série.

## Estrutura-alvo
```
Dashboard                       (tela inicial — "Em breve" com conteúdo a montar)

EDIÇÃO
  • Edição em Série             (antigo "Lote")
  • Editor 2D                   (antigo "Editor")
  • Verificador em Lote         (antigo "Verificar")

FERRAMENTAS
  • Calc. Massa                 ("Em breve")
  • Calc. Trig.                 ("Em breve")
  • Calculadora de Parâmetros   ("Em breve")
  • Conversão de Arquivo        ("Em breve")
  • Tabelas → flyout: Rosca · Alargador · Tolerâncias ISO · Pastilhas ISO · Dureza  (cada uma "Em breve")

REFERÊNCIA
  • Biblioteca de Código ISO    (referência G/M — "Em breve" até semear conteúdo)
```

## Mudanças principais
1. **Renomes:** Lote → Edição em Série; Editor → Editor 2D; Verificar → Verificador em Lote; Códigos → (vira biblioteca interna); biblioteca de referência nova = "Biblioteca de Código ISO".
2. **Saem do menu** e viram acesso dentro do **Editor em Série**:
   - **Códigos de edição** — botão rápido, bem visível (biblioteca de reuso que alimenta o autocomplete).
   - **Histórico** — link/ícone discreto, sem destaque.
3. **Duas bibliotecas independentes:** Códigos de edição (reuso) × Biblioteca de Código ISO (referência). Ver Guia §7 e §7.1.
4. **Itens novos** (calculadoras, conversão, tabelas, dashboard, biblioteca ISO) entram como **telas-stub "Em breve"** — só reservam o lugar.
5. **Tabelas** abre como **flyout/submenu** (não navega sozinho).
6. Seções com **título em cinza**; item ativo com **barra laranja** à esquerda; gaveta **fecha sozinha** ao navegar; slide 200 ms ease-out.

## Critério de conclusão
- Mockup `painel_final_aprovado.html` reflete o novo menu agrupado e os renomes.
- App (`flownc/ui/components/rail.py` + `main_window.py`) com os grupos, renomes, telas-stub e os acessos internos (Códigos de edição / Histórico) no Editor em Série.
- Atalhos atualizados (Ctrl+1 Edição em Série, Ctrl+2 Editor 2D, Ctrl+3 Verificador em Lote, Ctrl+0 Dashboard).

## Escopo / nota
Vai **além** da change `mockup-redesign-lote` (que cobre só o painel do Lote). Tratar como atividade própria; quando for executar, abrir change OpenSpec dedicada (sugestão de nome: `reestruturar-menu-lateral`).
