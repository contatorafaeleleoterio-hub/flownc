# Handoff

status: em_andamento
frente: plano-ux-explorer-granular
onde_parou: Concluidas etapas H1 (excecao no contexto) e H2 (Referencia Fanuc read-only)
proxima_etapa: I1 (Fechar o contrato do report de bugs)

## Feito nesta sessao
- G1/G2 (sessao anterior desta conversa): migracao do indice de maquinas + stub do seletor removido.
- H1: registrada no `02-CONTEXTO-FLOWNC.md` (§16) a excecao aprovada — Biblioteca de Consulta (§9) sai do "em breve" e entra no v4 como superficie read-only do manual Fanuc.
- H2: nova tela `sc-manual` no contrato `01` ("Referencia Fanuc" no menu lateral, grupo Referencia — substituiu o item soon "Biblioteca ISO"): nav por secoes (`##` do markdown), busca simples (filtra secoes, Enter abre 1a ocorrencia, `<mark>` no corpo), renderizador md minimo (tabelas, code, listas). Bridge: `getFanucManual()` le `docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md` (dev e _MEIPASS); manual adicionado ao `FlowNC.spec` (datas). Separado da biblioteca operacional (library_store) — read-only.
- 1 teste novo de bridge; suite 270 passed, ruff limpo, mypy sem erros novos (baseline 8), `node --check` ok.

## Proximo passo
- Executar I1 (contrato do report de bugs — so documento/spec) — ver `docs/PLANEJAMENTO/PLANO-UNIFICADO-UX-EXPLORER-EXECUCAO-GRANULAR.md`.
- Etapas restantes: I1, I2, J1, J2, K1, Z1 (6 de 28).

Retomar com: "continuar"
