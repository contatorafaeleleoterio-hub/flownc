# Handoff — FlowNC — 2026-07-26b (MVP encerrado · 4.0 vira oficial · beta sem parede)

Status: CONCLUÍDO. Branch `preview-melhorias`, 4 commits, **sem push**. Versão **4.0.5-beta**.

Decisões do Mestre nesta sessão:
- **MVP Explorer parado de vez.** O 4.0 é o sistema oficial; o Explorer será amadurecido dentro dele.
- **Monetização fora do ar** até o lançamento oficial. Sem preço, plano ou teto de uso.
- **Nenhuma data em texto do usuário** (opção A) — prazo vira promessa; se atrasar, quebra confiança à toa.
- **Ainda não há nenhum usuário** — por isso os ajustes são preventivos, sem risco.

Feito:
- `51a0549` — **a expiração não fecha mais o app.** `beta_guard.BLOQUEIA_AO_EXPIRAR = False`; `main.py` só bloqueia se religada. Banner e modal Sobre sem data. 275 testes verdes; ruff e mypy limpos.
- `0569c2b` — site, **Termos de Uso** e e-mail de boas-vindas sem data. O §6 dos Termos afirmava que o app "deixará de funcionar" — era falso desde a 4.0.5.
- `a7542da` — 5 agentes viram 2: `designer-fluxo` (reescrito para refinar o Explorer dentro do 4.0) e `auditor-cetico` (generalizado). Os 3 órfãos foram apagados.
- `01-COPY-PAGINA.md` — **ressync de estado:** a LP v4 (Parte E) está no ar desde ~20/07 e o contrato ainda a chamava de "proposta 🔶". Cabeçalho reescrito com tabela das 3 partes; regra de data endurecida (proibida em qualquer superfície, inclusive Termos); conflito nº 2 do GATE 2 marcado como resolvido.
- Regra de comunicação gravada em `~/.claude/CLAUDE.md` §Comunicação: resposta primeiro, teto ~15 linhas, 1 pergunta por resposta, sempre com opção recomendada, tabela de qual formato usar.

Onde parou: nenhuma frente em execução. Tudo commitado e consistente.
Próximo passo: rodar o agente `designer-fluxo` para a proposta de refino do Explorer no 4.0 (entrega em `docs/PLANEJAMENTO/PROPOSTA-FLUXO-EXPLORER-4.0.md`). Ele lê ~6.700 linhas de mockup — começar com sessão fresca.
Blockers: nenhum para o código. **Porteiro acusa 1 erro bloqueante de BUILD:** "HTML embutido DESATUALIZADO (contrato=4721, embutido=4717)". Causa: o `.exe` é de **15/07** (11 dias), com o contrato antigo e o `beta_guard` **que ainda bloqueia** compilado dentro. Não foi mascarado de propósito — copiar só o HTML por cima deixaria o build mentindo (interface nova dizendo "o app continua abrindo" + código velho fechando o app). **Resolve com rebuild** (`PROTOCOLO-DE-BUILD-EXE.md`); enquanto não houver build, o `.exe` distribuído continua travando em 01/09.
Arquivos tocados: `flownc/core/beta_guard.py`, `flownc/main.py`, `flownc/tests/test_beta_guard.py`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, `docs/marketing/01-COPY-PAGINA.md`, `docs/site/{index,termos}.html`, `docs/site/functions/api/lead.js`, `.claude/agents/*`, `HANDOFF.md`, `LESSONS.md`.
Retomar com: "continuar"
