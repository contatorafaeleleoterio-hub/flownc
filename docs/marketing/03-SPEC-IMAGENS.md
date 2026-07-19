# SPEC-IMAGENS.md — Especificação Visual e Criativa da Página de Vendas FlowNC

> **Versão:** 2.0 · 2026-07-04 — **CONTRATO CANÔNICO E INVENTÁRIO DE IMAGENS DO SITE.**
> **Estratégia:** Versão C Híbrida — Ângulo ★ "Máquina rodando sem parar" + Visual Moderno (Editor 2D / Estabilidade).
> **Status:** Sincronizado com o Plano de Melhorias e Auditoria Visual B2B (`docs/PLANEJAMENTO/PLANO-MELHORIAS-PAGINA-VENDAS.md`).
> **Objetivo:** Ficha técnica executável para cada recurso visual da landing page (desktop e mobile), conectando a copy (`01-COPY-PAGINA.md`) aos tokens do Design System (`02-DS-PAGINA.md`).

---

## 1. Mapa de Imagens por Seção (Resumo Geral)

| Local no HTML | ID Canônico | Status | O que a imagem deve mostrar | Tipo | Por que |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `section#inicio .hero-showcase` | **HERO-01** | Manter | Tela de Edições em Lote, **tema claro (único tema do app hoje; dark mode = roadmap)**, com dados reais de G-code e pelo menos 2-3 chips de alteração visíveis. | Screenshot real | É a primeira coisa que o visitante vê depois do headline — precisa provar a promessa na hora. |
| `section#inicio` (ao lado/subst.) | **HERO-01b** | **Novo** | Loop de 4-6s, mudo, sem controles: chip de alteração aparecendo em tempo real conforme a troca é montada. | GIF/vídeo curto | Movimento converte muito mais que print estático em B2B (reduz ceticismo técnico). |
| `section#problema .pain-grid` | **DOR-01 a 04** | Manter (3) / **Trocar (1)** | Ícones lineares (relógio, ciclo, raio) ficam. O da "Torre de Babel" (bolha de chat) é trocado por ícone de "shuffle/incompatibilidade". | SVG inline | O ícone antigo de chat não reforçava a metáfora de dialetos incompatíveis entre máquinas. |
| `section#solucao` (Pilar 1) | **SOL-01** | **Novo** | Crop mais fechado que o Hero, mostrando especificamente a troca `M08 → M07` mencionada no texto "Na prática" (1:1). | Screenshot real | Hoje reaproveita o HERO-01 idêntico — visitante via a mesma imagem 2x nas primeiras rolagens. |
| `section#solucao` (Pilar 2) | **SOL-02** | Manter | Relatório de conferência: confirmar que o badge âmbar de conflito E o texto *"30 de 30 programas alterados"* apareçam legíveis no crop. | Screenshot real | A imagem precisa provar a afirmação específica do texto, não só "parecer" um relatório. |
| `section#solucao` (Pilar 3) | **SOL-03** | Manter | Editor 2D: confirmar que as cores por família (G azul, M laranja, coordenadas verde) estão nítidas no crop. | Screenshot real | É o diferencial mais visual do produto; se o crop for muito distante, a cor semântica some. |
| `section#solucao` (Pilar 4) | **SOL-04** | Manter | Biblioteca por máquina: confirmar que o seletor de máquina no topo (dropdown Fanuc/Siemens/etc.) está visível no frame. | Screenshot real | Prova visual direta do texto *"troque no seletor do topo e a biblioteca certa carrega"*. |
| `section#economia .svg-showcase` | **ROI-01** | Manter | Gráfico de barras horizontais ("5 Horas vs Minutos"). É HTML/CSS puro, não imagem bitmap. | Gráfico inline (código) | Mais leve, responsivo e acessível que um PNG. Já está no formato ideal. |
| `section#economia .roi-cards-row` | **ROI-02** | **Novo** | Topo do card, antes da tabela: ícone simples (engrenagem/spindle) ancorando visualmente o número *"R$150–250/hora parada"*. | SVG / ícone inline | Esse é o número que mais pesa pro dono/gestor; precisa de ancoragem visual imediata. |
| `section#depoimentos .badge-national` | **PROVA-03** | **Trocar** | Emoji 🇧🇷 substituído por ícone SVG (pin de localização ou escudo de confiança) + texto *"Feito no Brasil"*. | SVG inline | Emojis texto falham em consistência visual entre SOs/Windows; o SVG garante acabamento premium. |
| `section#depoimentos` (Início) | **PROVA-04** | **Novo (Opcional)** | Foto real do Rafael em posto de trabalho/máquina real, com frase curta em 1ª pessoa sobre por que está construindo o FlowNC. | Foto real | Não é depoimento inventado — é credibilidade autêntica de fundador no chão de fábrica. |
| `section#baixar .smartscreen-box` | **SMART-01** | Manter | Duas simulações da tela azul do Windows SmartScreen ("Mais informações" → "Executar assim mesmo"). | Mockup estilizado (código) | Nenhuma mudança no gráfico em si; o problema era posição no DOM (agora em accordion fechado). |

---

> [!NOTE]
> **Status de Produção (PLANO-03-IMAGENS.md):** 100% dos ativos de Categoria A (screenshots reais) e Categoria B (atmosfera IA) foram processados, otimizados e comprimidos para WebP no padrão de resolução dupla (`@2x` e `@1x`), com todos os pesos validados sob o orçamento. Os arquivos finais estão armazenados na pasta sandbox de ativos em [site/v2/assets/img/](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/site/v2/assets/img/).

---

## 2. Diretrizes de Captura e Otimização (Para Screenshots Reais 📷)

Como as imagens são telas do aplicativo real rodando no Windows, o agente ou operador que realizar as capturas deve seguir estas regras estritas para garantir coesão e performance:

1. **Dados Realistas de Chão de Fábrica:** Nunca utilize nomes genéricos como `teste123.nc` ou `arquivo_novo.txt`. Utilize numerações padrão industrial como `O2583.nc`, `O2584.nc` (como no exemplo G54/G55 do contexto), `TAMPA-MOLDE-01.nc` ou `EIXO-PINHAO-OP1.nc`. O público técnico reconhece a autenticidade na hora.
2. **Moldura e Enquadramento Coesos:** Mantenha a mesma proporção, o **tema claro** (padrão atual do app — correção 2026-07-05: o dark mode ainda não existe, está no roadmap) e estilo de borda/sombra de janela nos prints (`HERO-01`, `SOL-01`, `SOL-02`, `SOL-03`, `SOL-04`), para que pareçam um tour contínuo pelo produto e não capturas desconexas.
3. **Cursor de Ação Visível:** Sempre que fizer sentido, inclua o cursor do mouse apontando para um elemento-chave (ex.: sobre o chip de alteração ou sobre o botão laranja *Executar*). Isso transmite sensação de uso interativo, não de tela estática morta.
4. **Performance e Formato (LCP):** Todas as capturas devem ser exportadas em **WebP** com qualidade 82 (`q=82`). Gere sempre o par **@2x** (resolução nativa de captura para telas Retina/4K, ex.: 1600×900 ou crop 1200×800) e **@1x** (redimensionado em 50% para carregamento padrão rápido).

---

## 3. Fichas de Produção — Capturas Reais do App (📷)

### 📷 HERO-01 — Vitrine Principal: Edições em Lote Prontas para Execução
* **Seção:** Bloco 1 — Hero (`#inicio`).
* **Função Visual:** Provar imediatamente a promessa da headline ("prepara a fila inteira em minutos"). O visitante vê a lista de programas preenchida com chips de alteração e o botão "Executar" aceso em laranja.
* **Estado do App:** Tema claro (padrão do app). Lista à esquerda com 7-8 arquivos preenchidos (`O2583.nc` a `O2590.nc`). Pelo menos 4 linhas exibindo chips laranja `[Substituir M08 → M07]` e `[Renomear → O4500.nc]`. Compositor no topo com aba "Substituir" ativa (`M08 → M07`). Botão **Executar** aceso em laranja `--cta-orange` com a barra inferior mostrando os contadores reais ("5 programas com edição · 5 alterações planejadas").
* **Arquivo Final:** `assets/img/hero-lote-completo@2x.webp` e `@1x.webp`.

### 📷 HERO-01b (Novo) — Loop em Movimento da Edição em Lote
* **Seção:** Bloco 1 — Hero (Substituindo ou complementando o PNG principal em telas compatíveis).
* **Função Visual:** Demonstração em movimento contínuo (5 a 8 segundos, mudo, sem controles de player, loop infinito). A pesquisa demonstra que demonstrações visuais em movimento convertem substancialmente mais em software B2B do que prints estáticos.
* **Roteiro do Loop:**
  1. Operador clica na aba "Substituir" no topo.
  2. Digita `M08` no campo Buscar e `M07` no campo Trocar por.
  3. Clica em "Adicionar à Fila".
  4. Os chips laranja `[M08 → M07]` brotam instantaneamente com animação suave nas linhas dos 30 programas da lista.
  5. O botão **Executar (30)** acende com brilho de pulso em laranja.
* **Arquivo Final:** `assets/img/hero-demo-loop.mp4` (H.264 leve, <1.5 MB) / `hero-demo-loop.webm`.

### 📷 SOL-01 (Novo) — Pilar 1: Foco no Compositor e Chips de Alteração
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 1: Edição em Lote).
* **Função Visual:** Eliminar a duplicação do Hero. Apresenta um **crop mais fechado (zoom)** focado no compositor central de abas (*Substituir / Inserir / Renomear*) e nas primeiras 3 linhas da lista de programas.
* **Estado do App:** Foco na regra exata descrita no texto "Na prática": *Buscar:* `M08`, *Trocar por:* `M07`. Linhas dos arquivos `O2583.nc` e `O2584.nc` exibindo o chip laranja com o cursor do mouse posicionado sobre o ícone de lápis ✎ (editar chip).
* **Arquivo Final:** `assets/img/solucao-edicao-lote@2x.webp` e `@1x.webp`.

### 📷 SOL-02 — Pilar 2: Relatório de Auditoria e Conflitos
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 2: Conferência).
* **Função Visual:** Evidenciar a segurança do sistema (Pilar 4 de UX). Must-have: o badge âmbar de aviso `[⚠ G99 → G56]` na linha do arquivo (print do estado de conferência) E o modal real **"Relatório de execução — Todas as alterações foram aplicadas com sucesso."** com os checks verdes por linha (correção 2026-07-05: o app não exibe o texto "30 de 30 programas alterados"; pode virar melhoria futura do produto). Como badge e relatório não coexistem no mesmo frame, aceitar 2 capturas: `solucao-aviso-conflito` e `solucao-relatorio-auditoria`.
* **Arquivo Final:** `assets/img/solucao-relatorio-auditoria@2x.webp` e `@1x.webp`.

### 📷 SOL-03 — Pilar 3: Editor 2D com Realce de Sintaxe (CodeMirror 6)
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 3: Editor CNC).
* **Função Visual:** É a imagem-vitrine da modernização visual. Must-have no enquadramento: nitidez absoluta na separação de cores das famílias de código (G em azul `--brand-blue`, M em laranja `--cta-orange`, coordenadas X/Y/Z em verde `--ok`, comentários em cinza `--tx-3-dark`), com numeração de linhas alinhada.
* **Arquivo Final:** `assets/img/solucao-editor-2d@2x.webp` e `@1x.webp`.

### 📷 SOL-04 — Pilar 4: Seletor de Máquina e Biblioteca Isolada
* **Seção:** Bloco 3 — Solução (`#solucao`, Pilar 4: Biblioteca por Máquina).
* **Função Visual:** Provar a proteção entre máquinas físicas. Must-have no enquadramento: o **dropdown seletor de máquina no topo** aberto ou com destaque em anel azul, mostrando o perfil ativo `Torno Nardini (Fanuc)` e opções como `Centro Romi (Siemens)`.
* **Arquivo Final:** `assets/img/solucao-perfil-maquina@2x.webp` e `@1x.webp`.

### 📷 PROVA-04 (Novo, Opcional) — Retrato Autêntico do Fundador no Chão de Fábrica
* **Seção:** Bloco 6 — Prova Social / Abertura de `#depoimentos`.
* **Função Visual:** Substituir o parágrafo genérico de abertura por credibilidade humana real. Como não usamos depoimentos inventados, a autoridade vem de quem constrói o sistema.
* **Direção de Fotografia (Mood de Chão de Fábrica):**
  - **O que fazer:** Foto real de Rafael Eleotério em um ambiente de fábrica real (ao lado de um Centro de Usinagem, painel CNC ou bancada técnica), com iluminação ambiente de fábrica ou industrial. Expressão serena, técnica e confiável (mesmo capturada com celular de boa câmera).
  - **O que NÃO fazer (Proibido):** Foto de banco de imagens (stock photo) de "empresário de terno sorrindo com notebook em escritório branco". Isso destrói a confiança do gestor industrial na hora.
* **Legenda / Copy na Tela:** *“Eu vivia o retrabalho de editar 30 programas no bloco de notas a cada setup. Construí o FlowNC para que a máquina nunca mais fique parada esperando código.”* — Rafael Eleotério, Criador do FlowNC.
* **Arquivo Final:** `assets/img/fundador-rafael@2x.webp` e `@1x.webp`.

---

## 4. Fichas de Produção — Elementos Gráficos e SVGs Inline (🎨)

> **Regra de Ouro de Acessibilidade (a11y):** Todo `<svg>` ilustrativo ou de ícone que não veicule texto exclusivo deve conter **`aria-hidden="true"`** e **`focusable="false"`**, pois a informação semântica já é coberta pelo título (`<h3>`/`<h4>`) ou parágrafo adjacente.

### 🎨 DOR-03 (Trocar) — Ícone "Torre de Babel" (Dialetos Incompatíveis)
* **Seção:** Bloco 2 — O Problema (`#problema`, Card 3: Torre de Babel).
* **Motivo da Troca:** O ícone anterior (bolha de chat) não representava incompatibilidade técnica entre controladores Fanuc, Siemens e Haas.
* **Código SVG Inline Oficial (Aplicar em `site/index.html` e `site/mobile.html`):**

```html
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" aria-hidden="true" focusable="false">
  <path d="M2 18h1.4c1.3 0 2.5-.6 3.3-1.7l6.1-8.6c.8-1.1 2-1.7 3.3-1.7H22"/>
  <path d="M18 2l4 4-4 4"/>
  <path d="M2 6h1.4c1.3 0 2.5.6 3.3 1.7l.8 1.1"/>
  <path d="M14.5 14.5 16 16.5c.8 1.1 2 1.7 3.3 1.7H22"/>
  <path d="M18 22l4-4-4-4"/>
</svg>
```

---

### 🎨 ROI-02 (Novo) — Ancoragem Visual para "Hora-Máquina Parada"
* **Seção:** Bloco 4 — Economia e ROI (`#economia`). Topo do primeiro card em `.roi-cards-row`.
* **Função Visual:** Ancorar o argumento financeiro mais forte da página (**R$150 a R$250 por hora de fuso parado**), chamando a atenção imediata do dono/gestor antes da leitura do texto.
* **Código SVG Inline Oficial (Engrenagem / Spindle Industrial em Laranja):**

```html
<div class="roi-card-icon" style="color: var(--cta-orange); margin-bottom: 16px;">
  <svg viewBox="0 0 24 24" width="36" height="36" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
    <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/>
    <circle cx="12" cy="12" r="3"/>
  </svg>
</div>
```

---

### 🎨 PROVA-03 (Trocar) — Badge "Feito no Brasil" (Sem Emoji Texto)
* **Seção:** Bloco 6 — Prova (`#depoimentos`, elemento `.badge-national`).
* **Motivo da Troca:** Emojis como `🇧🇷` dependem da fonte do sistema do usuário e frequentemente renderizam de forma desconfigurada ou amadora em sistemas Windows mais antigos.
* **Opção A — Pin de Localização (Recomendada para minimalismo):**

```html
<span class="badge-national">
  <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false" style="vertical-align: -3px; margin-right: 6px; color: var(--brand-blue);">
    <path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/>
    <circle cx="12" cy="10" r="3"/>
  </svg>
  Feito no Brasil · Suporte em PT-BR · Dados 100% no seu PC
</span>
```

* **Opção B — Escudo de Confiança (Recomendada para apelo de segurança/offline):**

```html
<span class="badge-national">
  <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false" style="vertical-align: -3px; margin-right: 6px; color: var(--ok);">
    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/>
    <path d="m9 12 2 2 4-4"/>
  </svg>
  Feito no Brasil · Suporte em PT-BR · Dados 100% no seu PC
</span>
```

---

### 🎨 SMART-01 — Simulações da Tela Azul do SmartScreen (Mockup HTML/CSS)
* **Seção:** Bloco 7 — Oferta Beta (`#baixar`, dentro do novo `<details class="smartscreen-details">`).
* **Especificação:** Mantido exatamente em **HTML+CSS puro** (sem uso de imagem bitmap/PNG), preservando a acessibilidade de texto, contraste de cor e leveza do DOM. O texto interno sublinhado *"Mais informações"* e o botão *"Executar assim mesmo"* devem manter o destaque em contorno laranja `--cta-orange`, orientando visualmente os dois cliques necessários na primeira abertura.

---

## 5. LP v4 — Inventário de recursos visuais (🔶 · GATE 2 APROVADO pelo Mestre em 2026-07-17)

> Fonte: `docs/site/LP_v4/LP_v4_aprovado.md` + PARTE E do `01-COPY-PAGINA.md` + §8 do `02-DS-PAGINA.md`.
> **A LP v4 NÃO usa os screenshots do miolo (HERO-01, SOL-01…04)** — regra da curiosidade calculada:
> a prova visual inteira vive no vídeo demo. As fichas antigas permanecem válidas para outras peças
> (anúncios, e-mail, redes).

| ID | Seção LP v4 | Recurso | Status |
|---|---|---|---|
| **FUNDO-01** | 1 · Topo | Foto industrial de fundo `assets/img/fundo-hero-industrial@2x/@1x.webp`, overlay `--img-overlay`, filtro `--img-filter` | Existente — manter |
| **FUNDO-02** | 9 · Chamada final | Foto spindle/usinagem de fundo: **recomendada `bg-transicao-spindle@*.webp`** (mais dramática, texto legível por cima; alternativa: `bg-fechamento-usinagem`), overlay obrigatório | Existente |
| **VIDEO-01** | 1 e 2 | Vídeo demo de **~47s** (8 cenas, 30 programas, **66 alterações** de tipos variados G54/T/S/M, slogan oficial `#17` na abertura com barra de 3s, legendas grandes, sem som) + teaser 10,8s cortado do mesmo vídeo para o Topo | **✅ PRODUZIDO E APROVADO (2026-07-19, v3)** — arquivos prontos na tabela "Arquivos finais" abaixo. Fonte/produção: `docs/site/LP_v4/VIDEO-01/` (`PLANO-VIDEO01-V3.md`). Animação antiga de 8 programas segue fora de uso |
| **SMART-02** | 6 · Como instalar | **Print REAL do SmartScreen** (difere do SMART-01, que é mockup HTML/CSS): tela azul verdadeira com destaque (seta/círculo laranja) em "Mais informações" → "Executar assim mesmo"; legível no celular; WebP @2x/@1x | **A PRODUZIR** (captura no Windows real) |
| **ICON-LP-01..03** | 3 · Problema | 3 ícones SVG linha 2px, `currentColor`, `aria-hidden`: prancheta (plano de processo), setas de troca (mudou de máquina), ferramenta (magazine/T) | A produzir (inline, padrão §4) |
| **ICON-LP-04..08** | 4 e 5 | Ícones pequenos dos 3 passos e das 5 funções (mesmo padrão §4) | A produzir (inline) |
| **ANIM-01** | 4 · Passo 2 | Micro-animação `G54 → G55` numa lista de arquivos — HTML/CSS puro (não é imagem); respeitar `prefers-reduced-motion` | A produzir (código) |

### 🎬 VIDEO-01 — Especificação técnica de entrega (encode e embed)

- **Principal (Seção 2):** 1920×1080, 30fps, H.264 (perfil High, `yuv420p`), CRF ~23, **sem
  faixa de áudio** (`-an` — não é só "mudo": a faixa é removida, arquivo menor e autoplay nunca
  bloqueia), **`-movflags +faststart`** (índice no início — começa a tocar antes de baixar
  inteiro), alvo **≤8 MB**. Segunda fonte WebM/VP9 (CRF ~32), ~30% menor.
- **Teaser (Topo):** corte do mesmo vídeo, **1280×720**, 30fps, mesmas regras, alvo **≤1,5 MB**.
- **Posters (obrigatórios):** 1 frame real de cada (principal = cena 2 do roteiro; teaser =
  momento-wow dos chips), WebP q80, no tamanho do player.
- **Comandos de referência (ffmpeg):**
  - MP4: `ffmpeg -i entrada.mp4 -an -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart saida.mp4`
  - WebM: `ffmpeg -i entrada.mp4 -an -c:v libvpx-vp9 -crf 32 -b:v 0 saida.webm`
  - Poster: `ffmpeg -i saida.mp4 -ss 00:00:03 -frames:v 1 poster.png` (converter para WebP q80)
- **Embed no HTML:** regras vinculantes no `02-DS-PAGINA.md` §8.1 — `preload="none"` + poster
  no principal (não baixa junto com a página); `autoplay muted loop playsinline
  preload="metadata"` só no teaser; `<source>` WebM antes do MP4; GIF proibido para vídeo.

**Arquivos finais (v3 aprovada 2026-07-19) — fonte única para o embed, em
`docs/site/LP_v4/VIDEO-01/producao/`:**

| Arquivo | Onde usar no site | Como (performance) |
|---|---|---|
| `flownc-demo.webm` (3,92 MB) | Seção 2 — player principal, **1ª `<source>`** | `<video controls playsinline preload="none" poster="flownc-demo-poster">` — só baixa no play |
| `flownc-demo.mp4` (4,88 MB) | Seção 2 — **2ª `<source>`** (fallback H.264 faststart) | idem, dentro do mesmo `<video>` |
| `hero-demo-loop.mp4` (0,34 MB) | Topo — teaser em loop acima da dobra | `autoplay muted loop playsinline preload="metadata"`; com `prefers-reduced-motion`, mostrar só o poster |
| `flownc-demo-poster.jpg` | `poster=` do player principal | converter p/ WebP q80 no deploy; `width/height` explícitos (zero CLS) |
| `hero-demo-poster.jpg` | `poster=` do teaser | idem |

(`video01-raw.webm` = master bruto, não vai pro site. Ao publicar, copiar os 5 arquivos para
`docs/site/.../assets/` conforme a estrutura da LP v4 — o site não referencia `VIDEO-01/producao/` direto.)

---

## 6. Checklist de Verificação para Sessões de Design

Antes de concluir qualquer sessão do plano de melhorias que envolva ativos visuais (`Sessão M2`, `Sessão M5`, `Sessão M6`), valide:

- [ ] Nenhum emoji texto (`🇧🇷`, `🚀`, etc.) foi mantido em elementos estruturais ou selos de confiança.
- [ ] Todos os novos ícones `<svg>` possuem `aria-hidden="true"` e `focusable="false"`.
- [ ] As capturas de tela foram exportadas em `.webp` e estão nos tamanhos `@2x` e `@1x`.
- [ ] A imagem do Pilar 1 (`SOL-01`) é um crop diferente da imagem do Hero (`HERO-01`).
- [ ] Imagem gerada por IA é permitida (decisão do Mestre, 2026-07-17) — **exceto** como screenshot/prova do app: prova é sempre captura real.
