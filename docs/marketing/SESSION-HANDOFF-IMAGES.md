# Documento de Handoff — Entrega do Pipeline de Imagens do Marketing

Este documento consolida o trabalho realizado na sessão de **05/07/2026** referente ao pipeline de imagens de marketing para o site v2 do FlowNC. Serve de guia técnico absoluto para que o próximo agente retome o trabalho sem perda de contexto.

---

## 1. O que foi Feito e Entregue

1.  **Gabaritos de Diretrizes Técnicas criados:**
    *   [ESTUDO-ANATOMIA-MAQUINAS.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/ESTUDO-ANATOMIA-MAQUINAS.md): Análise detalhada sobre escalas de fuso-fresa (nariz do fuso ~10x maior que o diâmetro da fresa de topo), stick-out curto (35-40mm) para rigidez física, aparência e geometria de cavacos reais e posicionamento de mangueiras de refrigeração.
    *   [REQUISITOS-SETOR.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/REQUISITOS-SETOR.md): Atualizado com **20 critérios de checklist** para o Revisor validar a fidelidade física e mecânica das imagens CNC.
2.  **Geração e Validação de Imagens por IA:**
    *   Desenvolvemos e refinamos prompts no Gemini (modelo de imagens) com o operador CNC/Mestre.
    *   Corrigimos a **rotação da morsa de precisão em 90 graus** (orientada longitudinalmente no eixo Y, perpendicular aos rasgos horizontais da mesa em X, com o fuso sextavado de aperto/manivela apontado para frente em Y-).
    *   Geramos as imagens, as submetemos a testes do Agente Revisor e convertemos os arquivos aprovados em **WebP (qualidade 82)** nas versões `@2x` (alta) e `@1x` (média).
3.  **Arquivos Salvos e Consolidados em Produção:**
    *   `site/v2/assets/img/fundo-hero-industrial@2x.webp` (129 KB) e `@1x.webp` (43 KB)
    *   `site/v2/assets/img/bg-transicao-spindle@2x.webp` (81 KB) and `@1x.webp` (32 KB)
    *   `site/v2/assets/img/bg-fechamento-usinagem@2x.webp` (96 KB) e `@1x.webp` (36 KB)
    *   `site/v2/assets/img/criativo-anuncio-1-1@2x.webp` (112 KB) e `@1x.webp` (45 KB)
    *   `site/v2/assets/img/criativo-anuncio-16-9@2x.webp` (93 KB) e `@1x.webp` (29 KB)

---

## 2. A Decisão Crítica da Morsa Perpendicular (Geometria 3D)

A morsa de precisão (pintada em azul industrial com guias e mordentes metálicos retificados) deve obrigatoriamente ser representada paralela ao eixo Y (profundidade). Os rasgos em T da mesa metálica correm horizontalmente de lado a lado (eixo X).
*   **Por quê:** Para permitir o manuseio real da manivela na frente da máquina (eixo Y-). Se gerada na horizontal em X, a manivela colide com as laterais do gabinete do VMC e fica inacessível ao programador.
*   **Impacto:** Os prompts de IA futuros contendo morsas devem usar os parâmetros espaciais descritos em `ESTUDO-ANATOMIA-MAQUINAS.md §5`.

---

## 3. Próximo Passo: Capturas Reais do App (📷 Não-IA)

Com o pipeline de IA esvaziado, o próximo agente deve focar exclusivamente em **capturas de tela reais do aplicativo FlowNC** para preencher as seguintes fichas (proibido o uso de IA):

1.  **HERO-01 (`hero-lote-completo@1x/2x.webp`):** Print real do software FlowNC rodando em Dark Mode com a lista de programas preenchida com chips de edições reais de G-code (`O2583.nc` a `O2590.nc`) e o botão laranja de execução iluminado.
2.  **HERO-01b (`hero-demo-loop.mp4`):** Gravação de tela do fluxo do software executando as edições.
3.  **SOL-01 (`solucao-edicao-lote@1x/2x.webp`):** Print focado no painel de substituições `M08 → M07`.
4.  **SOL-02/03/04:** Validar/revisar crops legíveis da tela de auditoria, realce de sintaxe do editor 2D (CodeMirror 6) e o seletor de máquina ativa.
5.  **PROVA-04 (`fundador-rafael@1x/2x.webp`):** Foto real do fundador Rafael no chão de fábrica.
