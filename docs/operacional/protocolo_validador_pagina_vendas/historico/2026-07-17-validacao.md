# VALIDAÇÃO — docs/site/_refino/lp-v4/index.html — 2026-07-17
Checklist: v1 · Rodada: #1 · Anterior: baseline (primeira rodada da LP v4)

## 1. Contexto da alteração
- **Mudança:** — (baseline; página nova em refino, ainda não no ar)
- **Motivo:** Primeira validação da LP v4 depois do refino 6/6 + ritmo de faixas.
- **Hipótese:** — (sem rodada anterior comparável para esta página-alvo)
- **Critérios-alvo:** —

> A página no ar hoje é a Parte D (`docs/site/index.html`), que é uma **página-alvo
> diferente** — por isso não há comparação item a item nesta rodada. A comparação da
> LP v4 começa na próxima rodada dela.

## 2. Métricas objetivas (dados brutos)
| Métrica | Valor | Unidade | Fonte/método | Tolerância |
|---|---|---|---|---|
| LCP (mediana de 3) | 1,1 | s | Playwright, viewport 390, arquivo local **sem throttle de rede** | ±5% |
| Palavras do H1 | 10 | un | HTML | 0 |
| CTAs visíveis (desktop 1366) | 5 | un | render (header, hero, demo, form, sticky) | 0 |
| CTAs visíveis (mobile 390) | 4 | un | render (CTA desktop-only fica oculto) | 0 |
| Campos do formulário (visíveis) | 1 | un | HTML (e-mail; honeypot `site_url` oculto) | 0 |
| Depoimentos | 0 | un | HTML | 0 |
| Seções de conteúdo | 9 | un | HTML (`<section>`, fora o footer) | 0 |
| Overflow horizontal (mobile 390) | 0 | px | `scrollWidth == clientWidth` (390) | 0 |
| Body font-size | 16 | px | CSS computado | 0 |
| H1 font-size (desktop / mobile) | 60 / 52 | px | CSS computado | 0 |

**Ressalva de medição:** LCP medido em `file://` local, sem throttle — o valor real
com rede será maior. A página é leve (código ~52 KB + hero @1x 44 KB + teaser 267 KB;
vídeo principal `preload=none`), então a folga para o limite de 2,5 s é grande, mas
**A4 deve ser remedido com Lighthouse/rede real ao promover para produção**.
**Lighthouse (Performance/Accessibility) NÃO foi rodado nesta rodada** — ver H3.

## 3. Avaliações qualificadas
| Item | Nota | Justificativa (evidência) | Hipótese de correção |
|---|---|---|---|
| A2 | 4/4 | Eyebrow diz o quê+pra quem ("Editor CNC · Pra quem edita programa CNC no bloco de notas"), H1 o benefício ("Corrija 30 programas de uma vez"), subtítulo o como — 3 respostas na dobra | — |
| B3 | 4/4 | Linguagem do ofício (plano de processo, magazine, T por T, G54/G55). Sem jargão de marketing/dev | — |
| E2 | 3/5 | Segurança ("confira antes de salvar") e instalação/SmartScreen respondidas **no corpo**; **compatibilidade só no FAQ**, não no corpo | Responder compatibilidade no corpo (bloco Problema ou Recursos) |
| F2 | 1,5/3 | Seção **Beta** acumula 3 papéis: termos da licença + roadmap ("vem mais por aí") + convite de feedback | Isolar roadmap/feedback ou enxugar a seção |

**Insumos congelados (1ª vez) — 3 objeções canônicas do público (E2):**
fonte = ficha do produto `protocolo_pagina_vendas_flownc/ref/flownc.md` (6 objeções;
as 3 principais de adoção):
1. **Compatibilidade** — "funciona com a minha máquina/controle/dialeto?"
2. **Medo de corromper** — "vou perder/estragar o programa?"
3. **Instalação/SmartScreen** — "é complicado? o Windows vai bloquear?"

## 4. Score consolidado
**Score final: 88,0/100** (checklist v1) — faixa **≥ 85: padrão de página validada.**
Score bruto: 80,5/100.
Por categoria: A 100% · B 100% · C 100% · D 12,5% · E 85,7% · F 85% · G 100% · H 75%

**Itens reprovados / parciais (do peso maior ao menor):**
- **E2** (×2) — 3/5 — compatibilidade não respondida no corpo (só FAQ).
- **D1** (×1) — 0/5 — nenhum depoimento (página anônima, sem beta-testers reais).
- **D2** (×1) — 0/4 — sem números reais de uso (30 é do cenário, não métrica agregada).
- **D3** (×1) — 0/3 — sem logos/selos/avaliações/mídia.
- **D4** (×1) — 2/4 — vídeo demo e SmartScreen ainda são **placeholders** (VIDEO-01 / SMART-02 pendentes).
- **F2** (×1) — 1,5/3 — seção Beta com múltiplos trabalhos.
- **H3** (×1) — 0/2 — Lighthouse **não rodado** (gap de medição, não fail confirmado).

## 5. Comparação com a rodada anterior
Baseline — sem comparação (primeira rodada desta página-alvo).
- Veredito da hipótese anterior: —
- Regressões: nenhuma (sem rodada anterior comparável).
- Crônicos: —

## 6. Observações
- **Leitura honesta do 88:** a nota é alta porque as categorias de maior peso
  (Proposta ×3, Dobra ×2, Ansiedade ×2, Fricção ×2) estão fortes. A **Prova** (peso ×1)
  está quase zerada (12,5%) — real e esperado num beta sem usuários; ela pesa pouco na
  fórmula, então **não derruba o score, mas é a fraqueza nº 1** e não deve ser lida como
  "resolvida".
- **Dois reprovados de D e o H3 são gaps que já têm dono** nas pendências da LP v4
  (VIDEO-01, SMART-02) e no passo de QA de produção (Lighthouse). Não são defeitos novos.
- **Correção de maior alavancagem** (peso ×2, custo baixo, só copy): responder a
  **compatibilidade no corpo** (E2 → 5/5) — subiria o score sem mexer em prova.
- O validador **aponta, não corrige.** Qualquer mudança de texto passa pelo contrato
  `docs/marketing/01-COPY-PAGINA.md` e pela aprovação do Mestre.
