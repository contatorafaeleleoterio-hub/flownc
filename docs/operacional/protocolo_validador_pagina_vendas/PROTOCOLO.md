# PROTOCOLO — VALIDADOR DE PÁGINA DE VENDAS (score de controle)

> **Versão do checklist:** v1 (heurístico — limiares por boa prática).
> Vira **v2 (calibrado)** quando a lista de referências for processada (seção 7).
>
> **Pasta:** `docs/operacional/protocolo_validador_pagina_vendas/` — este `PROTOCOLO.md`,
> o `LEIA-ME.md` (índice + passo a passo), o `REFERENCIAS-PAGINAS-VALIDADAS.md`
> (lista viva de links) e `historico/` (relatórios de cada rodada).
>
> **Quando ler/usar este documento:** SÓ quando o Mestre pedir para *validar a página
> de vendas / rodar o validador / dar a nota da página*. Fora disso, **não abrir**
> (economia de contexto).

Este protocolo transforma a avaliação da página de vendas em uma **pontuação de
controle (0–100)**: o agente percorre o checklist pontuável abaixo, soma os pontos
e entrega o score + a lista do que falhou. Rodar sempre nas versões novas da página
permite comparar notas e impedir regressão.

Base dos critérios: frameworks validados de conversão (MECLABS, LIFT/WiderFunnel,
GoodUI, checklists CXL, Cialdini, Lighthouse). Critério sem base não entra.

---

## 1. Resumo em 1 minuto (o que o agente faz)

1. Abrir a página-alvo (padrão: `docs/site/index.html`; ou a URL/arquivo que o Mestre indicar).
2. Percorrer o checklist da seção 3, item por item, marcando a pontuação de cada um.
3. Calcular o score por categoria e o **score final ponderado** (seção 4).
4. Reportar no template da seção 5: nota + só os itens que falharam, em linguagem simples.
5. **Não corrigir nada** — o validador aponta, o Mestre decide. Correção só após aprovação.

---

## 2. Como avaliar cada item

- **Item binário (✔/✘):** cumpre = pontos cheios; não cumpre = 0.
- **Item parcial:** cumpre pela metade (ex.: depoimento sem foto) = metade dos pontos.
- **Item qualitativo** (marcado com 🔎): julgar pela rubrica escrita no próprio item —
  sempre a mesma rubrica, para a nota ser comparável entre versões.
- Avaliar **desktop e mobile** (mobile = maioria do tráfego); item que passa no
  desktop e falha no mobile = metade dos pontos.
- Em dúvida entre duas notas, dar a **menor** (validador rígido > validador bonzinho).

---

## 3. Checklist pontuável (100 pontos brutos)

### A. Primeira dobra — 16 pts
| # | Critério | Pts |
|---|---|---|
| A1 | H1 promete **benefício/resultado** (não nome do produto, não recurso) | 4 |
| A2 | 🔎 Teste dos 5 segundos: dá pra entender **o que é, pra quem e por quê** só com a primeira dobra | 4 |
| A3 | CTA visível **sem rolar** | 4 |
| A4 | Carregamento rápido: LCP < 2,5 s (medir com Lighthouse) | 4 |

### B. Proposta de valor e clareza — 14 pts
| # | Critério | Pts |
|---|---|---|
| B1 | Promessa **específica** (número, prazo ou resultado concreto) em vez de genérica | 5 |
| B2 | Diferencial explícito frente à alternativa (concorrente ou "continuar como está") | 5 |
| B3 | 🔎 Linguagem do cliente, sem jargão interno; termo técnico só quando o público usa | 4 |

### C. CTA — 14 pts
| # | Critério | Pts |
|---|---|---|
| C1 | **Um objetivo único** na página (sem CTAs concorrentes de destinos diferentes) | 5 |
| C2 | Botão com verbo de ação específico (não "Enviar"/"Saiba mais") | 3 |
| C3 | CTA se repete ao longo da página (após os blocos de prova e de oferta, no mínimo) | 3 |
| C4 | Botão com cor de ação exclusiva e contraste forte (nenhum outro elemento compete) | 3 |

### D. Prova — 16 pts
| # | Critério | Pts |
|---|---|---|
| D1 | Depoimentos com **nome + contexto** (foto ou empresa/máquina); anônimo = metade | 5 |
| D2 | Números concretos (usuários, programas editados, tempo economizado…) | 4 |
| D3 | Sinais de terceiros: logos, selos, avaliações, mídia | 3 |
| D4 | Demonstração real do produto (vídeo/animação/screenshot legítimo, não ilustração genérica) | 4 |

### E. Redução de ansiedade — 14 pts
| # | Critério | Pts |
|---|---|---|
| E1 | Garantia/segurança **encostada no CTA** (não escondida no rodapé) | 4 |
| E2 | 🔎 As 3 objeções principais do público são respondidas no corpo da página | 5 |
| E3 | FAQ cobre as objeções restantes | 2 |
| E4 | Confiança técnica quando aplicável (ex.: guia do aviso SmartScreen no download) | 3 |

### F. Estrutura narrativa — 10 pts
| # | Critério | Pts |
|---|---|---|
| F1 | Arco completo: problema → solução → prova → oferta → CTA (PAS/AIDA) | 5 |
| F2 | 🔎 Cada seção tem **um único trabalho**; nenhuma seção "duas ideias" | 3 |
| F3 | A página termina em CTA (última coisa vista = ação), não em rodapé morto | 2 |

### G. Fricção e distração — 8 pts
| # | Critério | Pts |
|---|---|---|
| G1 | Formulário pede o mínimo (lead: até 2 campos; cada campo extra sem justificativa = −1) | 3 |
| G2 | Sem menu de navegação completo / links de fuga que tiram o visitante do funil | 3 |
| G3 | Nada compete com o CTA (pop-up agressivo, banner, animação que rouba atenção) | 2 |

### H. Legibilidade e técnica — 8 pts
| # | Critério | Pts |
|---|---|---|
| H1 | Corpo ≥ 16 px; linha de 50–75 caracteres; hierarquia H1 > H2 > corpo clara | 3 |
| H2 | Mobile impecável: sem scroll lateral, alvos de toque ≥ 44 px, dobra mobile funciona | 3 |
| H3 | Lighthouse: Performance ≥ 90 e Accessibility ≥ 90 | 2 |

---

## 4. Cálculo do score

1. **Score bruto** = soma dos pontos (máx. 100).
2. **Score por categoria** = pontos obtidos ÷ pontos possíveis da categoria (em %).
3. **Score final ponderado** — pesos derivados da fórmula MECLABS
   (C = 4m + 3v + 2(i−f) − 2a; clareza pesa mais, fricção e ansiedade em seguida):

| Categoria | Peso |
|---|---|
| B. Proposta de valor | ×3 |
| A. Primeira dobra | ×2 |
| E. Ansiedade | ×2 |
| G. Fricção | ×2 |
| C. CTA · D. Prova · F. Narrativa · H. Técnica | ×1 |

   `Score final = Σ(score% da categoria × peso) ÷ Σ(pesos)` → resultado 0–100.

4. **Régua de leitura:**
   - **≥ 85** — padrão de página validada; publicar/manter.
   - **70–84** — boa, com gaps; corrigir os itens ×3 e ×2 que falharam.
   - **50–69** — abaixo do padrão; não publicar sem revisão.
   - **< 50** — reprovada; voltar ao blueprint.

---

## 5. Template de relatório (entregar ao Mestre)

```
VALIDADOR DE PÁGINA DE VENDAS — [página] — [data]
Score final: NN/100  (anterior: NN — se houver rodada anterior)

Por categoria: A NN% · B NN% · C NN% · D NN% · E NN% · F NN% · G NN% · H NN%

Itens reprovados (do mais pesado ao mais leve):
1. [B1] descrição curta do problema, em linguagem simples
2. [E1] ...

Itens parciais:
- [D1] ...
```

Sem jargão, sem colar o checklist inteiro — só nota + o que falhou. Guardar o
relatório de cada rodada em `docs/site/_refino/` (histórico das notas = controle
de regressão).

---

## 6. Regras

- O validador **não substitui** o contrato de copy (`docs/marketing/01-COPY-PAGINA.md`)
  nem o protocolo de página de vendas — é camada de QA por cima. Texto continua
  mudando SÓ via contrato.
- O validador **aponta, não manda**: decisão já aprovada pelo Mestre prevalece;
  o relatório registra a divergência e segue.
- Nunca corrigir a página na mesma rodada da validação — validar e corrigir são
  etapas separadas, com aprovação entre elas.
- Pontos e pesos deste checklist só mudam via calibração (seção 7) ou ordem do
  Mestre — nunca "no olho" durante uma rodada.

---

## 7. Calibração e revisão dos indicadores (lista viva)

A régua deste validador não é fixa: ela **melhora conforme a lista de referências
cresce**. A fonte é `REFERENCIAS-PAGINAS-VALIDADAS.md` (na mesma pasta), que o Mestre
vai alimentando com novos links de páginas de alta conversão ao longo do tempo.

### 7.1 Como calibrar (transformar a lista em faixas reais)
Para cada página da lista, extrair as métricas objetivas — palavras do H1, tipo de
H1, posição e nº de repetições do CTA, nº e formato de depoimentos, nº de seções e
ordem, presença de vídeo/preço/garantia, campos de formulário, LCP. Com o conjunto,
tirar **mediana + faixa comum (percentil 10–90)** de cada métrica e **substituir os
limiares fixos do checklist (seção 3) pelas faixas reais**. O critério deixa de ser
"boa prática" e passa a ser "N% das páginas validadas fazem assim". A extração das
métricas contáveis pode ser script (baixa HTML + screenshot); a parte qualitativa
(🔎) fica como nota por rubrica.

### 7.2 Gatilho de revisão (quando refazer a calibração)
Revisar os indicadores, pesos e limiares **sempre que ocorrer o primeiro dos dois**:
- a lista de referências ganhar **+10 links** desde a última calibração, **ou**
- passarem **90 dias** desde a última revisão.

Ao revisar: recalcular as faixas com a lista atual, ajustar pontos/pesos se um padrão
mudou, **subir a versão do checklist** (v2 → v3…) no topo deste arquivo e anotar no
`LEIA-ME.md` a data, o nº de páginas da amostra e o que mudou. Score antigo só é
comparável a score novo dentro da mesma versão do checklist — ao subir de versão,
registrar isso nos relatórios de `historico/`.

### 7.3 Estado atual
Checklist em **v1 (heurístico)**. A lista de referências está sendo montada; a
primeira calibração (→ v2) acontece quando ela atingir massa suficiente (≥ 30 páginas,
conforme meta da pesquisa Deep Research).
