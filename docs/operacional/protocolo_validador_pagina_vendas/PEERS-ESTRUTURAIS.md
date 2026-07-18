# PEERS ESTRUTURAIS — LPs de ferramenta técnica (referência de norma)

**O que é:** 12 páginas de venda de **ferramenta desktop por download/trial** — a
categoria do FlowNC (editores, diff, utilitários técnicos). Raspadas em 2026-07-18 via
Playwright pra ver a **norma estrutural** da categoria.

**Caveat honesto (leia antes de usar):** estes são **peers competentes e conhecidos**,
**não** campeões com conversão provada. Não tenho dado de tráfego/conversão deles — logo
ficam **um degrau abaixo do Nível B** de `RECOMENDACOES-CALIBRACAO.md` §3. Servem pra
responder *"como é uma LP competente da nossa categoria"*, **não** como prova de conversão.

---

## Veredito sobre calibrar NÚMERO (importante)

**Não dá pra tirar limiar numérico v2 confiável disto.** A contagem automática de
palavras do H1 e de `<section>` saiu **ruidosa demais** — cada site monta o HTML de um
jeito (GitKraken marcou 61 "sections"; Beyond Compare tem título grande que **nem é um
`<h1>` semântico**, então contou 0 palavra). Medir "mediana de seções" assim mede o estilo
de código do site, não a estrutura da página.

**Decisão:** manter os limiares estruturais em **v1 heurístico**. A calibração de verdade
vem da **direção/peso** (camada causal do GoodUI + as normas de presença abaixo), não de
uma mediana raspada de graça. Isto reforça o §0 de `RECOMENDACOES-CALIBRACAO.md`.

---

## O que É robusto: normas de PRESENÇA da categoria (n=12)

| Norma | Frequência | Leitura pro FlowNC |
|---|---|---|
| Mostra **prova social** (depoimento/reviews/"trusted by") | **9/12 (~75%)** | O zero-prova do FlowNC (categoria D) é **gap real da categoria** — confirmado fora do checklist |
| Mostra **preço** na página | 7/12 (~58%) | FlowNC é beta grátis — ausência de preço é coerente com o estágio |
| Usa **vídeo** no hero/página | **2/12 (~17%)** | Categoria é **liderada por screenshot do app**, não por vídeo |
| **Formulário/gate de e-mail** inline | ~1/12 (mediana 0 campos) | Categoria = **download direto**; o gate de e-mail do FlowNC é fricção extra |
| CTA primário | verbo **"Download"**, repetido | Bate com o C do FlowNC (já forte) |

---

## 3 notas estratégicas pro FlowNC (anotação — NÃO muda o checklist)

1. **A categoria é liderada por screenshot, não por vídeo** (só 2/12 usam vídeo; o hero
   padrão é uma captura grande do app — visto no Beyond Compare e no Sublime Merge). O
   FlowNC apostar o hero num vídeo é **atípico**: pode ser diferencial, mas um
   **screenshot anotado forte** é a norma e é **muito mais barato** que produzir o
   VIDEO-01. Decisão do Mestre — só registro o dado.
2. **Prova social é a norma** (9/12). Reconfirma, por fora do validador, que a Prova (D)
   zerada é a fraqueza real nº 1 — não é manha do checklist.
3. **Categoria = download direto, sem gate de e-mail.** O gate do FlowNC adiciona uma
   fricção que os peers geralmente evitam. É justificado (captura de lead do beta), mas
   combina com a evidência GoodUI ("funil mais largo converte") **manter o gate mínimo**
   — e ele já está no mínimo (1 campo).

---

## Os 12 peers (URLs — referência de categoria)

| Ferramenta | URL | Tipo | Nota da leitura |
|---|---|---|---|
| Beyond Compare | https://www.scootersoftware.com/ | diff/merge desktop | Hero = screenshot do app + "Download Free Trial"; H1 filosófico |
| Sublime Text | https://www.sublimetext.com/ | editor de código | Minimalista, download direto |
| Sublime Merge | https://www.sublimemerge.com/ | git client | Hero = screenshot + "Download for Windows" |
| UltraEdit | https://www.ultraedit.com/ | editor de texto | Análogo forte (edita texto); tem preço e prova |
| Screaming Frog | https://www.screamingfrog.co.uk/seo-spider/ | crawler desktop freemium | Tem vídeo + form + preço |
| TablePlus | https://tableplus.com/ | GUI de banco | Screenshot-led, preço |
| GitKraken | https://www.gitkraken.com/git-client | git client | Marketing pesado, muitos CTAs |
| Fork | https://git-fork.com/ | git client | Página curta, download direto |
| Proxyman | https://proxyman.io/ | proxy dev | Vídeo + muitos blocos |
| Charles Proxy | https://www.charlesproxy.com/ | proxy dev | LP antiga, enxuta |
| HeidiSQL | https://www.heidisql.com/ | ferramenta DB grátis | Comunidade, sem preço |
| Snagit (TechSmith) | https://www.techsmith.com/screen-capture.html | captura desktop | LP de marketing madura, preço |

> Screenshots da raspagem ficaram no scratchpad da sessão (descartável). Se o Mestre
> quiser snapshot permanente, promover pra `historico/snapshots-referencias/2026-07-18/`.

**Conclusão:** depois de 2 tentativas de fonte, **dado gratuito não sustenta uma régua
numérica estrutural confiável**. Caminho recomendado: calibrar **peso e direção** pelas
camadas causais (GoodUI + normas de presença), e **deixar os limiares numéricos em v1**
até (e se) houver dado pago (SimilarWeb / datastore GoodUI).
