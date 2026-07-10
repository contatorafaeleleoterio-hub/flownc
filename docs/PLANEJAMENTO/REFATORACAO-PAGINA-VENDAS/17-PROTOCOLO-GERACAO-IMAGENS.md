# 17 — Protocolo de geração de imagens (ferramenta: Gemini)

**Criado:** 2026-07-10 · **Para:** agente/ferramenta de imagem **Gemini**.
**Fonte das cenas:** `16-CENAS-IMAGENS.md` (leia antes — cada prompt aqui deriva de uma cena de lá).

---

## Como este protocolo funciona (leia primeiro)

Você (Gemini) vai gerar **4 imagens de atmosfera industrial**, **uma de cada vez**, em etapas.
Regras do fluxo:

1. Gere **apenas uma imagem por etapa**, na ordem (Etapa 1 → 2 → 3 → 4).
2. Ao terminar cada etapa, **PARE** e aguarde o Mestre validar a imagem.
3. Só siga para a próxima etapa quando o Mestre disser **"continuar"** (ou pedir ajuste).
4. Se o Mestre pedir ajuste, **regere a MESMA imagem** com a correção antes de avançar.
5. Não pule etapas, não gere várias de uma vez, não invente imagens fora desta lista.

---

## Regras globais (valem para TODAS as imagens)

- **Estilo:** fotografia fotorrealista, industrial, cinematográfica. Nada que pareça render 3D, ilustração
  ou "cara de IA".
- **Sem texto** de qualquer tipo dentro da imagem (nem números, nem logos, nem marca de fabricante).
- **Sem pessoas sorrindo de banco de imagem.** Se aparecer humano, só mãos/silhueta, natural, de costas.
- **Cor da marca com sutileza:** azul-teal frio = ambiente/tensão; laranja (`#E85D04`) só em acento mínimo
  (LED, cavaco quente, luminária). Nunca a cena inteira colorida.
- **Espaço para texto:** sempre deixe uma área escura/vazia (indicada em cada etapa) para sobrepor título/logo.
- **Proporção:** 16:9 (paisagem), alta resolução. Na Etapa 1, gerar também uma versão **1:1** (mobile/OG).
- **Nomeação sugerida do arquivo** (para entregar ao Mestre): conforme indicado em cada etapa.

---

## ETAPA 1 — CENA 1 · "A máquina que espera" (hero)

**Objetivo:** abertura tensa e imponente; máquina cara parada no escuro. Terço esquerdo e topo escuros
para o título.

**Prompt (colar no Gemini):**
```
A photorealistic wide cinematic photograph of a row of large industrial CNC vertical machining
centers inside a dark factory workshop at night. Cold blue-teal ambient lighting, low-key and
moody, volumetric haze. The front machine is prominent with its enclosure closed and idle. One
single tiny warm orange indicator light glows on a control panel — a small ember hinting at life.
Slightly low camera angle so the machine feels imposing. Large empty dark area on the left third
and top for text overlay. No people, no text, no logos. Shot on 35mm, shallow depth of field,
subtle film grain, high detail, industrial realism. 16:9 aspect ratio.
```
**Também gerar:** a mesma cena em **1:1** (recorte quadrado equilibrado) para mobile/OG.
**Aceite (o Mestre confere):** dá impressão de máquina parada/esperando? Azul frio dominante, laranja quase
imperceptível? Tem espaço escuro pro título? Sem cara de IA?
**Arquivo:** `cena1-hero-maquina-espera` (16:9 e 1:1).

⏸ **PARE. Aguarde o Mestre validar e dizer "continuar".**

---

## ETAPA 2 — CENA 2 · "A ferida" (a dor do jeito antigo)

**Objetivo:** o sofrimento do preparo manual; bancada de fim de turno, sem app bonito.

**Prompt (colar no Gemini):**
```
A photorealistic documentary-style photograph of a cluttered factory workbench late at night.
An old CRT monitor (or a worn laptop) shows raw CNC G-code in a plain text editor, white
monospaced text on a dark screen. Around it: a metal caliper, a greasy notebook filled with
handwritten notes, a paper process sheet. A low amber desk lamp casts warm tired light against
cold blue shadows. In the blurred background, the cold silhouette of a CNC machine. Only hands
or a shadowed figure at most — no visible smiling face. Gritty industrial realism, end-of-shift
fatigue mood, shallow depth of field, 35mm, no added text or logos. 16:9 aspect ratio.
```
**Aceite:** transmite cansaço/peso? Contraste quente (luminária) × frio (máquina)? O código parece
"jeito antigo" precário, não um app moderno? Sem sorriso de stock?
**Arquivo:** `cena2-dor-bancada-antiga`.

⏸ **PARE. Aguarde o Mestre validar e dizer "continuar".**

---

## ETAPA 3 — CENA 3 · "O custo" (a conta do parado)

**Objetivo:** ação cara e intensa — metal cortando — com fundo escuro pra um número por cima.

**Prompt (colar no Gemini):**
```
A photorealistic extreme close-up macro photograph of a CNC spindle and end mill cutting into
steel. Bright hot metal chips flying, fine coolant mist in the air. Cold desaturated industrial
base tones, with the warm orange glow of hot friction and incandescent chips as the only accent —
money burning. Dramatic rim light. Half of the frame is a deep dark background reserved for
overlay text. High-speed machining energy, sharp focus on the cutting point, shallow depth of
field, high detail, no text or logos. 16:9 aspect ratio.
```
**Aceite:** sensação de urgência/custo? Base fria + laranja só no cavaco quente? Metade escura pro número?
**Arquivo:** `cena3-custo-fresa-cortando`.

⏸ **PARE. Aguarde o Mestre validar e dizer "continuar".**

---

## ETAPA 4 — CENA 7 · "O retorno" (a máquina volta a rodar)

**Objetivo:** fecho calmo e resolvido; oposto emocional da abertura. Fundo esmaecido pro logo branco.

**Prompt (colar no Gemini):**
```
A photorealistic interior view inside a CNC machine, calm and resolved mood. A blue precision
vise holds a cleanly finished metal part; an end mill rests above it; clean coolant, tidy setup.
Cold blue lighting, now calm rather than tense, with a soft balanced warm orange breath of light —
the spark of the solution matured, warm and cold finally at peace. Closed, organized framing with
a generous dark empty area for a white logo and a button overlay. Industrial close-up, high detail,
35mm, no text or logos in the image. 16:9 aspect ratio.
```
**Aceite:** passa alívio/ordem (contraste com a CENA 1)? Azul calmo + respiro laranja equilibrado?
Área escura pro logo? Sem caos de cavaco (isso é a CENA 3)?
**Arquivo:** `cena7-retorno-maquina-rodando`.

⏸ **PARE. Aguarde o Mestre validar.**

---

## Fechamento do protocolo

Quando as 4 imagens forem validadas:
1. Entregar cada uma em alta resolução (16:9; a CENA 1 também em 1:1).
2. O Mestre/dev converte para **WebP q82** nos tamanhos **@2x** e **@1x** e coloca em
   `site/v3/assets/img/` com os nomes acima.
3. Depois disso, os placeholders cinza do `index.html` são trocados por estas imagens na ordem do arco
   (D1→D2→D3→D7).

**Não geradas aqui (lembrete):** espiada desfocada + 2 telas da revelação = captura real do app;
retrato do fundador = foto real do Rafael. Nenhuma dessas passa pelo Gemini.
