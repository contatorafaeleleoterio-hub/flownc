# Handoff — FlowNC — 2026-06-23 (Sessão: proposta OpenSpec do mockup WSD v2.0)

> ★ PRIORIDADE PRÓXIMA SESSÃO: `/opsx:apply` da change `mockup-painel-wsd-v2` → construir `mockups/FlowNC_painel_final_aprovado.html` seguindo o canônico `docs/_canonico/PAINEL-LOTE-WSD-v2.md` e o design system.

Status: Plano da v2 pronto para execução. Change OpenSpec `mockup-painel-wsd-v2` criada e validada (--strict ✓, 4/4 artefatos).

Feito nesta sessão:
- Diagnóstico: a change `mockup-redesign-lote` é da direção ANTIGA (gaveta/stepper/Compositor+Receita/espelho ao vivo, arquivo `painel_nova_proposta.html`) — superada pela WSD v2.0. Não havia change para a v2.
- Criada change nova `mockup-painel-wsd-v2` com proposal + design + specs (8 requisitos c/ cenários) + tasks (10 grupos), derivada das 24 decisões do canônico. `openspec validate --strict` ok.

Onde parou: artefatos prontos; aguardando ok do Mestre para iniciar a construção do HTML.
Próximo passo: `/opsx:apply mockup-painel-wsd-v2` (tarefa 1.1 — shell base a partir do design-system.html).
Blockers: nenhum. Pendência a decidir no GATE: arquivar/descartar a change obsoleta `mockup-redesign-lote`.
Arquivos tocados: openspec/changes/mockup-painel-wsd-v2/{proposal,design,specs/.../spec,tasks}.md ; HANDOFF.md
Retomar com: "continuar"
