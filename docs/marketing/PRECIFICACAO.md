# PRECIFICACAO.md — Estratégia de Preço e Licenciamento do FlowNC

> **Criado:** 2026-07-09 · **Status:** decisão-base aprovada pelo Mestre (modelo = **assinatura**). Valores em R$ são **propostos/direcionais** — ajustáveis antes do lançamento pago.
> **Fontes:** `docs/marketing/FlowNC_Gemini Guia de Monetização e Vendas.md` (preços de concorrentes verificados nos sites oficiais, jun/2026) + `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` + `04-INSUMOS-COPY.md` (§5 âncoras econômicas).
> **Uso:** referência canônica de preço para a copy (Cenário 2 — licença), para o painel admin e para a página de planos. Copy que citar preço rastreia para este doc.

---

## 1. Estratégia em duas fases (decisão do Mestre)

1. **Fase 1 — Aquisição individual.** Preço **pessoal bem em conta**, pago pelo próprio operador/programador, sem precisar de autorização de ninguém. Objetivo: adoção e boca a boca.
2. **Fase 2 — Licença para empresas (receita principal).** A empresa tem o interesse legítimo (produção, padronização, disponibilizar a ferramenta aos funcionários) e compra **por posto**. É quem sustenta o negócio.

**Modelo de cobrança fixado: ASSINATURA (recorrente).** Vitalícia aparece só como **condição de fundador** (beta). Padrão SaaS B2B, receita previsível.

---

## 2. Âncoras de mercado (concorrentes — verificado jun/2026)

| Concorrente | Preço real | Modelo | Observação |
|---|---|---|---|
| **CIMCO Edit** (líder) | Assinatura US$15/mês–US$999/ano · vitalícia **US$475–3.629** · estudante US$10/mês | Tiers + módulos | Padrão-ouro, caro, Enterprise |
| **NCPlot** | **US$299** único | Perpétua | ~R$1.600 |
| **Predator CNC Editor** | ~US$250/ano ou ~US$575 perpétua · **Light grátis** | Freemium + perpétua | Light = lead-gen |
| **G-Wizard Editor** | **Descontinuado** (era US$99/ano · US$299 vitalício) | — | Público órfão = oportunidade |
| **Notepad++ / genérico** | Grátis | — | 1 arquivo por vez, sem lote |

**Leitura:** todos em **dólar** e caros (US$250–3.600); **nenhum faz edição em lote real** (lacuna central do FlowNC). Isso dá margem para o FlowNC ser **acessível em R$** e ainda assim lucrativo — preço vira argumento de venda, não fraqueza.

> **Cautela (não usar como número firme na copy):** valores de "hora-máquina parada" (R$150–250, GRV 2024) e "fresa quebrada" (R$150–600) são **direcionais/sem fonte BR firme** — servem de reforço, não de fato. Ver `04-INSUMOS-COPY.md §5`.

---

## 3. Tabela de planos proposta (R$ — direcional)

| Plano | Preço proposto | Público | Papel |
|---|---|---|---|
| **🆓 Grátis** | R$ 0 (lote limitado, ex.: até 5 programas/vez) | Curioso / lead | Funil pós-beta; espelha o Predator Light |
| **👤 Pessoal** | **R$ 29/mês** ou **R$ 290/ano** (2 meses grátis) | Operador/programador autônomo | Entrada barata — Fase 1 |
| **🏢 Empresa** | **R$ 49/mês por posto** ou **R$ 490/ano por posto** · pacotes 5+ com desconto (~−20%) | Fábrica / mold shop | Receita principal — Fase 2 |
| **⭐ Fundador (beta)** | Preço travado vitalício (ex.: Pessoal vitalícia R$ 290, ou 1º ano Empresa grátis) | Beta testers atuais | Recompensa + prova social futura |

**Racional de ancoragem:**
- Pessoal ≈ preço de **uma fresa de topo básica** / fração de um dia de máquina parada → "sim" fácil.
- Empresa por posto fica **muito abaixo** de CIMCO/Predator em dólar → argumento direto na copy ("a ferramenta que faz o que os gringos não fazem, por uma fração do preço, em português").
- Vitalícia **fora** da oferta padrão (só fundador) preserva a recorrência.

---

## 4. Pendências que travam o número final (decisão do Mestre)

1. **Valores exatos** dos planos (os R$ acima são ponto de partida).
2. **O que exatamente o fundador ganha** no lançamento (condição de fundador — pendência antiga do `04-INSUMOS §8`).
3. **Limite do tier grátis** pós-beta (nº de programas por lote? nº de máquinas?).
4. **Desconto por volume** para empresas (faixas de postos).
5. Se haverá **teste grátis por tempo** (ex.: 15 dias, como NCPlot) além do tier grátis limitado.

Enquanto não fechados, a copy do Cenário 2 usa placeholders `[R$X]`/`[PLANO]` e vende a **estrutura** (Pessoal barato → Empresa por posto), não o número.

---

## 5. Ligação com a copy

- **Cenário 1 (aquisição/beta):** NÃO falar de preço. Vender alívio + risco zero (grátis, offline, sem cartão).
- **Cenário 2 (monetização/licença):** ancorar no custo de **voltar ao jeito antigo** e no preço dos concorrentes em dólar; Pessoal como entrada, Empresa por posto como padrão da fábrica.

### Changelog
- **2026-07-09 (v1):** doc criado; modelo assinatura aprovado pelo Mestre; valores R$ propostos e pendências listadas.
