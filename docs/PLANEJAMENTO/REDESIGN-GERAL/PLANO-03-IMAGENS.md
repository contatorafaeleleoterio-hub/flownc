# Plano 03 — Especificação de Brief & Geração de Imagens Profissionais

> **Alvos Produzidos:** `docs/marketing/06-BRIEF-CRIACAO-IMAGENS.md` e ativos otimizados em `site/assets/img/`
> **Contrato Base:** `docs/marketing/03-SPEC-IMAGENS.md`
> **Status:** Pronto para Execução (Em Paralelo às Frentes P1 e P2)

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
- **SOL-01:** Recorte em zoom na montagem de regra de substituição e chips interativos (Pilar 1).
- **SOL-02:** Visão da tela dedicada de Verificação (Pilar 2).
- **SOL-03:** Visão da biblioteca de códigos e paleta de snippets (Pilar 3).
- **ROI-01 / ROI-02:** Gráficos de barra CSS e ícone de spindle/fresa.

### Categoria B — Artes e Fotos de Atmosfera (Geradas pelo Mestre via IA/External Tool)
*Estas mídias recebem fichas completas com proporção, resolução e prompt pronto para copiar e colar, seguindo as diretrizes de luz fria, contraste e overlay do Design System.*
- **ATM-01 (Fundo Hero Industrial):** Textura escura de interior de fábrica moderna com luz de LED azul/cinza no fundo, máquinas CNC desfocadas, atmosfera limpa e de alta tecnologia.
- **ATM-02 (Banda de Transição — Cavaco & Metal):** Macrofotografia de cavacos metálicos recém-cortados, brilho em aço inox/alumínio, feixe de luz azul/laranja sutil, transmitindo precisão milimétrica.
- **ATM-03 (Fechamento / "Máquina Rodando"):** Spindle de centro de usinagem trabalhando em peça metálica com jato de fluído de corte (refrigeração), alta rotação, dinamismo industrial sem pessoas na cena.
- **MKT-01 (OG Image Canônica — 1200x630px):** Capa oficial para compartilhamento de links no WhatsApp, LinkedIn e redes sociais, mesclando fundo industrial escuro com a logo do FlowNC em alta definição.
- **MKT-02 (Criativos de Anúncio — Ângulo ★):** Set de imagens conceituais focadas no ângulo *"Máquina rodando sem parar enquanto a oficina dorme"*.

---

## 3. Estrutura do Arquivo `06-BRIEF-CRIACAO-IMAGENS.md`

Cada imagem da Categoria B será apresentada no brief no seguinte formato padronizado:

```markdown
### [ID DA FICHA: ex. ATM-01] — Fundo Hero Industrial
- **Seção de Destino:** `site/v2/index.html` (Background da Seção Hero)
- **Proporção e Resolução:** 16:9 (mínimo 2560x1440px)
- **Diretriz de Estilo (DS §06):** Luz fria (5000K–6500K), paleta dominada por cinzas-ardósia e azuis escuros, contraste elevado, preparado para receber overlay escuro (`rgba(15,23,42,0.85)`).
- **Limitação de Uso (Honestidade):** Fundo puramente atmosférico. Proibida a exibição de painéis, telas ou textos simulados.

#### 📋 Prompt Pronto para Copiar (Midjourney / Flux / DALL-E 3):
`cinematic wide shot of a modern, ultra-clean CNC machine shop interior, high-tech industrial manufacturing facility, dark slate and deep blue ambient lighting, precision metalworking machines softly blurred in the background, cool 6000K LED lights, sleek metallic surfaces, no humans, professional architectural photography, 8k resolution, photorealistic, atmospheric depth, --ar 16:9 --style raw --v 6.0`
```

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
- **Arquivos-chave:** `docs/marketing/06-BRIEF-CRIACAO-IMAGENS.md` (novo), `docs/_canonico/03-DESIGN-SYSTEM.html` (para paleta e diretrizes §06).
- **Ações:**
  1. Redigir o cabeçalho explicativo reforçando a Regra de Honestidade e as duas categorias de produção.
  2. Escrever as fichas técnicas completas para ATM-01, ATM-02, ATM-03, MKT-01 e MKT-02, calibrando os prompts com palavras-chave de iluminação industrial fria, precisão metálica e ausência de elementos falsos.
  3. Referenciar explicitamente as fichas da Categoria A para que o documento funcione como um hub único de produção visual.
- **Critério de Conclusão Mensurável:** O arquivo `06-BRIEF-CRIACAO-IMAGENS.md` é criado e verificado, contendo blocos de código formatados com prompts prontos para cópia com um clique no chat.
- **Gate de Aprovação:** Entregar o arquivo para o Mestre gerar as imagens em sua ferramenta preferida e aguardar o retorno ("imagens geradas / pode seguir").

### Sessão S3 — Recebimento, Processamento e Otimização WebP
- **Objetivo:** Receber os arquivos brutos gerados pelo Mestre e as capturas de tela reais, convertendo-os para o padrão WebP de alta performance nas resoluções canônicas (@2x e @1x).
- **Arquivos-chave:** Pasta local temporária ou de recebimento de ativos, `site/assets/img/` (ou `site/v2/assets/img/`).
- **Ações:**
  1. Conferir se as imagens recebidas cumprem os critérios de iluminação e honestidade (sem textos deformados ou telas falsas).
  2. Renomear os arquivos seguindo a convenção estrita: `fundo-hero-industrial@2x.webp`, `fundo-hero-industrial@1x.webp`, `og-image-flownc.webp`, etc.
  3. Converter e comprimir via ferramentas locais/Python (PIL/Pillow ou CLI) para formato `.webp` com qualidade de compressão 80–82%, garantindo peso <150KB para fundos e <80KB para cards.
- **Critério de Conclusão Mensurável:** Todos os pares de imagem (@2x e @1x) estão salvos no diretório de ativos do site, com pesos otimizados, qualidade visual impecável e sem artefatos de compressão agressiva.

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
2. **Auditoria de Nitidez e Peso:** Inspecionar a pasta de imagens para confirmar que 100% dos arquivos web estão em formato `.webp`, com peso individual abaixo do teto estabelecido (150KB para backgrounds, 80KB para ilustrações).
3. **Teste de Responsividade e Retina:** Verificar no navegador se o atributo `srcset` serve a versão `@1x` para telas normais e `@2x` para monitores high-DPI/Retina de forma automática.
4. **Inspeção Visual de Overlay:** Confirmar que fundos industriais aplicados no Hero ou no Fechamento possuem camada de contraste escura suficiente (`rgba(15,23,42,0.85)` ou superior) para garantir leitura de texto com razão WCAG ≥4.9:1.
