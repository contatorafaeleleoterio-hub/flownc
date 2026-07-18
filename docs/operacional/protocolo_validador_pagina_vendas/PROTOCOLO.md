# PROTOCOLO — VALIDADOR DE PÁGINA DE VENDAS (coleta + score de controle)

> **Versão do checklist:** v1 (heurístico — limiares por boa prática).
> Vira **v2 (calibrado)** quando a lista de referências for processada (seção 7).
> **Estrutura de coleta (seção 2):** estável — só muda por ordem do Mestre; mudança
> nela quebra comparação histórica e deve ser anotada no log do `LEIA-ME.md`.
>
> **Pasta:** `docs/operacional/protocolo_validador_pagina_vendas/` — este `PROTOCOLO.md`,
> o `LEIA-ME.md` (índice + passo a passo), o `REFERENCIAS-PAGINAS-VALIDADAS.md`
> (lista viva de links), o `DASHBOARD.html` (painel visual com histórico e comparação)
> e `historico/` (um documento por rodada de validação).
>
> **Quando ler/usar este documento:** SÓ quando o Mestre pedir para *validar a página
> de vendas / rodar o validador / dar a nota da página*. Fora disso, **não abrir**
> (economia de contexto).

Este protocolo tem **duas camadas com papéis separados**:

1. **Estrutura de coleta (seção 2)** — O QUE se coleta em toda análise, como se
   registra e como se compara. É **fixa e genérica**: qualquer critério futuro se
   encaixa numa das 4 categorias sem redesenhar o protocolo.
2. **Critérios (seções 3–4)** — o checklist pontuável e os pesos. São **versionados
   e trocáveis** pela calibração (seção 7) sem tocar na camada de coleta.

Regra que sustenta o histórico: **registrar o dado bruto, não só a nota.** A nota é
derivada (dado + régua da versão vigente). Se a régua mudar numa calibração, as
rodadas antigas se re-pontuam a partir dos dados brutos — o histórico nunca morre.

Base dos critérios: frameworks validados de conversão (MECLABS, LIFT/WiderFunnel,
GoodUI, checklists CXL, Cialdini, Lighthouse). Critério sem base não entra.

---

## 1. Resumo em 1 minuto (o que o agente faz)

1. Levantar o **contexto da alteração** (§2.3): o que mudou desde a última rodada,
   por quê, e quais critérios deveriam melhorar.
2. Abrir a página-alvo (padrão: `docs/site/index.html`; ou a URL/arquivo que o
   Mestre indicar) — **desktop e mobile**.
3. Coletar as **métricas objetivas** (§2.1) — sempre o valor bruto, com unidade e fonte.
4. Aplicar as **avaliações qualificadas** (§2.2) — nota pela rubrica escrita (§3.1)
   + justificativa com evidência da página.
5. Pontuar o checklist (§3) com o que foi coletado e calcular o score (§4).
6. Comparar com a rodada anterior (§2.4): Δ por critério, regressões, veredito da hipótese.
7. Gerar o **documento da rodada** (§5) em `historico/`, **atualizar o painel**
   `DASHBOARD.html` (§5.1) e reportar o resumo ao Mestre com o caminho do painel.
   **Não corrigir nada** — o validador aponta, o Mestre decide.

---

## 1.1 Modelo por fase (como rodar) — regra vinculante

A rodada se divide em duas fases com sensibilidade **diferente** ao modelo. Rodar nesta
ordem, com **uma pausa no meio pra trocar de modelo**:

**Fase A — Coleta objetiva (modelo pequeno/intermediário).**
Cobre a §2.1 (métricas, contagens, presença/ausência), as capturas desktop+mobile e o
contexto da §2.3. É determinística e scriptável — o resultado não depende da "inteligência"
do modelo, só de **medir de verdade em vez de chutar**. Modelo econômico serve.
Único risco: fabricar número em vez de medir → toda métrica desta fase tem que vir de
instrumento (Lighthouse/Playwright) ou de leitura direta do HTML, nunca "de cabeça".

**⏸ PAUSA — trocar de modelo aqui.** Fim da Fase A, entra o modelo avançado pra Fase B.

**Fase B — Julgamento + fechamento (modelo avançado, FIXO entre rodadas).**
Cobre a §2.2 (itens 🔎: A2, B3, E2, F2 — aplicar a rubrica da §3.1 com evidência), a
pontuação do checklist (§3), o cálculo do score (§4), o documento da rodada (§5), a
atualização do dashboard (§5.1) e o report ao Mestre. Aqui o modelo pesa: pega nuance,
é mais consistente e segue o protocolo sem fabricar. Use o mais capaz disponível
(padrão: **Opus**; **Sonnet** no mínimo).

**Regra de comparabilidade (a mais importante):** o modelo da **Fase B fica fixo entre
rodadas**. Trocar o modelo dos itens de julgamento entre uma rodada e outra faz a nota
"mexer" por causa do modelo, não da página — e contamina a comparação do §2.4. Se um dia
o modelo da Fase B mudar, **re-pontuar a última rodada anterior** com o modelo novo (a
partir do dado bruto e das justificativas que o histórico guarda) antes de comparar.
A Fase A pode trocar de modelo à vontade — é determinística.

---

## 2. Estrutura de coleta (fixa — vale para qualquer versão do checklist)

Toda rodada coleta **as mesmas 4 categorias**. Cada uma define: o que conta, como
coletar (fonte/método), como registrar (formato/escala) e como o dado
**retroalimenta** decisões futuras.

### 2.1 Métricas objetivas (mensuráveis sem julgamento)

**O que conta** — três famílias:
- **Medição técnica**: números de instrumento (LCP, notas Lighthouse, peso da página…).
- **Contagem estrutural**: o que se conta lendo o HTML (nº de CTAs e posições, nº de
  campos de formulário, nº e ordem das seções, palavras do H1, nº e formato dos
  depoimentos…).
- **Presença/ausência**: o elemento existe ou não (garantia junto ao CTA,
  vídeo/demonstração real, FAQ, links de fuga, menu…).

**Coleta (fonte, método):**
- Medição técnica: Lighthouse (ou equivalente) na página renderizada. Métrica que
  varia entre medições (ex.: LCP) = **mediana de 3 medições**, anotando o método.
- Contagem e presença: leitura direta do HTML + conferência visual (screenshot
  desktop e mobile ~390 px). Nunca de memória, nunca por suposição.

**Registro (formato):** tabela no documento da rodada —
`métrica | valor | unidade | fonte/método | tolerância`.
**Tolerância** = variação que ainda conta como "estável" (ruído de medição).
Métrica contínua sem tolerância própria usa **±5%**; contagem e presença têm
tolerância **zero**.

**Retroalimentação:** métrica fora do limiar do critério vigente → o item do
checklist reprova e entra na lista de correção **com o valor medido junto**
(ex.: "LCP 3,4 s — limite 2,5 s"), para a correção ter alvo numérico. Métrica
coletada que nenhum critério usa ainda fica registrada mesmo assim — é
matéria-prima da calibração (§7).

### 2.2 Avaliações qualificadas (julgamento com critério registrado)

**O que conta:** tudo que exige julgamento — clareza, persuasão, coerência
narrativa, adequação da linguagem. No checklist são os itens marcados com 🔎.

**Regra de admissão (inegociável):** avaliação qualificada só existe se tiver
**rubrica escrita** — escala com degraus descritos (o que vale cheio, metade,
zero). Item de julgamento sem rubrica **não pontua**: escreve-se a rubrica primeiro
(em §3.1) e ela congela para as rodadas seguintes. É a rubrica que impede a nota
de variar de sessão para sessão.

**Coleta (fonte, método):** ler a página aplicando a rubrica degrau a degrau. Para
cada nota, registrar **justificativa de 1 linha citando a evidência concreta**
(o trecho, o elemento ou a ausência que puxou a nota). Sem justificativa, a nota
não vale — é ela que permite a uma sessão futura auditar o julgamento.

**Registro (formato):** tabela `item | nota / escala do item | justificativa com
evidência`. Insumo que a rubrica mande definir na primeira rodada (ex.: lista
canônica de objeções do E2) fica **congelado no documento da rodada** e as
seguintes reutilizam — nunca reinventar por sessão.

**Retroalimentação:** nota abaixo do cheio → registrar junto uma **hipótese de
correção** de 1 linha (o que provavelmente resolveria). Essas hipóteses formam a
fila de candidatas para a próxima alteração — que continua passando pelo contrato
de copy e pela aprovação do Mestre (§6).

### 2.3 Contexto da alteração

**O que conta:** o vínculo entre esta rodada e a anterior — sem ele, a variação de
nota não explica nada.
- **O que mudou:** arquivos/seções da página alterados desde a última rodada.
- **Por que mudou:** o pedido ou motivo (decisão do Mestre, correção de item
  reprovado, hipótese de melhoria).
- **Hipótese:** o que se espera que melhore e **em quais critérios**
  (ex.: "novo H1 deve subir A1 e A2").

**Coleta (fonte, método):** `git log` + `git diff` da página-alvo entre a data da
última rodada e agora; motivo/hipótese vêm do pedido registrado (conversa,
`HANDOFF.md`, contrato de copy). Primeira rodada = marcar **baseline**, sem comparação.

**Registro (formato):** bloco fixo no documento da rodada:
`Mudança / Motivo / Hipótese / Critérios-alvo`. Alteração que aparece no diff sem
motivo nem hipótese identificáveis = registrar como **"mudança cega"**.

**Retroalimentação:** a hipótese registrada aqui é o que a §2.4 vai confirmar ou
refutar na rodada seguinte — é assim que o validador aprende o que funciona.
Mudança cega recorrente = avisar o Mestre: mudança sem hipótese não acumula
aprendizado.

### 2.4 Sinais de regressão ou ganho

**O que conta:** a comparação **item a item** com a rodada anterior — nunca só o
score final. Score total subindo pode esconder critério que caiu.

**Regras de detecção:**
1. **Regressão** = critério com pontuação menor que na rodada anterior comparável,
   OU métrica contínua que piorou além da tolerância (§2.1). Regressão é listada
   **sempre**, mesmo com o score total maior.
2. **Ganho** = critério que subiu, ou métrica que melhorou além da tolerância.
3. **Veredito da hipótese** (registrada na §2.3 da rodada anterior):
   **confirmada** (critério-alvo subiu), **refutada** (não subiu) ou
   **inconclusiva** (outra coisa mudou junto e contaminou a leitura).
4. **Crônico** = critério reprovado em 3 rodadas seguidas.
5. **Comparabilidade** = só comparar rodadas da **mesma página-alvo** e da **mesma
   versão do checklist**. Ao subir de versão, re-pontuar a última rodada antiga com
   a régua nova a partir dos dados brutos dela (objetivos recalculam direto;
   qualificados se re-julgam pelas justificativas registradas) e comparar contra
   essa re-pontuação.

**Coleta (fonte, método):** último documento de `historico/` comparável.

**Registro (formato):** tabela **só das diferenças** —
`critério | anterior | atual | Δ | leitura (regressão/ganho)` — mais o veredito da
hipótese em 1 linha.

**Retroalimentação (ordem de prioridade nas decisões):**
1. **Regressão vem antes de melhoria nova** — primeiro devolver o que caiu, depois avançar.
2. **Hipótese refutada 2× seguidas** na mesma linha de melhoria = abandonar a linha;
   não repetir o mesmo tipo de alteração sem argumento novo.
3. **Crônico** = escalar ao Mestre com as hipóteses de correção acumuladas (§2.2) —
   é decisão de rumo, não de execução.

---

## 3. Critérios atuais — checklist pontuável v1 (100 pontos brutos)

> Esta seção é a **instância vigente** dos critérios — versionada e substituível
> pela calibração (§7), sem tocar na seção 2. Item **sem** 🔎 = objetivo: pontua a
> partir do dado bruto coletado (§2.1). Item **com** 🔎 = qualificado: pontua pela
> rubrica da §3.1 + justificativa (§2.2).

**Como pontuar cada item:**
- **Binário (✔/✘):** cumpre = pontos cheios; não cumpre = 0.
- **Parcial:** cumpre pela metade (ex.: depoimento sem foto) = metade dos pontos.
- **Qualitativo (🔎):** pela rubrica da §3.1 — sempre a mesma, para a nota ser comparável.
- Avaliar **desktop e mobile** (mobile = maioria do tráfego); passa no desktop e
  falha no mobile = metade dos pontos.
- Em dúvida entre duas notas, dar a **menor** (validador rígido > validador bonzinho).

### A. Primeira dobra — 16 pts
| # | Critério | Pts |
|---|---|---|
| A1 | H1 promete **benefício/resultado** (não nome do produto, não recurso) | 4 |
| A2 | 🔎 Teste dos 5 segundos: dá pra entender **o que é, pra quem e por quê** só com a primeira dobra | 4 |
| A3 | CTA visível **sem rolar** | 4 |
| A4 | Carregamento rápido: LCP < 2,5 s (medir conforme §2.1) | 4 |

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

### 3.1 Rubricas dos itens 🔎 (régua fixa entre sessões)

**A2 — Teste dos 5 segundos (4 pts).** Olhar só a primeira dobra por ~5 s
(desktop e mobile) e tentar responder: (1) o que é, (2) pra quem, (3) por que importa.
- **4** = as três respostas saem da primeira dobra · **2** = duas saem · **0** = uma ou nenhuma.

**B3 — Linguagem do cliente (4 pts).** Jargão interno = termo que o público-alvo
não usa no dia a dia (termo do nosso time, de marketing ou de programador). Termo
técnico do ofício do cliente **não** é jargão.
- **4** = nenhum trecho com jargão · **2** = 1–2 trechos · **0** = 3+ trechos.
- Registrar os trechos encontrados como evidência.

**E2 — Objeções respondidas no corpo (5 pts).** Usar a **lista canônica das 3
objeções** do público (fonte: pesquisa de marketing; se ainda não existir, a 1ª
rodada define as 3 e congela no documento — as seguintes reutilizam). Resposta tem
que estar no **corpo** da página; FAQ não conta aqui (FAQ é o E3).
- **5** = 3 respondidas · **3** = 2 · **1** = 1 · **0** = nenhuma.

**F2 — Um trabalho por seção (3 pts).** "Dois trabalhos" = a seção tenta cumprir
dois papéis do arco (ex.: provar e ofertar juntas) ou muda de assunto no meio.
- **3** = nenhuma seção com dois trabalhos · **1,5** = uma seção · **0** = duas ou mais.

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

## 5. Documento da rodada (gerar ao final de TODA validação)

Salvar em `historico/AAAA-MM-DD-validacao.md` (nesta pasta). É o registro completo
e comparável; ao Mestre, reportar na conversa só o resumo (score + reprovados +
regressões, em linguagem simples, sem colar o checklist).

```
# VALIDAÇÃO — [página-alvo] — AAAA-MM-DD
Checklist: vN · Rodada: #N · Anterior: AAAA-MM-DD (ou "baseline")

## 1. Contexto da alteração
- Mudança: [arquivos/seções alterados; "—" se baseline]
- Motivo: [pedido/decisão que gerou a mudança]
- Hipótese: [o que deveria melhorar]
- Critérios-alvo: [ex.: A1, A2]

## 2. Métricas objetivas (dados brutos)
| Métrica | Valor | Unidade | Fonte/método | Tolerância |
|---|---|---|---|---|
| LCP (mediana de 3) | 2,1 | s | Lighthouse | ±5% |
| Campos do formulário | 2 | un | HTML | 0 |
| … | | | | |

## 3. Avaliações qualificadas
| Item | Nota | Justificativa (evidência) | Hipótese de correção |
|---|---|---|---|
| A2 | 2/4 | "…trecho…" — diz o quê, não diz pra quem | citar o público no subtítulo |

Insumos congelados (só na 1ª vez): [ex.: objeções canônicas E2 = 1)… 2)… 3)…]

## 4. Score consolidado
Score final: NN/100 (checklist vN)
Por categoria: A NN% · B NN% · C NN% · D NN% · E NN% · F NN% · G NN% · H NN%
Itens reprovados (do peso maior ao menor): [id — problema — dado medido]
Itens parciais: [id — o que falta]

## 5. Comparação com a rodada anterior
| Critério | Anterior | Atual | Δ | Leitura |
|---|---|---|---|---|
| (só o que mudou; "baseline — sem comparação" na 1ª rodada) | | | | |

Veredito da hipótese anterior: confirmada / refutada / inconclusiva — [1 linha]
Regressões: [lista, ou "nenhuma"]
Crônicos (3+ rodadas reprovado): [lista, ou "nenhum"]

## 6. Observações
[ressalvas de medição, decisões do Mestre que prevalecem sobre critério,
sugestões para a próxima rodada]
```

### 5.1 Atualizar o painel (`DASHBOARD.html`) — obrigatório em toda rodada

O painel é o que o Mestre abre para ver score, indicadores com evidência, evolução
e comparação entre rodadas — sem ler markdown. Toda rodada termina atualizando ele:

1. Abrir `DASHBOARD.html` e **adicionar um objeto ao final do array `RODADAS`**
   (bloco "DADOS DAS RODADAS"; o schema está comentado no rodapé do próprio arquivo).
   Registrar só dados brutos: pontos por item (com evidência nos 🔎 e em todo item
   que não fechou cheio), métricas objetivas, contexto da alteração e observações.
2. **Não escrever** score, percentuais, deltas, regressões, veredito nem crônicos —
   o painel calcula tudo sozinho a partir dos pontos (fonte única, zero divergência).
3. Na **primeira rodada real**, apagar as rodadas de exemplo (`demo: true`).
4. Se o checklist subir de versão (§7), atualizar o bloco `CHECKLIST` do painel no
   mesmo commit da mudança no protocolo.
5. Conferir no navegador que renderizou sem erro e **entregar ao Mestre o caminho
   do painel em bloco de código** junto com o resumo da rodada.

---

## 6. Regras

- O validador **não substitui** o contrato de copy (`docs/marketing/01-COPY-PAGINA.md`)
  nem o protocolo de página de vendas — é camada de QA por cima. Texto continua
  mudando SÓ via contrato.
- O validador **aponta, não manda**: decisão já aprovada pelo Mestre prevalece;
  o relatório registra a divergência e segue.
- Nunca corrigir a página na mesma rodada da validação — validar e corrigir são
  etapas separadas, com aprovação entre elas.
- **Nota sem dado bruto não vale** (objetivos) e **nota sem justificativa não vale**
  (qualificados) — rodada que não registrar isso não entra no histórico.
- Comparação de score só entre rodadas da **mesma página-alvo e mesma versão do
  checklist** (§2.4, regra 5).
- Pontos, pesos e rubricas só mudam via calibração (seção 7) ou ordem do Mestre —
  nunca "no olho" durante uma rodada.

---

## 7. Calibração e revisão dos indicadores (lista viva)

A régua deste validador não é fixa: ela **melhora conforme a lista de referências
cresce**. A fonte é `REFERENCIAS-PAGINAS-VALIDADAS.md` (na mesma pasta), que o Mestre
vai alimentando com novos links de páginas de alta conversão ao longo do tempo.

### 7.1 Como calibrar (transformar a lista em faixas reais)
Para cada página da lista, extrair **as mesmas métricas objetivas da §2.1** —
palavras do H1, tipo de H1, posição e nº de repetições do CTA, nº e formato de
depoimentos, nº de seções e ordem, presença de vídeo/preço/garantia, campos de
formulário, LCP. Com o conjunto, tirar **mediana + faixa comum (percentil 10–90)**
de cada métrica e **substituir os limiares fixos do checklist (seção 3) pelas
faixas reais**. O critério deixa de ser "boa prática" e passa a ser "N% das páginas
validadas fazem assim". A extração das métricas contáveis pode ser script (baixa
HTML + screenshot); a parte qualitativa (🔎) permanece por rubrica.

### 7.2 Gatilho de revisão (quando refazer a calibração)
Revisar os indicadores, pesos e limiares **sempre que ocorrer o primeiro dos dois**:
- a lista de referências ganhar **+10 links** desde a última calibração, **ou**
- passarem **90 dias** desde a última revisão.

Ao revisar: recalcular as faixas com a lista atual, ajustar pontos/pesos/rubricas
se um padrão mudou, **subir a versão do checklist** (v2 → v3…) no topo deste
arquivo e anotar no `LEIA-ME.md` a data, o nº de páginas da amostra e o que mudou.
Como o histórico guarda os **dados brutos** (§2.1) e as **justificativas** (§2.2),
a última rodada antiga se re-pontua na régua nova (§2.4, regra 5) — a comparação
continua possível mesmo trocando de versão.

### 7.3 Estado atual
Checklist em **v1 (heurístico) — mantido por decisão** (2026-07-18, Mestre, opção A).

Uma passada de calibração com **dado gratuito** foi feita e bateu no teto:
- **Camada causal (GoodUI, 26 A/B tests + normas de 12 peers):** feita. Resultado —
  **valida os pesos atuais** (E e G altos), sem motivo pra rebaixar Ansiedade/Fricção.
  Ver `EVIDENCIA-TESTADA-GOODUI.md` e `PEERS-ESTRUTURAIS.md`.
- **Limiares numéricos estruturais:** **NÃO calibrados** — raspagem gratuita saiu
  ruidosa demais pra virar mediana confiável. Ficam em **v1**.

**v2 numérico** só quando houver **dado pago** (datastore GoodUI Solo ~US$60/mês, ou
SimilarWeb pra provar tráfego dos peers) — decisão de investimento do Mestre, hoje
adiada. Enquanto isso, os pesos/limiares valem como estão e as rodadas seguem comparáveis.
