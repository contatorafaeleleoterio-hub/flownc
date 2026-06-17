# Handoff — FlowNC — 2026-06-17 (Sessão: registro do plano Conversor CAD)

Status: FASE 1 (mockup) inalterada — change OpenSpec `mockup-redesign-lote` segue criada e validada (4/4), aguardando "pode seguir" para `/opsx:apply`. Código Python e mockup intocados (GATE). Esta sessão foi só documentação de planejamento futuro.

Feito nesta sessão:
- Criado `docs/planos/PLANO-CONVERSOR-CAD.md`: plano do módulo Conversor CAD (§1–§9 como recebido) + análise de viabilidade no contexto FlowNC (§10) + tabela de decisões D1–D6 (§10.7).
- Decisões fechadas pelo Mestre: **D2** = conversor resolve sozinho, sem depender do time de projeto (produto comercializado); **D3** = escopo v1 mínimo = `.x_t` → `.igs`/`.stp` (compatível Machining Strategist), sem STL/DXF/lote.
- Em aberto p/ planejamento futuro: D1 (distribuição definitiva — EXE portátil é provisório, migrará p/ instalador c/ ambiente embarcado), D4/D5 (motor: FreeCAD grátis vs robusto/pago), D6 (navegação "Ferramentas" — nasce no mockup).

Onde parou: plano registrado e finalizado; nada decidido/implementado além das 2 decisões acima.

Próximo passo: retomar a FASE 1 do Lote — `/opsx:apply` da `mockup-redesign-lote` (construir mockup das 5 telas). O Conversor CAD só quando o Mestre abrir o planejamento dele.

Blockers: nenhum.

Arquivos tocados: `docs/planos/PLANO-CONVERSOR-CAD.md` (novo); `HANDOFF.md`.

Retomar com: "continuar"
