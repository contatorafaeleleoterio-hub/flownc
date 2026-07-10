# Ledger de melhorias — Sistema (app FlowNC)

Registro de cada rodada do refino diário (`docs/operacional/PROTOCOLO-REFINO-DIARIO-SISTEMA.md`).
O agente lê este arquivo ANTES de cada rodada (não repetir, não desfazer) e escreve uma linha DEPOIS.

**Como preencher cada linha:** número · data · melhoria aplicada · item da rubrica que atacou · modo (a=conserto / b=proposta) · arquivos tocados · verificação (porteiro+ruff+mypy+pytest+visual) · resultado (aplicada/revertida/proposta) · commit.

| # | Data | Melhoria | Item da rubrica | Modo | Arquivos | Verificação | Resultado | Commit |
|---|------|----------|-----------------|------|----------|-------------|-----------|--------|
| 0 | 2026-07-10 | Baseline — início do refino diário. Estado do app conforme último HANDOFF/CONTEXTO. Nenhuma melhoria aplicada ainda. | — | — | — | — | baseline | (sem commit) |

---

## Lembretes do protocolo (para cada rodada)
- **1 melhoria por rodada**, maior impacto e menor risco, que ainda não esteja neste ledger.
- **Design System primeiro:** usar peças que já existem; peça nova nasce no `03/04` antes de ir ao app.
- **Verificar sempre:** `verificar_projeto.py` + ruff + mypy + pytest verdes + revisão visual sem regressão.
- **Atualizar docs ao fim:** HANDOFF, `02-CONTEXTO`, LESSONS/PLAN/MEMORY se aplicável, e este ledger.
- **Contrato canônico:** conserto de divergência pode aplicar direto; mudar a intenção de design vira proposta pro Mestre.
- Se o app já estiver conforme e não houver melhoria de alto valor: **declarar "convergiu" e parar.**
