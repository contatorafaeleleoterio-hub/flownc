> ⚠️ **SUPERADO (2026-07-10).** Reaproveitava demais o contexto da página antiga. Usar em vez disto:
> `16-CENAS-IMAGENS.md` (descrição das cenas) + `17-PROTOCOLO-GERACAO-IMAGENS.md` (execução no Gemini).

# 15 — Imagens da Versão 4 (Storytelling): descrição + prompts de geração

**Criado:** 2026-07-10 · **Base:** `ESTRUTURA-D-STORYTELLING.md` + `11-ELEMENTOS-VISUAIS.md` (v2).
**Princípio (Mestre):** usinagem/fábrica é a **protagonista visual**; o sistema aparece **pouco** — 1 espiada
desfocada + 2 telas na revelação — só pra criar **gatilho de curiosidade**. Nada de galeria de telas.

> **Como usar este doc:** cada bloco tem (a) o papel na narrativa, (b) a descrição do que a imagem
> mostra, (c) o **prompt em inglês** pronto pra colar numa ferramenta de imagem. Prompts em inglês
> porque os geradores (Midjourney, DALL-E, Ideogram, Flux) respondem melhor assim.

---

## Legenda de origem (o que é IA e o que NÃO é)

| Tipo | Como se faz | Imagens |
|---|---|---|
| 🏭 **Atmosfera (IA)** | gerar por prompt (este doc) | D1 hero · D2 dor · D3 custo · D7 fechamento |
| 📷 **Tela do sistema (captura real)** | print do FlowNC rodando — **nunca IA** | D4 espiada (desfocada) · D5 fila · D5 relatório |
| 👤 **Foto do fundador (real)** | foto do Rafael numa máquina real — **nunca IA** | D6 prova |
| 🎨 **SVG/gráfico (código)** | feito no build, não é imagem | selo "Feito no Brasil" · ROI |

**Regra de honestidade B2B:** IA só como **fundo/atmosfera**. Prova de produto (telas) e prova de
pessoa (fundador) são sempre reais. Isso está no DS (`02-DS-PAGINA.md` §5 e §7).

---

## 🏭 IMG-D1 — Cena de abertura (fundo do hero)

- **Papel:** identificação em 5 segundos ("essa é a minha fábrica") + abrir o loop "e se o gargalo não for a máquina?".
- **Descrição:** fileira de centros de usinagem CNC num galpão escuro, luz fria e cinematográfica. Uma máquina em primeiro plano, porta fechada, com um leve brilho interno — a sensação é de **máquina cara, parada, esperando**. Sem pessoas. Muito espaço negativo escuro à esquerda/topo pra caber o título por cima. A imagem entra escurecida (overlay) pro texto respirar.
- **Formato:** 16:9 (fundo full-bleed do hero). Também gerar recorte 1:1 pra mobile/OG.
- **Prompt (EN):**
```
Photorealistic wide cinematic shot of a row of industrial CNC vertical machining centers
inside a dark factory workshop at night, cold blue-teal moody lighting, low-key, one machine
in the foreground with a closed enclosure softly glowing inside, brushed metal surfaces,
shallow depth of field, large empty dark negative space on the left third for text overlay,
absolutely no people, industrial realism, shot on 35mm, subtle film grain, high detail,
volumetric haze. --ar 16:9 --style raw
```
- **Evitar:** operário sorrindo, capacete limpo de banco de imagem, cores saturadas/alegres, logos, texto na imagem, HUD futurista.

---

## 🏭 IMG-D2 — A ferida (o jeito antigo)

- **Papel:** reviver o dia do leitor — o sofrimento do preparo manual. É o "antes" real.
- **Descrição:** bancada de fábrica no fim do turno. Um monitor CRT velho (ou notebook surrado) mostrando **G-code cru num bloco de notas**; ao lado, paquímetro, caderno engordurado com anotações à mão, uma ficha de processo em papel. Luz baixa de luminária, clima de cansaço. Ao fundo/desfocado, a silhueta de uma CNC. Passa peso e repetição, não app bonito.
- **Formato:** 16:9.
- **Prompt (EN):**
```
Photorealistic documentary-style photo of a cluttered factory workbench late at night,
an old CRT monitor showing raw CNC G-code in a plain text editor (monospaced white text on
blue/black), a metal caliper, a greasy notebook with handwritten notes, a paper process sheet,
tired end-of-shift atmosphere, warm dim desk lamp against cold shadows, a blurred CNC machine
silhouette in the background, no visible faces, gritty industrial realism, shallow depth of
field, 35mm. --ar 16:9 --style raw
```
- **Evitar:** telas modernas limpas, código legível/real do FlowNC (é o jeito ANTIGO), pessoas sorrindo, escritório corporativo.

---

## 🏭 IMG-D3 — O custo (a conta do parado)

- **Papel:** nomear o prejuízo (hora-máquina parada) — fundo escuro pra um número âncora por cima.
- **Descrição:** close macro do **fuso e da fresa cortando aço**, cavaco saindo, névoa de fluido, tons frios e dessaturados. Dramático, sensação de tempo/dinheiro correndo. Fundo escuro suficiente pra sobrepor o número ("R$ X/hora parada") com contraste.
- **Formato:** 16:9 (banda de transição).
- **Prompt (EN):**
```
Extreme close-up macro photograph of a CNC spindle and end mill cutting into steel,
bright metal chips flying, fine coolant mist, cold desaturated industrial tones, dramatic
rim light, deep dark background with empty space for overlay text, high-speed machining,
photorealistic, shallow depth of field, motion energy, high detail. --ar 16:9 --style raw
```
- **Evitar:** fundo claro, cores quentes alegres, texto/números já embutidos na imagem.

---

## 📷 IMG-D4 — A virada / espiada (NÃO é IA — captura do sistema, desfocada)

- **Papel:** teaser. Uma espiada **proposital e desfocada** do compositor de alteração — mostra que existe uma saída, mas esconde o "como". Convida a clicar em "Ver a demo".
- **Descrição:** recorte parcial da tela de Edições em Lote do FlowNC (tema claro), **borrado/parcial**, com um chip laranja de alteração meio visível. É o `zoom-pilar-1` já existente — ou uma nova captura recortada e desfocada no CSS.
- **Como fazer:** captura real do app + desfoque aplicado no site (não gerar com IA). Já existe `zoom-pilar-1@2x.webp`.

---

## 📷 IMG-D5 — A revelação (NÃO é IA — 2 capturas reais do sistema)

**São as ÚNICAS 2 telas cheias no corpo da página.** Prova o resultado, não o passo a passo.

1. **A fila pronta** — tela Edições em Lote com a lista de programas (`O2583.nc`…), 3–4 chips laranja de alteração visíveis e o botão **Executar** aceso. (Existe: `hero-lote-completo`.)
2. **Conferido, sem erro** — relatório de conferência mostrando "aplicadas com sucesso / 30 de 30 programas" + checks verdes. (Existe: `solucao-relatorio-auditoria`.)

- **Como fazer:** print real do FlowNC rodando no Windows, tema claro, dados de chão de fábrica, WebP q82 @2x/@1x. **Nunca IA.**

---

## 👤 IMG-D6 — Prova do fundador (NÃO é IA — foto real)

- **Papel:** credibilidade honesta — fundador de verdade no chão de fábrica vale mais que depoimento inventado.
- **Descrição:** foto real do **Rafael** num posto de trabalho/máquina CNC real, expressão natural (não pose de banco de imagem). Acompanha uma frase curta em 1ª pessoa sobre por que está construindo o FlowNC.
- **Como fazer:** fotografar (celular bom já serve, luz decente). **Pendência sua** — é o único ativo de pessoa. **Nunca IA** (seria desonesto).

---

## 🏭 IMG-D7 — O retorno (fechamento)

- **Papel:** fechar o loop do beat 1 — a máquina **voltou a rodar**. Fundo esmaecido atrás do logo branco e do CTA final.
- **Descrição:** interior de uma CNC, **morsa azul de precisão segurando uma peça já usinada**, fresa acima, fluido limpo. Clima **resolvido e calmo** (contraste com a tensão do começo). Bem escurecido pro logo branco e o botão por cima.
- **Formato:** 16:9 (banda de fechamento).
- **Prompt (EN):**
```
Photorealistic interior view of a CNC machine, a blue precision vise holding a cleanly
finished metal part, an end mill above it, clean coolant, calm and resolved mood, soft cold
key light, mostly darkened composition with generous empty space for a white logo and button
overlay, industrial close-up, high detail, 35mm. --ar 16:9 --style raw
```
- **Evitar:** caos/cavaco voando (isso é o D3), fundo claro, pessoas.

---

## Resumo — o que gerar agora vs. o que já existe

| Img | Papel | Origem | Situação |
|---|---|---|---|
| **IMG-D1** | hero | 🏭 IA | prompt pronto (existe `fundo-hero-industrial`; regerar se quiser melhor) |
| **IMG-D2** | dor | 🏭 IA | prompt pronto (existe `criativo-anuncio-16-9`) |
| **IMG-D3** | custo | 🏭 IA | prompt pronto (existe `bg-transicao-spindle`) |
| **IMG-D4** | espiada | 📷 captura | usar/recortar `zoom-pilar-1` + desfoque no CSS |
| **IMG-D5a** | fila pronta | 📷 captura | existe `hero-lote-completo` |
| **IMG-D5b** | relatório | 📷 captura | existe `solucao-relatorio-auditoria` |
| **IMG-D6** | fundador | 👤 foto real | **falta fotografar (Rafael)** |
| **IMG-D7** | fechamento | 🏭 IA | prompt pronto (existe `bg-fechamento-usinagem`) |

**Decisão sua:** as 4 imagens de atmosfera (D1/D2/D3/D7) já existem, geradas por IA na página
anterior. Os prompts acima são pra **regerar com mais capricho** se você quiser — ou reaproveitamos
as atuais. O que realmente falta é a **foto do fundador (D6)**.
