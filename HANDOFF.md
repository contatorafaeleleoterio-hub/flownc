# Handoff — FlowNC — 2026-06-15 (sessão monetização/landing)

Status: Documentos de monetização revisados e plano da landing definido e salvo. App inalterado.

Feito nesta sessão:
- **PEPMLS v2.0** criado (`docs/PEPMLS.md`) — protocolo de monetização/lançamento revisado e completado (12 etapas, técnicas validadas: Merchant of Record, value metric, GBB, MoR×gateway, GTM).
- **`docs/PAGINA-DE-VENDAS.md` reescrita (v2):** corrigida a segurança falsa (tira "backup/restaurar" → prevenção: atômico + dupla SHA-256 + conferência); adiciona "Renomear em lote"; copy/oferta melhoradas. Commit `4f4a55e`.
- **`docs/MONETIZACAO.md`** alinhada (backup → "atômico + dupla SHA-256, sem backup").
- **Plano da landing salvo:** `docs/PLANO-PAGINA-VENDAS.md` (supersede o `PLANO-LANDING-PAGE.md`). Decisões do Mestre: trial→demo navegável + botão "Começar agora" (pagamento→download); Cloudflare Pages grátis (`flownc.pages.dev`); remover formulários.

Onde parou: plano completo escrito e aprovado para salvar; **nada implementado no `site/` ainda**.

Próximo passo: executar o `docs/PLANO-PAGINA-VENDAS.md` (Fases 1–6: corrigir copy do `site/`, demo em `site/demo/`, `/obrigado`, imagens, deploy Cloudflare). Atenção: o `site/` atual ainda tem os erros de "backup/restaurar".

Blockers: nenhum. Decisões futuras: criar Payment Links no Stripe; hospedar instalador (GitHub Releases/R2).

Arquivos tocados: docs/PEPMLS.md, docs/PAGINA-DE-VENDAS.md, docs/MONETIZACAO.md, docs/PLANO-PAGINA-VENDAS.md, HANDOFF.md, LESSONS.md.

Retomar com: "continuar"
