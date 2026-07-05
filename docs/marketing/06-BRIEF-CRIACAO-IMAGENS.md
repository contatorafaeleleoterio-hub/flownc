# BRIEF-CRIACAO-IMAGENS.md — Briefing Canônico de Mídias e Geração de Imagens

> **Versão:** v1.0 (Lançamento v4.0.0)  
> **Data:** 2026-07-05  
> **Origem:** PLANO-03-IMAGENS.md  
> **Status:** Ativo / Disponível para Geração

---

## 1. Diretriz de Honestidade e Orçamento de Performance (Regras de Ouro)

Este documento atua como o manual executivo e hub único para a produção e otimização de todas as mídias da landing page v2 (`site/v2/`) e campanhas promocionais do FlowNC.

> [!IMPORTANT]
> **A REGRA DE HONESTIDADE VISUAL B2B:**  
> Imagens geradas por Inteligência Artificial ou renderizações conceituais **NUNCA** poderão ser utilizadas para representar o produto real (telas do app, código G-code, painéis internos ou capturas de tela) nem para depoimentos de clientes.  
> - **Screenshots do Produto (Categoria A):** Devem ser capturas de tela 100% reais obtidas diretamente da execução do aplicativo no Windows, seguindo as diretrizes de dados realistas e molduras do [03-SPEC-IMAGENS.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/03-SPEC-IMAGENS.md).  
> - **Atmosfera IA (Categoria B):** Prompts de Inteligência Artificial servem exclusivamente para gerar **fundos industriais**, texturas, bandas de transição visual e criativos conceituais de campanha. Devem carregar a restrição explícita de não gerar telas, textos ou humanos.

### Orçamento de Peso de Ativos (DoD de Performance):
Toda imagem integrada deve ser convertida para **WebP** (qualidade 80) e cumprir a meta de peso para não comprometer o LCP da página:
* **Backgrounds de Seção (ATM-01/03):** $\le$ 150 KB (@1x) · $\le$ 250 KB (@2x)
* **Bandas de Transição (ATM-02):** $\le$ 100 KB (@1x) · $\le$ 180 KB (@2x)
* **OG Image (MKT-01):** $\le$ 80 KB (WebP) · Fallback JPEG $\le$ 100 KB
* **Cards e Ilustrações:** $\le$ 80 KB (@1x) · $\le$ 120 KB (@2x)

---

## 2. Categoria A — Capturas Reais do App (screenshots)

*Para estas mídias, não utilize geradores de IA. Roteiros de captura e dados de exibição estão especificados em [03-SPEC-IMAGENS.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/03-SPEC-IMAGENS.md).*

1. **📷 HERO-01 / HERO-01b (Vitrine Principal):** Edições em Lote prontas para gravação (tema claro — padrão do app, dark mode é roadmap; lista de programas industriais com chips laranja e botão Executar ativo).
2. **📷 SOL-01 (Zoom Pilar 1):** Recorte em zoom mostrando a regra aplicada de substituição e os chips rápidos (`M08 ➔ M07`).
3. **📷 SOL-02 (Zoom Pilar 2):** Relatório de auditoria e conformidade exibindo o badge vermelho de conflito e o texto de progresso.
4. **📷 SOL-03 (Zoom Pilar 3):** Visão aproximada do Editor 2D com destaque sintático nas coordenadas (G azul, M laranja, etc.).
5. **📷 SOL-04 (Zoom Pilar 4):** Seletor de máquina ativo carregando a biblioteca do torno ou centro de usinagem selecionado.

---

## 3. Categoria B — Fichas e Prompts para Imagens de Atmosfera (IA)

As imagens conceituais de fundo devem ser geradas pelo Mestre e seguir as fichas de prompt abaixo para manter a coerência estética de luz fria (5000K–6500K) e tons contrastados do Design System.

---

### 🎨 ATM-01 — Fundo Hero Industrial
* **Seção de Destino:** `site/v2/index.html` (Fundo da Seção Hero)
* **Proporção:** 16:9
* **Resoluções:** 1920×1080 (@1x) · 2560×1440 (@2x)
* **Formato:** WebP (qualidade 80)
* **Estilo:** Luz fria de LED, azul técnico, profundidade de campo rasa e máquina CNC desfocada em segundo plano.
* **Prompt para colar (Midjourney / Flux / DALL-E 3):**
  ```text
  Cinematic wide shot of a modern, ultra-clean CNC machine shop interior, high-tech industrial manufacturing facility, dark slate and deep blue ambient lighting (accent color #2E6BE6), precision metalworking machines softly blurred in the background, cool 6000K LED overhead lights casting crisp shadows, sleek brushed-metal surfaces, no humans, no text, no screens, professional architectural photography, 8K resolution, photorealistic, atmospheric depth of field, shallow focus on foreground machine bed. --ar 16:9 --style raw --v 6.0
  ```

---

### 🎨 ATM-02 — Fundo da Banda Divisória (Spindle e Faíscas)
* **Seção de Destino:** `site/v2/index.html` (Divisor de Seções no meio da página)
* **Proporção:** 21:9 (horizontal estreita)
* **Resoluções:** 1920×450 (@1x) · 2560×600 (@2x)
* **Formato:** WebP (qualidade 80)
* **Estilo:** Close-up macro dramático, faíscas metálicas, spindles rotativos, iluminação de contraste azul e laranja.
* **Prompt para colar (Midjourney / Flux / DALL-E 3):**
  ```text
  Close-up photorealistic shot of glowing sparks and warm orange light flying off a steel block being machined by a CNC spindle, dark industrial background, cool blue ambient backlighting, metal shavings and coolant droplets frozen in mid-air, high-speed shutter speed, macro photography, dramatic metallic texture, high-tech engineering feel, no text, no screens, no humans, cinematic depth of field, focused on the point of contact. --ar 21:9 --style raw --v 6.0
  ```

---

### 🎨 ATM-03 — Fundo do Fechamento / CTA Final
* **Seção de Destino:** `site/v2/index.html` (Background do formulário de download inferior)
* **Proporção:** 16:9
* **Resoluções:** 1920×1080 (@1x)
* **Formato:** WebP (qualidade 80)
* **Estilo:** Rotação de fuso em alta velocidade, névoa metálica, luz azulada, visual de precisão.
* **Prompt para colar (Midjourney / Flux / DALL-E 3):**
  ```text
  Abstract cinematic macro photography of a high-speed metal lathe spindle rotating, glowing coolant mist and blue LED lighting reflection, metallic reflections on dark slate and steel surfaces, sharp focus on precision chuck, background industrial machine softly out of focus, gritty but clean manufacturing aesthetic, dark atmosphere, no text, no screens, no humans. --ar 16:9 --style raw --v 6.0
  ```

---

### 🎨 MKT-01 — Imagem de Compartilhamento Social (OG Image)
* **Destino:** Tag `<meta property="og:image">`
* **Proporção:** 1.91:1
* **Resoluções:** 1200×630 (@1x)
* **Formato:** Par WebP e fallback JPEG
* **Estilo:** Grid computacional com realce azul corporativo e laranja de alta conversão.
* **Prompt para colar (Midjourney / Flux / DALL-E 3):**
  ```text
  Professional high-tech brand cover banner for a CNC software launch, dark blue and dark slate background (#141C26), a glowing warm orange accent gear (#E85D04) interacting with a precision metallic spindle, abstract computational grid overlay, cinematic overhead lighting with cool blue tone, minimal modern industrial design, clean and expensive developer tool aesthetic, no humans, no text, no screens. --ar 1.91:1 --v 6.0
  ```

---

### 🎨 MKT-02 — Criativo de Anúncio / Banner Promocional
* **Destino:** Campanhas publicitárias e criativos promocionais.
* **Proporção:** 16:9
* **Resoluções:** 1200×628 (@1x)
* **Formato:** WebP (qualidade 80)
* **Estilo:** Fundo metálico com fluxo de dados abstrato, usinagem industrial de fuso, alto contraste.
* **Prompt para colar (Midjourney / Flux / DALL-E 3):**
  ```text
  Dual composition concept banner: on the left side, dark brushed metal panel texture with abstract glowing data streams; on the right side, sharp macro shot of a precise metal part being cut on a CNC machine with flying sparks and blue LED highlights, high contrast, clean premium industrial look, no text, no humans. --ar 16:9 --v 6.0
  ```
