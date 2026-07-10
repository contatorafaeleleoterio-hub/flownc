# 18 — Pipeline autônomo de geração de imagens (Antigravity + Nano Banana Pro)

**Para:** agente do **Google Antigravity** (gera imagem via **Nano Banana Pro / Gemini 3 Pro Image**).
**Modo:** autônomo. Um comando inicia; o agente executa TUDO em sequência e **se autocorrige** — o
Mestre não valida no meio. Só recebe o resultado final pronto.
**Base das cenas:** `16-CENAS-IMAGENS.md` (leia para o contexto emocional de cada cena).

---

## 0. Objetivo e escopo

Gerar **4 imagens de atmosfera industrial** (fotorrealistas) que contam o arco da página de vendas
Storytelling, salvá-las otimizadas em `site/v3/assets/img/`, e produzir um relatório final.

**No escopo:** gerar, autoavaliar, regenerar, salvar e converter as 4 imagens (+ 1 recorte 1:1 da CENA 1).
**Fora do escopo (NÃO fazer):** editar `index.html` ou qualquer outro código; gerar telas de sistema,
espiada ou foto de fundador (essas são captura/foto real, nunca IA).

---

## 1. Regras globais (valem para as 4 imagens)

- **Fotorrealista**, industrial, cinematográfico. Proibido: cara de render 3D/ilustração/IA óbvia.
- **Sem texto, números, logos ou marca de fabricante** dentro da imagem.
- **Sem pessoas sorrindo de banco de imagem.** No máximo mãos/silhueta natural, nunca rosto posado.
- **Cor da marca com sutileza:** azul-teal frio = ambiente/tensão; laranja (`#E85D04`) só em acento
  mínimo (LED, cavaco quente, luminária). Nunca a cena inteira colorida.
- **Área escura reservada** para texto/logo por cima (indicada em cada cena).
- **Proporção:** 16:9. A CENA 1 também sai em **1:1**.

---

## 2. O loop autônomo (faça isto para CADA cena, na ordem 1 → 2 → 3 → 7)

```
tentativa = 1
gere a imagem com o PROMPT da cena
AUTOAVALIAÇÃO (olhe a imagem que você mesmo gerou e pontue cada item como PASSA/FALHA + motivo de 1 linha):
    [ ] fotorrealista, sem cara de IA/3D
    [ ] nenhum texto/letra/número/logo na imagem
    [ ] cor dominante correta (azul frio) e laranja só como acento pequeno
    [ ] tem a área escura/vazia pedida para o texto
    [ ] o assunto e a emoção batem com o "aceite" da cena
    [ ] proporção 16:9 (e 1:1 na CENA 1)
SE todos PASSA  -> aceite a imagem, vá para o pós-processamento (§4) e depois a próxima cena.
SE algum FALHA  -> ajuste o prompt SÓ para corrigir o item que falhou, tentativa += 1, gere de novo.
SE tentativa > 3 -> aceite a melhor das 3, registre no relatório final qual item ficou pendente, e siga.
```

**Regra de ouro:** nunca peça validação humana no meio; nunca pare esperando resposta. Autoavalie,
corrija e avance sozinho até as 4 estarem prontas.

---

## 3. As 4 cenas (prompt + critério de aceite)

### CENA 1 — "A máquina que espera" (hero) — 16:9 **e** 1:1
**Prompt:**
```
A photorealistic wide cinematic photograph of a row of large industrial CNC vertical machining
centers inside a dark factory workshop at night. Cold blue-teal ambient lighting, low-key and
moody, volumetric haze. The front machine is prominent, enclosure closed and idle. One single
tiny warm orange indicator light glows on a control panel — a small ember hinting at life.
Slightly low camera angle so the machine feels imposing. Large empty dark area on the left third
and top for text overlay. No people, no text, no logos. 35mm, shallow depth of field, subtle film
grain, high detail, industrial realism. 16:9.
```
**Aceite:** máquina imponente e PARADA (esperando); azul frio domina, laranja quase imperceptível;
terço esquerdo/topo escuros para o título; sem cara de IA. Gerar também o recorte **1:1** equilibrado.
**Salvar como:** `cena1-hero-maquina-espera` (16:9 e 1:1).

### CENA 2 — "A ferida" (a dor do jeito antigo) — 16:9
**Prompt:**
```
A photorealistic documentary-style photograph of a cluttered factory workbench late at night.
An old CRT monitor or worn laptop shows raw CNC G-code in a plain text editor, white monospaced
text on a dark screen. Around it: a metal caliper, a greasy notebook with handwritten notes, a
paper process sheet. A low amber desk lamp casts warm tired light against cold blue shadows. In
the blurred background, the cold silhouette of a CNC machine. Only hands or a shadowed figure at
most, no visible smiling face. Gritty industrial realism, end-of-shift fatigue mood, shallow
depth of field, 35mm, no added text or logos beyond the code on screen. 16:9.
```
**Aceite:** transmite cansaço/peso; contraste quente (luminária) × frio (máquina); o setup parece
"jeito antigo" precário, não app moderno; sem sorriso de stock.
**Salvar como:** `cena2-dor-bancada-antiga`.

### CENA 3 — "O custo" (a conta do parado) — 16:9
**Prompt:**
```
A photorealistic extreme close-up macro photograph of a CNC spindle and end mill cutting into
steel. Bright hot metal chips flying, fine coolant mist. Cold desaturated industrial base tones,
with the warm orange glow of hot friction and incandescent chips as the only accent. Dramatic rim
light. Half of the frame is a deep dark background reserved for overlay text. High-speed machining
energy, sharp focus on the cutting point, shallow depth of field, high detail, no text or logos. 16:9.
```
**Aceite:** urgência/custo; base fria + laranja só no cavaco quente; metade escura para o número.
**Salvar como:** `cena3-custo-fresa-cortando`.

### CENA 7 — "O retorno" (a máquina volta a rodar) — 16:9
**Prompt:**
```
A photorealistic interior view inside a CNC machine, calm and resolved mood. A blue precision vise
holds a cleanly finished metal part; an end mill rests above; clean coolant, tidy setup. Cold blue
lighting, now calm rather than tense, with a soft balanced warm orange breath of light. Closed,
organized framing with a generous dark empty area for a white logo and a button overlay. Industrial
close-up, high detail, 35mm, no text or logos. 16:9.
```
**Aceite:** alívio/ordem (oposto da CENA 1); azul calmo + respiro laranja equilibrado; área escura
para o logo; sem caos de cavaco (isso é a CENA 3).
**Salvar como:** `cena7-retorno-maquina-rodando`.

---

## 4. Pós-processamento de cada imagem aceita

Ao aceitar uma imagem:
1. Salve o original em alta resolução (16:9 ≈ 1600×900; o 1:1 da CENA 1 ≈ 1200×1200).
2. Converta para **WebP q82** em dois tamanhos: **@2x** (resolução nativa) e **@1x** (50% do lado).
   Use o terminal do Antigravity. Exemplo em Python (Pillow):
   ```python
   from PIL import Image
   im = Image.open("cena1-hero-maquina-espera.png")
   im.save("cena1-hero-maquina-espera@2x.webp", "WEBP", quality=82)
   w, h = im.size
   im.resize((w//2, h//2)).save("cena1-hero-maquina-espera@1x.webp", "WEBP", quality=82)
   ```
   (Se preferir `cwebp`, equivalente. Se nenhuma lib existir, instale Pillow: `pip install pillow`.)
3. Coloque os `.webp` finais em `site/v3/assets/img/`.

Repita para as 4 cenas (CENA 1 gera 4 arquivos: 16:9 @2x/@1x + 1:1 @2x/@1x; as demais, 2 cada).

---

## 5. Relatório final (única entrega ao Mestre)

Quando as 4 estiverem prontas e salvas, escreva um resumo curto:
- Lista dos arquivos gerados em `site/v3/assets/img/` (nome + tamanho).
- Para cada cena: quantas tentativas precisou e o resultado da autoavaliação final.
- Qualquer item que ficou "pendente" (aceito na 3ª tentativa sem passar 100%).
- **Não** edite `index.html` — apenas avise que as imagens estão prontas para serem ligadas depois.

---

## 6. Comando único para o Mestre iniciar (cole no Antigravity)

```
Leia o arquivo docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/18-PIPELINE-IMAGENS-AUTONOMO.md e
execute-o do início ao fim de forma AUTÔNOMA, sem parar para me perguntar nada.

Gere as 4 imagens na ordem (CENA 1, 2, 3, 7). Para cada uma: gere com Nano Banana Pro, depois OLHE a
imagem e autoavalie pelo checklist do documento; se falhar algum item, ajuste o prompt e regenere
(até 3 tentativas); quando passar, salve e converta para WebP @2x/@1x em site/v3/assets/img/ com os
nomes indicados. Não edite index.html. Ao final, me entregue só o relatório da seção 5.

Use um modelo forte (Gemini 3 Pro). Comece agora pela CENA 1.
```

---

## 7. Modelo recomendado
Para a autoavaliação por visão funcionar bem, rode com **Gemini 3 Pro** (não Flash) — Flash tende a
aceitar imagem ruim. A geração em si é sempre Nano Banana Pro.
