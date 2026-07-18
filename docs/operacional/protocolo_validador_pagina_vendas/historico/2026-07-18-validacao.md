# VALIDAÇÃO — docs/site/_refino/lp-v4/index.html — 2026-07-18
Checklist: v1 · Rodada: #2 · Anterior: 2026-07-17 (rodada #1, mesma página)

## 1. Contexto da alteração
- **Mudança:** linha de compatibilidade no **corpo** (seção "Como funciona", abaixo do H2):
  *"Se o programa abre no bloco de notas, o FlowNC edita — G-code padrão ISO, de Fanuc a Siemens."*
- **Motivo:** E2 reprovado (3/5) na rodada #1 — a objeção de compatibilidade só vivia no
  FAQ (sanfona, no fim da página), fora do corpo.
- **Hipótese:** trazer compatibilidade pro corpo sobe **E2 de 3/5 → 5/5** e o score ~+2.
- **Critérios-alvo:** E2.

## 2. Métricas objetivas (dados brutos)
| Métrica | Valor | Unidade | Fonte/método | Tolerância |
|---|---|---|---|---|
| LCP (mediana de 3) | 1,1 | s | Playwright, viewport 390, arquivo local sem throttle | ±5% |
| Palavras do H1 | 10 | un | HTML | 0 |
| CTAs visíveis (desktop) | 5 | un | render | 0 |
| Campos do formulário (visíveis) | 1 | un | HTML | 0 |
| Depoimentos | 0 | un | HTML | 0 |
| Seções de conteúdo | 9 | un | HTML | 0 |
| Overflow horizontal (mobile 390) | 0 | px | scrollWidth==clientWidth | 0 |

Só a copy mudou (1 linha de apoio) — métricas estruturais estáveis vs rodada #1.

## 3. Avaliações qualificadas
| Item | Nota | Justificativa (evidência) | Hipótese de correção |
|---|---|---|---|
| A2 | 4/4 | dobra responde o quê/pra quem/por quê | — |
| B3 | 4/4 | linguagem do ofício, sem jargão de marketing/dev | — |
| **E2** | **5/5** | **as 3 objeções canônicas agora no corpo:** segurança ("confira antes de salvar"), instalação/SmartScreen (seção própria) e **compatibilidade (linha nova em Como funciona)** | — |
| F2 | 1,5/3 | seção Beta ainda acumula licença + roadmap + convite de feedback | isolar roadmap/feedback |

Objeções canônicas E2 (congeladas na rodada #1): 1) compatibilidade · 2) medo de corromper · 3) instalação/SmartScreen.

## 4. Score consolidado
**Score final: 90,2/100** (checklist v1) — faixa **≥ 85: padrão de página validada.**
Score bruto: 82,5/100.
Por categoria: A 100% · B 100% · C 100% · **E 100%** · F 85% · G 100% · D 12,5% · H 75%

**Itens reprovados / parciais (peso maior → menor):**
- **D1/D2/D3** (×1) — Prova segue zerada (sem depoimento/número real/selo) — depende de beta real.
- **D4** (×1) — 2/4 — vídeo e SmartScreen ainda placeholders (VIDEO-01/SMART-02).
- **F2** (×1) — 1,5/3 — seção Beta com múltiplos trabalhos.
- **H3** (×1) — 0/2 — Lighthouse não rodado (gap de medição).

## 5. Comparação com a rodada anterior (#1, 2026-07-17)
| Critério | Anterior | Atual | Δ | Leitura |
|---|---|---|---|---|
| E2 | 3/5 | 5/5 | **+2** | **ganho** (compatibilidade entrou no corpo) |
| Score final | 88,0 | 90,2 | +2,2 | ganho |

**Veredito da hipótese:** **confirmada** — E2 subiu exatamente de 3 → 5 com a linha nova; nenhum outro item mudou.
**Regressões:** nenhuma.
**Crônicos:** nenhum (só 2 rodadas).

## 6. Observações
- Primeira comparação **LP v4 vs LP v4** (mesma página-alvo, mesmo checklist) — válida.
- **Prova (D) segue a fraqueza nº 1** e não é corrigível por copy: depende de VIDEO-01,
  SMART-02 e dos primeiros depoimentos reais de beta-testers.
- Próximo ganho de copy possível: **F2** (enxugar/separar a seção Beta) — peso ×1, ganho menor.
- Rodada feita no mesmo modelo (Opus) da #1 — comparação dos itens 🔎 sem viés de modelo (§1.1).
