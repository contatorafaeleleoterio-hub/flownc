# Plano 03 — Especificação de Brief & Geração de Imagens Profissionais

> **Alvos Produzidos:** `docs/marketing/06-BRIEF-CRIACAO-IMAGENS.md` e ativos otimizados em `site/assets/img/`
> **Contrato Base:** `docs/marketing/03-SPEC-IMAGENS.md`
> **Status:** Pronto para Execução (Em Paralelo às Frentes P1 e P2)
> **Revisão v1.1 (2026-07-04):** alinhado à decisão do P1 — cores nos prompts e overlays trocadas da paleta HSL descartada (`#3B82F6/#F97316/#0F172A`) para a **paleta real do DS** (azul `#2E6BE6` · laranja `#E85D04` · superfície escura `#141C26`, o `--surface-dark` do `02-DS-PAGINA.html`); tipografia "Inter" → **IBM Plex Sans**. Categoria A corrigida contra o `03-SPEC-IMAGENS.md` real (grep): SOL-02 = relatório de auditoria (Pilar 2), SOL-03 = Editor 2D (Pilar 3), **SOL-04 = seletor de máquina/biblioteca (Pilar 4, faltava no plano)**; ROI-01 é gráfico HTML/CSS inline (não é imagem). Referência fantasma "DS §06" removida. Destino padronizado: `site/v2/assets/img/` (sandbox do P2).

---

## 1. Objetivo e Estratégia Mista de Mídias

Atualmente, a documentação canônica de imagens (`docs/marketing/03-SPEC-IMAGENS.md`) cobre com excelência as diretrizes para **capturas reais de tela do aplicativo** (screenshots funcionais do painel no Windows). No entanto, uma página de vendas de alta conversão e campanhas de marketing B2B exigem também **ativos visuais de atmosfera industrial**, fundos de transição, capas para redes sociais e criativos de anúncio.

O objetivo deste plano é produzir o documento acionável **`docs/marketing/06-BRIEF-CRIACAO-IMAGENS.md`**, fornecendo um conjunto de fichas técnicas completas com **prompts prontos para colar** na ferramenta de geração de imagens do Mestre (Midjourney, DALL-E 3, Flux, etc.), além de orquestrar o recebimento, otimização (WebP) e integração desses ativos ao ecossistema do FlowNC.

### Nota de Honestidade e Limite de Uso de IA (Regra de Ouro):
> **INVIOLÁVEL:** Imagens geradas por Inteligência Artificial ou ferramentas de renderização artística **NUNCA** poderão ser utilizadas para representar a interface do software, telas do produto, códigos G-code usinados ou depoimentos/pessoas gerando falsa prova social.
> - **Uso Permitido para IA:** Apenas para criar **atmosfera industrial**, fundos texturizados (cavacos metálicos, faíscas de usinagem, spindles em alta rotação, luz fria de fábrica), bandas de transição visual, capas de OG Image e criativos conceituais de anúncio.
> - **Screenshots do Produto:** São obrigatoriamente **capturas reais** do app no Windows, seguindo estritamente as fichas já prontas de `03-SPEC-IMAGENS.md`.

---

## 2. Inventário e Separação de Categorias de Imagens

O brief estruturará as mídias em duas categorias diametralmente separadas para evitar qualquer confusão durante a produção:

### Categoria A — Capturas Reais do App (Especificadas em `03-SPEC-IMAGENS.md`)
*Estas mídias não levam prompt de IA. O brief apenas referencia sua obrigatoriedade e linka para a ficha técnica de captura real no Windows.*
- **HERO-01 / HERO-01b:** Visão geral do Lote e vídeo-loop em movimento do compositor central.
- **SOL-01:** Recorte em zoom na montagem de regra de substituição e chips interativos (Pilar 1 — troca `M08 → M07`).
- **SOL-02:** Relatório de auditoria/conferência com badge âmbar de conflito e texto "30 de 30 programas alterados" legível (Pilar 2).
- **SOL-03:** Editor 2D com realce de sintaxe por família (G azul, M laranja, coordenadas verde) nítido no crop (Pilar 3).
- **SOL-04:** Seletor de máquina no topo + biblioteca isolada por máquina visível no frame (Pilar 4).
- **ROI-01 / ROI-02:** ROI-01 é gráfico de barras em HTML/CSS puro (inline, não é bitmap); ROI-02 é ícone SVG de spindle/engrenagem.

### Categoria B — Artes e Fotos de Atmosfera (Geradas pelo Mestre via IA/External Tool)
*Estas mídias recebem fichas completas com proporção, resolução, **tamanho máximo**, **formato de saída** e prompt pronto para copiar e colar, seguindo as diretrizes de luz fria, contraste e overlay do Design System.*

---

#### ATM-01 — Fundo Hero Industrial
- **Seção de Destino:** `site/v2/index.html` (Background da Seção Hero)
- **Proporção:** 16:9
- **Resolução:** 1920×1080 (@1x) · 2560×1440 (@2x)
- **Tamanho máximo:** 150 KB (@1x) · 250 KB (@2x)
- **Formato:** WebP (qualidade 80)
- **Diretriz de Estilo (paleta DS):** Luz fria (5000K–6500K), paleta dominada por cinzas-ardósia e azuis escuros, contraste elevado, preparado para receber overlay escuro (`rgba(20,28,38,0.85)` — derivado de `--surface-dark #141C26`).
- **Limitação de Uso (Honestidade):** Fundo puramente atmosférico. Proibida a exibição de painéis, telas ou textos simulados.
- **Prompt:**
  > `"Cinematic wide shot of a modern, ultra-clean CNC machine shop interior, high-tech industrial manufacturing facility, dark slate and deep blue ambient lighting (accent color #2E6BE6), precision metalworking machines softly blurred in the background, cool 6000K LED overhead lights casting crisp shadows, sleek brushed-metal surfaces, no humans, no text, no screens, professional architectural photography, 8K resolution, photorealistic, atmospheric depth of field, shallow focus on foreground machine bed. --ar 16:9 --style raw --v 6.0"`

---

#### ATM-02 — Banda de Transição (Cavaco & Metal)
- **Seção de Destino:** `site/v2/index.html` (Divider entre seções Dores → Solução)
- **Proporção:** 21:9 (ultrawide strip)
- **Resolução:** 1920×480 (@1x) · 2560×640 (@2x)
- **Tamanho máximo:** 100 KB (@1x) · 180 KB (@2x)
- **Formato:** WebP (qualidade 80)
- **Diretriz de Estilo:** Macro industrial, foco em textura metálica, brilho em aço inox/alumínio, sem elementos humanos.
- **Prompt:**
  > `"Extreme close-up macro photography of freshly machined aluminum metal shavings and spiral chips on a CNC lathe bed, sharp metallic curls catching cool blue-orange accent light (#E85D04 highlights), shallow depth of field, brushed steel surface texture, industrial precision atmosphere, no humans, no text, professional product photography, 8K resolution, photorealistic, clean background. --ar 21:9 --style raw --v 6.0"`

---

#### ATM-03 — Fechamento / "Máquina Rodando"
- **Seção de Destino:** `site/v2/index.html` (Background do Bloco de CTA Final / Fechamento)
- **Proporção:** 16:9
- **Resolução:** 1920×1080 (@1x) · 2560×1440 (@2x)
- **Tamanho máximo:** 150 KB (@1x) · 250 KB (@2x)
- **Formato:** WebP (qualidade 80)
- **Diretriz de Estilo:** Dinamismo industrial em alta rotação, jato de refrigerante, movimento congelado, sem pessoas.
- **Prompt:**
  > `"Dynamic close-up of a CNC machining center spindle at high RPM cutting into a solid steel workpiece, coolant fluid jet spraying in a precise stream, frozen motion photography, sparks and mist illuminated by cool workshop LED lights (6000K color temperature), dark industrial background #141C26, no humans visible, ultra-sharp focus on cutting tool engagement point, professional industrial photography, 8K resolution, photorealistic. --ar 16:9 --style raw --v 6.0"`

---

#### MKT-01 — OG Image Canônica (Redes Sociais)
- **Seção de Destino:** Meta tag `og:image` no `<head>` de `site/v2/index.html`
- **Proporção:** ~1.91:1 (padrão Open Graph)
- **Resolução:** 1200×630
- **Tamanho máximo:** 80 KB
- **Formato:** WebP (qualidade 80) com fallback JPEG para plataformas sem suporte WebP
- **Diretriz de Estilo:** Fundo industrial escuro com logo FlowNC centralizada, tipografia IBM Plex Sans Bold, gradiente sutil de profundidade. **Preferência: montar com a logo real (`site/assets/img/logo_flownc.png`) sobre fundo gerado** — IA não reproduz a wordmark oficial com fidelidade.
- **Prompt (apenas o fundo; logo e texto aplicados depois em edição):**
  > `"Professional Open Graph social media card background, dark industrial gradient (#141C26 to #1E2A38), subtle blue accent glow (#2E6BE6), subtle metallic texture overlay, premium tech branding feel, no humans, no screenshots, no text, no logos, sharp quality, 1200x630 pixels exact, editorial design. --ar 1.91:1 --style raw --v 6.0"`

---

#### MKT-02 — Criativos de Anúncio ("Máquina Rodando Sem Parar")
- **Seção de Destino:** Campanhas LinkedIn Ads / Google Ads (não integrado ao site)
- **Proporção:** 1:1 (feed social) e 4:5 (stories/vertical)
- **Resolução:** 1080×1080 (1:1) · 1080×1350 (4:5)
- **Tamanho máximo:** 120 KB por peça
- **Formato:** WebP (qualidade 80) para web · JPEG (qualidade 85) para upload em plataformas sem suporte WebP
- **Diretriz de Estilo:** Angulo editorial "o turno acabou, a máquina continua", composição cinematográfica, hierarquia tipográfica clara.
- **Prompt (1:1 Feed):**
  > `"Cinematic aerial view of a modern CNC factory floor at night, machines running autonomously with green status lights, empty operator stations, warm-cool contrast lighting (blue LEDs #2E6BE6 + orange safety lamps #E85D04), sense of automated precision and reliability, no humans, clean organized workshop, professional industrial photography, moody atmospheric, 8K resolution, photorealistic. --ar 1:1 --style raw --v 6.0"`
- **Prompt (4:5 Vertical):**
  > `"Vertical portrait composition of a lone CNC vertical machining center running in a dimly lit modern factory at night, green power indicators glowing, coolant system active, deep blue ambient lighting #2E6BE6, dramatic chiaroscuro shadows, sense of unattended overnight production, no humans, premium industrial photography, 8K resolution, photorealistic, cinematic mood. --ar 4:5 --style raw --v 6.0"`

---

## 3. Estrutura do Arquivo `06-BRIEF-CRIACAO-IMAGENS.md`

Cada imagem da Categoria B será apresentada no brief no seguinte formato padronizado:

```markdown
### [ID DA FICHA: ex. ATM-01] — Título Descritivo da Imagem
- **Seção de Destino:** `site/v2/index.html` (Background da Seção X)
- **Proporção:** 16:9
- **Resolução:** 1920×1080 (@1x) · 2560×1440 (@2x)
- **Tamanho máximo:** 150 KB (@1x) · 250 KB (@2x)
- **Formato:** WebP (qualidade 80)
- **Diretriz de Estilo (paleta DS):** Luz fria (5000K–6500K), paleta dominada por
  cinzas-ardósia e azuis escuros, contraste elevado, preparado para receber
  overlay escuro (`rgba(20,28,38,0.85)` — de `--surface-dark #141C26`).
- **Limitação de Uso (Honestidade):** Fundo puramente atmosférico. Proibida
  a exibição de painéis, telas ou textos simulados.

#### 📋 Prompt Pronto para Copiar (Midjourney / Flux / DALL-E 3):
> `"Hero banner com fundo gradiente azul escuro #141C26,
> acento azul #2E6BE6, sem texto nem telas simuladas, ...descritivo completo...
> --ar 16:9 --style raw --v 6.0"`

#### ⚙️ Processamento Pós-Geração:
1. Converter para WebP qualidade 80 via Pillow/CLI.
2. Gerar versão @1x (1920×1080) e @2x (2560×1440).
3. Validar peso: @1x ≤ 150 KB, @2x ≤ 250 KB.
4. Nomear: `fundo-hero-industrial@1x.webp`, `fundo-hero-industrial@2x.webp`.
5. Destino: `site/v2/assets/img/`.
```

> **Regra de Performance:** Nenhuma imagem será aceita no Gate de aprovação se exceder o tamanho máximo definido na ficha. Em caso de estouro, recomprimir com qualidade 75 ou reduzir resolução em 10% até atingir o limite.

---

## 4. Detalhamento das Sessões de Execução (Atômicas)

### Sessão S1 — Inventário Completo de Slots do Site v2 e Marketing
- **Objetivo:** Mapear todos os espaços visuais requeridos pela nova arquitetura da Página de Vendas v2 (`site/v2/`) e campanhas de lançamento, definindo IDs únicos e dimensões exatas.
- **Arquivos-chave:** `docs/marketing/03-SPEC-IMAGENS.md`, `site/index.html` (para referência de seções).
- **Ações:**
  1. Listar todos os slots de imagem do site v2 (Hero, Pilares 1/2/3, ROI, Fechamento, OG Image).
  2. Classificar cada slot na Categoria A (Captura Real) ou Categoria B (Atmosfera IA).
  3. Definir as resoluções de saída necessárias para retina display (@2x e @1x) e proporções de aspecto (16:9, 4:3, 1:1, 1200x630).
- **Critério de Conclusão Mensurável:** Inventário em tabela 100% preenchido no relatório da sessão, sem nenhum slot de imagem órfão ou com método de produção indefinido.
- **Gate de Aprovação:** Apresentar tabela e aguardar "pode seguir" do Mestre.

### Sessão S2 — Redação e Criação do `06-BRIEF-CRIACAO-IMAGENS.md`
- **Objetivo:** Escrever o documento canônico `docs/marketing/06-BRIEF-CRIACAO-IMAGENS.md` com todas as fichas técnicas e prompts prontos em inglês/português otimizados para os melhores motores de IA atual.
- **Arquivos-chave:** `docs/marketing/06-BRIEF-CRIACAO-IMAGENS.md` (novo), `docs/_canonico/03-DESIGN-SYSTEM.html` (paleta) e `docs/marketing/03-SPEC-IMAGENS.md` (diretrizes gerais de estilo/moldura).
- **Ações:**
  1. Redigir o cabeçalho explicativo reforçando a Regra de Honestidade e as duas categorias de produção.
  2. Escrever as fichas técnicas completas para ATM-01, ATM-02, ATM-03, MKT-01 e MKT-02, calibrando os prompts com palavras-chave de iluminação industrial fria, precisão metálica e ausência de elementos falsos.
  3. Referenciar explicitamente as fichas da Categoria A para que o documento funcione como um hub único de produção visual.
- **Critério de Conclusão Mensurável:** O arquivo `06-BRIEF-CRIACAO-IMAGENS.md` é criado e verificado, contendo blocos de código formatados com prompts prontos para cópia com um clique no chat.
- **Gate de Aprovação:** Entregar o arquivo para o Mestre gerar as imagens em sua ferramenta preferida e aguardar o retorno ("imagens geradas / pode seguir").

### Sessão S3 — Recebimento, Processamento e Otimização WebP
- **Objetivo:** Receber os arquivos brutos gerados pelo Mestre e as capturas de tela reais, convertendo-os para o padrão WebP de alta performance nas resoluções canônicas (@2x e @1x), validando que **todos atendem ao orçamento de peso por ficha**.
- **Arquivos-chave:** Pasta local temporária de recebimento de ativos, `site/v2/assets/img/` (destino único enquanto o v2 está em sandbox; os ativos vão à raiz junto com a Troca Atômica do P2/S8).
- **Ações:**
  1. Conferir se as imagens recebidas cumprem os critérios de iluminação e honestidade (sem textos deformados ou telas falsas).
  2. Renomear os arquivos seguindo a convenção estrita: `fundo-hero-industrial@2x.webp`, `fundo-hero-industrial@1x.webp`, `og-image-flownc.webp`, etc.
  3. Converter e comprimir via ferramentas locais/Python (PIL/Pillow ou CLI `cwebp`) para formato `.webp` com qualidade de compressão 80%, validando os limites:
     | Tipo | @1x Máximo | @2x Máximo |
     | :--- | :--- | :--- |
     | Background (ATM-01/03) | 150 KB | 250 KB |
     | Banda/Strip (ATM-02) | 100 KB | 180 KB |
     | OG Image (MKT-01) | 80 KB | N/A |
     | Criativos (MKT-02) | 120 KB | N/A |
     | Cards e Ilustrações | 80 KB | 120 KB |
  4. Se a imagem exceder o limite após compressão a qualidade 80, reduzir para qualidade 75 e/ou diminuir resolução em 10% iterativamente.
  5. Gerar versão JPEG fallback (qualidade 85) apenas para `MKT-01` (OG Image), pois algumas plataformas sociais não suportam WebP.
- **Critério de Conclusão Mensurável:** Todos os pares de imagem (@2x e @1x) estão salvos no diretório de ativos do site, com pesos dentro do orçamento definido nas fichas, qualidade visual impecável e sem artefatos de compressão agressiva.
- **Gate de Aprovação:** Reportar tabela de pesos finais e aguardar "pode seguir" do Mestre.

### Sessão S4 — Integração no Site v2 e Atualização de Contratos
- **Objetivo:** Injetar os caminhos dos novos ativos otimizados no código da Página de Vendas v2 (`site/v2/index.html` e `mobile.html`) e registrar a conclusão da produção em `03-SPEC-IMAGENS.md`.
- **Arquivos-chave:** `site/v2/index.html`, `site/v2/style.css`, `docs/marketing/03-SPEC-IMAGENS.md`.
- **Ações:**
  1. Atualizar as tags `<img>` em `site/v2/` com atributos `srcset` (apontando para @2x e @1x) e dimensões explícitas (`width` e `height`) para prevenir Layout Shift.
  2. Configurar os fundos atmosféricos no CSS via variáveis ou background-image com overlay de proteção de contraste.
  3. Atualizar o status das fichas em `03-SPEC-IMAGENS.md` para ✅ **Produzido e Implementado**.
- **Critério de Conclusão Mensurável:** O site v2 carrega instantaneamente exibindo todas as novas imagens com nitidez retina, sem links quebrados, com LCP otimizado e contratos de marketing em perfeita sincronia.
- **Gate de Aprovação Final P3:** Apresentar relatório de conclusão da frente visual e liberar o avanço final da página v2.

---

## 5. Plano de Verificação e Definição de Pronto (DoD)

1. **Conferência de Separação de Categorias:** Garantir que nenhuma imagem gerada por IA (Categoria B) esteja sendo exibida em slots destinados a capturas funcionais do software (Categoria A).
2. **Auditoria de Formato e Peso:**
   | Verificação | Critério de Aceitação |
   | :--- | :--- |
   | Formato | 100% dos arquivos web em `.webp` (exceto fallback JPEG para OG Image). |
   | Peso — Backgrounds (@1x) | ≤ 150 KB por arquivo. |
   | Peso — Backgrounds (@2x) | ≤ 250 KB por arquivo. |
   | Peso — Bandas/Strips (@1x) | ≤ 100 KB por arquivo. |
   | Peso — OG Image | ≤ 80 KB (WebP) + fallback JPEG ≤ 100 KB. |
   | Peso — Criativos de anúncio | ≤ 120 KB por peça. |
   | Peso — Cards e ilustrações | ≤ 80 KB por arquivo. |
   | Qualidade de compressão | WebP qualidade 80 (reduzir para 75 se necessário). |
3. **Teste de Responsividade e Retina:** Verificar no navegador se o atributo `srcset` serve a versão `@1x` para telas normais e `@2x` para monitores high-DPI/Retina de forma automática.
4. **Inspeção Visual de Overlay:** Confirmar que fundos industriais aplicados no Hero ou no Fechamento possuem camada de contraste escura suficiente (`rgba(20,28,38,0.85)` ou superior) para garantir leitura de texto com razão WCAG ≥4.9:1.
5. **Validação de Prompt vs. Resultado:** Cada imagem recebida deve ser comparada visualmente com o prompt da ficha para confirmar aderência à diretriz de estilo (iluminação, ausência de pessoas, ausência de telas/textos falsos).
6. **Consistência de Nomenclatura:** Todos os arquivos seguem o padrão `[descritivo-kebab-case]@[escala].webp` sem caracteres especiais, acentos ou espaços.
