# Documento de Handoff — Entrega do Pipeline de Imagens do Marketing

Este documento consolida o trabalho realizado na sessão de **05/07/2026** referente ao pipeline de imagens de marketing para o site v2 do FlowNC. Serve de guia técnico absoluto para que o próximo agente retome o trabalho sem perda de contexto.

---

## 1. O que foi Feito e Entregue

1.  **Gabaritos de Diretrizes Técnicas criados:**
    *   [ESTUDO-ANATOMIA-MAQUINAS.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/ESTUDO-ANATOMIA-MAQUINAS.md): Análise detalhada sobre escalas fuso-fresa (nariz do fuso ~10x maior que a fresa), stick-out curto (35-40mm) para rigidez, e o alinhamento da morsa em Y- (90 graus) perpendicular aos rasgos horizontais.
    *   [REQUISITOS-SETOR.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/REQUISITOS-SETOR.md): Checklist estendido para **20 critérios de validação**.
2.  **Geração e Validação de Imagens por IA:**
    *   **Imagens de Fundo:** Criamos `bg-transicao-spindle`, `bg-fechamento-usinagem` (com fuso e morsa perpendicular) e `fundo-hero-industrial` (refeita com 2-3 máquinas CNC para realismo).
    *   **Criativos de Anúncio:** Geramos novas imagens para `criativo-anuncio` (1:1 e 16:9) focadas no **caos digital real** (monitor exibindo múltiplas janelas do Bloco de Notas abertas com G-code) e desenho técnico com paquímetro e ferramentas soltas na mesa, eliminando o erro de "código G impresso em papel".
    *   **Limpeza:** Descartamos e removemos permanentemente o arquivo antigo `criativo-anuncio.webp` da pasta de produção do site.
3.  **Arquivos Salvos e Otimizados em Produção (WebP q82):**
    *   `site/v2/assets/img/fundo-hero-industrial@2x.webp` (129 KB) e `@1x.webp` (43 KB)
    *   `site/v2/assets/img/bg-transicao-spindle@2x.webp` (81 KB) e `@1x.webp` (32 KB)
    *   `site/v2/assets/img/bg-fechamento-usinagem@2x.webp` (96 KB) e `@1x.webp` (36 KB)
    *   `site/v2/assets/img/criativo-anuncio-1-1@2x.webp` (117 KB) e `@1x.webp` (44 KB)
    *   `site/v2/assets/img/criativo-anuncio-16-9@2x.webp` (109 KB) e `@1x.webp` (38 KB)

---

## 2. A Dor de Preparação: O Bloco de Notas na Tela

A tese de "Caos" do programador CNC não é folha de código impressa. O caos real é digital: monitor básico de 17" com teclado e mouse comuns de oficina, exibindo várias janelas sobrepostas do Notepad com G-code bruto para edição manual lenta, enquanto o desenho físico da peça (projeto com dimensões) fica estendido na bancada de apoio sob ferramentas e o paquímetro.

---

## 3. Próximo Passo: Capturas Reais do App (📷 Não-IA)

O próximo agente deve focar em **capturas de tela reais do software FlowNC** para preencher as seguintes fichas (proibido o uso de IA):

1.  **HERO-01 (`hero-lote-completo@1x/2x.webp`):** Print real do software FlowNC rodando em Dark Mode com a lista de programas preenchida com chips de edições reais de G-code (`O2583.nc` a `O2590.nc`) e o botão laranja de execução iluminado.
2.  **HERO-01b (`hero-demo-loop.mp4`):** Gravação de tela do fluxo do software executando as edições.
3.  **SOL-01 (`solucao-edicao-lote@1x/2x.webp`):** Print focado no painel de substituições `M08 → M07`.
4.  **SOL-02/03/04:** Validar/revisar crops legíveis da tela de auditoria, realce de sintaxe do editor 2D (CodeMirror 6) e o seletor de máquina ativa.
5.  **PROVA-04 (`fundador-rafael@1x/2x.webp`):** Foto real do fundador Rafael no chão de fábrica.
