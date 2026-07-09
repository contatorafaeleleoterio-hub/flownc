# Handoff — FlowNC — 2026-07-08 (Sessão 15)

Status: reversão do painel + publicação real do site e do .exe. Aprendizados consolidados.

Feito nesta sessão:
- **Reversão do painel** ao commit `b0eeedd` (frente UX Explorer inteira = 2 arquivos: contrato `01` + `web_bridge.py`). Commit `a0f0128`. Nova UI descartada; plano/histórico preservados.
- **`.exe` rebuildado** (com a UI revertida) e publicado no GitHub Releases `v4.0.1-beta` (asset `FlowNC-Beta-4.0.1.zip` substituído com `--clobber`).
- **Site v2 finalmente NO AR** (desktop + mobile): descoberto que a v2 estava commitada mas nunca publicada; deploy correto = de dentro de `site/`, `--branch master`. Corrigido o botão de download quebrado do desktop (`site/js/script.js` → GitHub Releases). Commit `d0ecb8d`.
- **API de leads religada:** deploy da raiz saía sem Functions/D1 (POST /api/lead=405 → download travado); redeploy de `site/` resolveu (POST=200).
- **Docs:** criado `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md`; completado `PROTOCOLO-DE-BUILD-EXE.md` (falha do PowerShell + comando do Release); atualizado `02-CONTEXTO` §17/§18; 3 memórias novas.
- **Contexto pessoal:** consolidado `C:\Users\USUARIO\Desktop\central_rafael\contexto_rafael.md` (fora do repo) — identidade/forma de trabalho/projetos/objetivos do Mestre; preservada a visão geral da pasta que já existia.

Onde parou: tudo publicado e verificado (site, leads, download). Sem código pendente de commit relevante.
Próximo passo: retomar a prioridade do PLAN — **sessão de Pesquisa e Estratégia de Copy** (etapas 3–6 já feitas; seguir a frente Refatoração da Página de Vendas / auditoria do backlog).
Blockers: nenhum. (Lembrar: `git push` nunca é feito sem pedido.)
Arquivos tocados: `01-PAINEL-CONTRATO-VISUAL.html`, `flownc/ui/web_bridge.py`, `site/js/script.js`, protocolos + contexto + memória.
Retomar com: "continuar"
