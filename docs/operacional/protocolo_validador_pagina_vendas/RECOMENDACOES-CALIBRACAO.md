# RECOMENDAÇÕES — Como calibrar a lista de referências (v1 → v2)

**O que é:** guia de método para transformar a lista `REFERENCIAS-PAGINAS-VALIDADAS.md`
(hoje vazia) nas **faixas reais** que substituem os limiares heurísticos do checklist
(`PROTOCOLO.md` §7). Ler junto com a §7 do protocolo.

**Quando usar:** ao montar a 1ª amostra da lista, e a cada revisão de calibração
(gatilho: +10 links ou 90 dias).

> **Estado (2026-07-18) — ler antes de recalibrar.** 1ª tentativa feita e concluída
> com **decisão A do Mestre**: calibrar só com dado gratuito.
> - O **Deep Research** (prompt §8) devolveu **home de marca gigante** (Apple, Tesla,
>   Slack…), não LP validada — 1 de 30 útil. Se for reusar o prompt, endureça ainda mais
>   (proibir domínio-raiz/home, exigir a URL exata da LP). Rota de baixo rendimento.
> - O que **funcionou:** a camada causal do **GoodUI** (`EVIDENCIA-TESTADA-GOODUI.md`) e
>   os **peers de categoria** (`PEERS-ESTRUTURAIS.md`). Elas calibram peso/direção e
>   **validaram os pesos atuais**.
> - **Limiares numéricos ficam em v1** (dado gratuito é ruidoso demais). v2 numérico só
>   com dado pago. Ver `PROTOCOLO.md` §7.3.

---

## 0. Princípio-chave (a ressalva que muda tudo)

"Pegar 30–50 páginas campeãs e copiar a mediana" tem uma fraqueza real: **página
converte pelo contexto** (marca, tráfego, oferta, preço), **não pela estrutura de
superfície**. Copiar "4 CTAs e 3 depoimentos" não traz a conversão junto — isso é
correlação enviesada por sobrevivência.

Consequência prática: a calibração usa **duas entradas diferentes**, não uma:
1. **Mediana estrutural** da lista raspada → só para limiares **objetivos** ("o que é
   normal": tamanho do H1, nº de campos, nº de seções…).
2. **Evidência de teste com lift medido** (GoodUI, A/B tests publicados, teardowns de
   CRO) → para **pesos** e para conferir os itens de **persuasão**. Isso é causal;
   a mediana não é.

---

## 1. O que calibra por mediana e o que NÃO calibra

| Métrica (§2.1) | Como calibrar | Por quê |
|---|---|---|
| Palavras do H1 | **Mediana + faixa p10–p90** | "Normal" é sinal útil de comprimento |
| Nº de CTAs / repetições / posição | **Mediana + faixa** | Estrutura objetiva |
| Nº e ordem de seções | **Mediana + faixa** | Estrutura objetiva |
| Campos do formulário | **Mediana** (tende a "quanto menos, melhor") | Estrutura objetiva |
| Nº e formato de depoimentos | **Mediana** (como referência, não meta) | Estrutura, mas ver §0 |
| Presença de vídeo / preço / garantia | **% da amostra** que tem | Vira "N% das validadas fazem assim" |
| LCP, Lighthouse (Perf/A11y) | **NÃO calibrar — manter limiar absoluto** | Medido na infra *deles*; é piso de UX, não "igualar aos outros" |
| Corpo ≥16px, toque ≥44px | **NÃO calibrar — piso fixo** | Acessibilidade, não moda |
| A2, B3, E2, F2 (itens 🔎) | **NÃO calibrar — continuam por rubrica** | Julgamento; rubrica é o que segura a nota entre rodadas |

Regra de bolso: **estrutura** calibra por mediana; **UX/técnica** fica em piso
absoluto; **persuasão** fica em rubrica + evidência de teste.

---

## 2. De onde tirar a amostra (fonte)

Ordem de preferência:
1. **Padrões testados com lift publicado** — GoodUI (patterns com resultado de A/B),
   teardowns de CXL / Unbounce / MarketingExperiments / Baymard, A/B tests divulgados.
   Melhor que raspar página famosa, porque é causal.
2. **Ferramenta técnica vendida por download/trial grátis** (dev tools, utilitários
   B2B) — o **análogo real do FlowNC**. Peso dominante da amostra (≥ metade).
3. **Diversidade controlada** (SaaS, infoproduto, serviço) — só pra não enviesar num
   nicho, mas sem deixar dominar. Página de infoproduto pago importa padrão que o
   FlowNC de propósito evita (preço na cara, muro de depoimento).

---

## 3. Estrutura de dois níveis da lista (resolve o gargalo da prova)

Dado de **conversão real é escasso** — quase ninguém publica. Exigir conversão de
*todas* as páginas ou volta pouca coisa, ou empurra pra estimativa inventada. Solução:

- **Nível A — alto valor:** tem **lift ou conversão publicada** (case, teardown, A/B).
  Calibra tudo, inclusive serve de âncora pros itens de persuasão.
- **Nível B — estrutural:** só **tráfego alto e estável** comprovado (SimilarWeb etc.),
  sem conversão. Serve pra calibrar **só as métricas estruturais** (§1), não persuasão.

Assim a lista cresce sem afrouxar o rigor: cada página declara seu nível.

---

## 4. Tamanho e qualidade

- Meta ideal: **≥30** (40–50) pra percentil confiável.
- **Não travar nos 30.** 15–20 páginas de **encaixe justo** (ferramenta técnica,
  Nível A) valem mais que 50 ruidosas. Se a qualidade cair, calibrar **só as métricas
  que a amostra sustenta** e marcar o resto como "ainda heurístico v1".
- Melhor uma régua **parcial e honesta** que uma cheia e inventada.

---

## 5. Reprodutibilidade (não perder a evidência)

- **Congelar no momento de adicionar:** ao entrar uma referência, salvar **HTML +
  screenshot** com a data. Página muda; quando você for calibrar, metade já não é mais
  a que entrou. Sugestão de pasta: `historico/snapshots-referencias/AAAA-MM-DD/`.
- Verificar que o link está **no ar hoje** antes de entrar.

---

## 6. Automação (extração = script, não no olho)

- A extração das métricas contáveis é **modelo-leve** (Fase A da §1.1): reusar a
  captura Playwright já existente pra baixar o HTML + renderizar, contar
  CTA/seções/campos/H1/presenças e cuspir uma **tabela** por página.
- Com a tabela pronta: calcular **mediana + p10–p90** por métrica.
- A parte de **julgamento** — "mover ou não o limiar", ajustar peso — é decisão da
  Fase B (modelo avançado + Mestre), não do script.

---

## 7. Fluxo de execução (passo a passo)

1. Rodar o **prompt de coleta** (seção 8) num Deep Research (GPT/Gemini).
2. **Triar** a saída: cortar link morto, cortar sem evidência, classificar Nível A/B,
   conferir o peso em ferramenta técnica (≥ metade).
3. Colar as páginas aprovadas na tabela de `REFERENCIAS-PAGINAS-VALIDADAS.md`.
4. **Snapshot** de cada página (HTML+screenshot, §5).
5. Rodar o **script de extração** → tabela de métricas por página.
6. Calcular mediana + faixa; **substituir os limiares** da §3 do protocolo **só onde a
   amostra aguenta** (§1). LCP/Lighthouse e itens 🔎 ficam como estão.
7. **Subir a versão** do checklist (v1 → v2) no topo do `PROTOCOLO.md`, atualizar o
   bloco `CHECKLIST` do `DASHBOARD.html` e **logar** no `LEIA-ME.md` (data, nº de
   páginas, o que mudou).
8. **Re-pontuar** a última rodada (a LP v4 de 2026-07-17) na régua v2 a partir dos
   dados brutos, pra comparação seguir válida (§2.4, regra 5).

---

## 8. Prompt de coleta (pronto pra colar num Deep Research)

> Versão ajustada do prompt original: dois níveis de evidência + peso dominante em
> ferramenta técnica + fonte por página. Substitui o prompt antigo de
> `REFERENCIAS-PAGINAS-VALIDADAS.md`.

```
Faça uma pesquisa profunda para mapear PÁGINAS DE VENDAS (landing pages) de alta conversão, comprovadamente validadas — histórico de tráfego alto e ESTÁVEL (não picos de lançamento), e/ou taxa de conversão acima da média do mercado. Vou usar a amostra para extrair padrões ESTRUTURAIS de páginas vencedoras.

QUANTIDADE
Entregue no mínimo 30 páginas (ideal 40–50). Se não houver evidência suficiente para 30, entregue menos — não complete o número com achismo.

DOIS NÍVEIS DE EVIDÊNCIA (classifique CADA página)
- Nível A (forte): tem conversão OU resultado de A/B test PUBLICADO — case study, teardown de CRO (GoodUI, CXL, Unbounce, MarketingExperiments, Baymard), relatório de teste, ou dado divulgado pela empresa. Cite a fonte específica.
- Nível B (estrutural): NÃO tem dado de conversão, mas tem tráfego mensal alto e estável há ≥12 meses comprovado por ferramenta (SimilarWeb, Semrush, Ahrefs) ou estudo público citado.
Toda página é A ou B. Página sem NENHUMA das duas evidências não entra — corte em vez de especular.

COMPOSIÇÃO DA AMOSTRA (peso importa)
- PELO MENOS METADE das páginas deve ser de FERRAMENTA/SOFTWARE TÉCNICO vendido por DOWNLOAD ou TRIAL GRÁTIS (dev tools, utilitários B2B, software desktop). Esse é o alvo prioritário.
- O resto pode diversificar (SaaS, infoproduto, serviço/assinatura, e-commerce de produto único) só para não enviesar num nicho — sem deixar dominar.
- Priorize páginas em português quando existirem com evidência; inclua em inglês quando forem os melhores exemplos.

CRITÉRIOS
1. É página de vendas / landing page de produto ou serviço (não home institucional, não blog, não loja com catálogo).
2. O link tem que estar NO AR hoje — verifique.

FORMATO DE ENTREGA (obrigatório — apenas a lista, sem análise)
Lista numerada, uma linha por página, com estas colunas exatas, separadas por " | ":
1. Link direto da página de vendas
2. Categoria (software-download | SaaS-trial | infoproduto | serviço/assinatura | e-commerce)
3. Nível (A ou B)
4. Idioma (PT | EN | outro)
5. Tráfego mensal estimado (número + fonte)
6. Conversão OU lift de A/B test (número/faixa + fonte específica) — ou "—" se Nível B

REGRAS FINAIS
- Sem resumo de padrões, sem recomendações, sem análise: só a lista. A análise será feita depois em cima dela.
- Se a conversão for estimativa e não dado reportado, marque "(estimada)".
- Não repita o mesmo produto em várias linhas.
```
