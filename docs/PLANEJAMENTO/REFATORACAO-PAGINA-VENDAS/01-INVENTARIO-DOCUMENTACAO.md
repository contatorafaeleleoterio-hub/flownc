# Inventário da documentação de vendas — 2026-07-06

Levantamento de TODO o material relacionado à página de vendas. Classificação proposta — **nada foi movido**; a execução (arquivar/fundir) é a etapa 1 do plano `00`, com aprovação do Mestre.

## A) Contratos canônicos (`docs/marketing/`) — MANTER (base da nova frente)

| Doc | Situação para a refatoração |
|---|---|
| `00-LEIA-ME.md` | Válido — regras da pasta continuam valendo. |
| `01-COPY-PAGINA.md` ★ | Válido como **contrato do que está NO AR hoje**; será substituído gradualmente pela nova copy (etapa 6+) via fluxo propor→aprovar. |
| `02-DS-PAGINA.md` + `02-DS-PAGINA.html` | Válidos — contrato visual do site (IBM Plex, `--brand-blue #2E6BE6`, `--cta-orange #E85D04`); a etapa 11 parte deles. |
| `03-SPEC-IMAGENS.md` | Válido — fichas de imagem reaproveitáveis na etapa 11. |
| `04-PESQUISA-PAGINA-VENDAS.md` | Válido — **estratégia-mãe** e origem das 3 versões A/B/C (§8); base das etapas 2 e 7. |
| `05-BANCO-DE-COPY v2.md` | Válido — celeiro para a etapa 5. |

## B) Duplicados / superados em `docs/marketing/` — propor ARQUIVAR (etapa 1)

| Doc | Motivo |
|---|---|
| `05-BANCO-DE-COPY v1.md` | Duplicata superada pela v2 (manter só a mais recente). |
| `PAGINA-ATUAL.md` | Retrato da página v1, superada pela v2 publicada — histórico. |
| `REESCRITA-SELETIVA.md` · `copy-versions-log.md` · `RESPOSTAS-CRITICAS.md` | Documentos de trabalho do ciclo de copy v1/v2 encerrado; a estratégia será refeita do zero (etapa 6). |
| `SESSION-HANDOFF-IMAGES.md` | Handoff temporário de sessão de imagens — utilidade encerrada. |
| `Refinamento de pesquisa Gemini.md` · `FlowNC_Gemini Guia de Monetização e Vendas.md` · `Páginas de Venda gpt deep-research-report (1).md` | Pesquisas brutas de apoio já absorvidas pela `04-PESQUISA` — referência histórica (conferir absorção antes de arquivar). |

## C) A REVISAR na etapa 1 (dúvida — preservar até decisão)

| Doc | Questão |
|---|---|
| `AUDITORIA-360.md` | Pode alimentar a etapa 2 (critérios não atendidos) — avaliar antes de arquivar. |
| `CONTEXTO-ESTRATEGICO.md` · `VOZ-E-ESTRUTURA.md` · `PROTOCOLO-REVISAO-COPY.md` | Podem virar insumo das etapas 3 e 6 — avaliar aproveitamento ou fusão na nova estratégia. |
| `REQUISITOS-SETOR.md` · `ESTUDO-ANATOMIA-MAQUINAS.md` | Conhecimento de domínio (setor CNC) — provável manter como referência das etapas 3–5. |
| `06-BRIEF-CRIACAO-IMAGENS.md` · `07-PIPELINE-AGENTES-IMAGENS-GEMINI.md` | Processo de produção de imagens — provável manter para a etapa 11. |
| `Dossiê sobreOtimização para Motores Generativos (GEO), AI SEO e LLMO.md` | Duplicado de `docs/PLANEJAMENTO/PLANO-Otimização para Motores Generativos.md`? Conferir e manter só um. |

## D) Planos de execução relacionados (fora de `docs/marketing/`)

| Doc | Situação |
|---|---|
| `docs/PLANEJAMENTO/PLANO-EXECUCAO-PAGINA-VENDAS.md` | **Superado por esta frente** (decisão de 03/07 "versão C híbrida única" foi o que gerou 1 página só — contrariado pela decisão nova de 3 versões). Propor cabeçalho SUPERADO → arquivar na etapa 1. |
| `docs/PLANEJAMENTO/REDESIGN-GERAL/PLANO-02-PAGINA-VENDAS-V2.md` | Executado (v2 publicada 06/07) — permanece como histórico do Redesign Geral; marcar como concluído/superado por esta frente na etapa 1. |
| `PLANO-BETA-TESTADORES.md` · `PLANO-PAINEL-ADMIN.md` · `PLANO-CAPTURA-EMAIL.md` | **Vigentes** — beta, leads D1 e painel admin continuam valendo; a nova página deve respeitá-los. |
| `docs/PLANEJAMENTO/PLANO-Otimização para Motores Generativos.md` | Referência GEO/SEO — insumo da etapa 6/13. |
| `_arquivo/2026-07-06/PLANO-MELHORIAS-PAGINA-VENDAS.md` | Já arquivado (absorvido pelo P2). |

## E) O site em si (`site/`) — NÃO TOCAR nesta frente até a etapa 13

`index.html`/`mobile.html` (v2 no ar, capturando leads), `v2/` (sandbox da build anterior), `functions/api/lead.js` (D1), `privacidade.html`, `termos.html`, `wrangler.toml`.
