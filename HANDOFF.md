# Handoff — FlowNC — 2026-07-28 (Painel de Gestão — verificado online)

Status: verificação rápida, sem alteração de código. Branch `preview-melhorias`.
Feito: confirmado que `https://flownc-painel.pages.dev/` está no ar (tela de login carrega, sem 404/500 — checado via WebFetch e aberto no navegador do Mestre). Login/senha NÃO testados nesta sessão (Mestre perguntou "já está conectado?" mas a sessão foi encerrada antes da resposta).
Onde parou: painel confirmado online; autenticação/uso ainda não verificado.
Próximo passo: se o Mestre quiser, testar o login com a senha entregue no deploy (ver `docs/painel_adm/PLANO-DEPLOY-PAINEL.md` passo 9-11) e confirmar que o dashboard carrega os dados.
Blockers: nenhum.
Retomar com: "continuar"

---

# Handoff — FlowNC — 2026-07-28 (rebuild + publicação 4.0.6-beta)

Status: CONCLUÍDO. Branch `preview-melhorias`, 5 commits, **sem push**. Versão **4.0.6-beta**.

Feito:
- Rebuild do `.exe` que estava travado pelo porteiro: HTML embutido desatualizado (contrato tinha avançado 5 commits desde 15/07).
- **Bug achado no caminho:** o manual Fanuc (`Manual_Programacao_Fanuc_CNC.md`) tinha sido movido pra `docs/PLANEJAMENTO/manuais/` num commit antigo de vídeo/marketing, mas `web_bridge.getFanucManual` e `FlowNC.spec` ainda apontavam pro caminho velho — quebrava a Biblioteca de Consulta (Fanuc) e travava o build. Corrigido nos dois pontos.
- `fef7942` — fix + bump de versão 4.0.5→4.0.6-beta (regra vinculante de commit que toca `flownc/`).
- 276 testes verdes, ruff limpo, mypy limpo (comando correto: `mypy` sem args, usa `files=["core"]` do `pyproject.toml` — passar path explícito quebra a restrição e mostra falso-positivo nos testes sem type hints).
- Build publicado no GitHub Releases (`v4.0.1-beta`, asset `FlowNC-Beta-4.0.1.zip`, ~213,8 MB, `--clobber`). Site já entrega o exe novo — **a expiração de 01/09 não fecha mais o app** (já valia desde 51a0549, agora chega a quem baixa).

Onde parou: nada em execução. Tudo commitado, buildado e publicado.
Próximo passo: rodar o agente `designer-fluxo` para a proposta de refino do Explorer no 4.0 (`docs/PLANEJAMENTO/PROPOSTA-FLUXO-EXPLORER-4.0.md`) — sessão fresca, ele lê ~6.700 linhas de mockup.
Blockers: nenhum.
Arquivos tocados: `flownc/ui/web_bridge.py`, `flownc/FlowNC.spec`, `flownc/core/beta_guard.py`, `flownc/dist/FlowNC/*` (build), `HANDOFF.md`.
Retomar com: "continuar"
