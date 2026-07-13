# Inventário da Varredura de Monetização, Preços e Licenciamento

> **Data da Varredura:** 2026-07-12 · **Escopo:** Varredura integral do repositório em busca de documentos, pesquisas, cálculos e estratégias de monetização.
> **Finalidade:** Servir como base consolidada para os ciclos de **refinação, correção e validação** do modelo de negócio e precificação do FlowNC.

---

## 1. Mapeamento Geral dos Documentos Encontrados

Durante a varredura, identificamos **7 documentos principais** que tratam direta ou indiretamente da estratégia comercial, precificação, concorrência e retorno financeiro do FlowNC, distribuídos nas pastas de `marketing/` e `PLANEJAMENTO/`.

| Arquivo e Caminho Local | Tipo / Status | Resumo do Conteúdo e Papel na Validação |
| :--- | :--- | :--- |
| `docs/marketing/PRECIFICACAO.md` | **Canônico (Decisão-base)** | Define a estratégia em 2 fases (Aquisição vs. Empresa), modelo de **assinatura (R$ 29/mês Pessoal / R$ 49/posto Empresa)**, âncoras de mercado em dólar e lista 5 pendências estratégicas de validação. |
| `docs/marketing/FlowNC_Gemini Guia de Monetização e Vendas.md` | **Dossiê / Pesquisa de Mercado** | Análise de 54 KB com auditoria primária factual de concorrentes (CIMCO, NCPlot, Predator, G-Wizard), benchmarking de copy B2B, lacunas de mercado (DX, Linter multi-dialeto, colisão) e plano cronológico de monetização em 3 fases. |
| `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md` | **Especificação de Copy (Aprovada/Pausada)** | Estrutura os textos de venda dos dois momentos do produto: **Cenário 1 (Aquisição / Beta Grátis - Aprovado)** e **Cenário 2 (Monetização / Assinatura Pós-Beta - Pausado)** em 7 beats (D1 a D7). |
| `docs/PLANEJAMENTO/CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md` | **Protótipo / Viabilidade Econômica** | Especificação técnica e matemática de uma calculadora interativa (já existente em HTML) para projeções de tráfego, conversão, CAC, LTV e ROI do funil de vendas. |
| `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md` | **Plano de Funil / Aquisição** | Define as diretrizes e regras do período Beta aberto (expiração em **01/09/2026**), captura de e-mails via Cloudflare D1 antes do download e transição dos testadores. |
| `docs/marketing/CONTEXTO-ESTRATEGICO.md` | **Consolidação de Inteligência** | Mapeia o ICP em duas figuras (Operador / Preparador vs. Dono / Gestor da Usinagem), tabela comparativa de concorrentes e banco de objeções com respostas e provas reais. |
| `docs/marketing/Páginas de Venda gpt deep-research-report (1).md` | **Pesquisa Aprofundada (Benchmarking)** | Relatório de 44 KB analisando estruturas de conversão de páginas de vendas de software industrial, heurísticas de copy e gatilhos de decisão em ferramentarias. |

---

## 2. Análise Detalhada dos Documentos-Chave para Refinação e Correção

### A. `docs/marketing/PRECIFICACAO.md` (A Referência Canônica de Preço)
- **O que estabelece:**
  - **Fase 1 (Pessoal):** R$ 29/mês ou R$ 290/ano (2 meses grátis). Pago pelo operador autônomo.
  - **Fase 2 (Empresa):** R$ 49/mês ou R$ 490/ano por posto (desconto de ~20% para pacotes 5+ postos).
  - **Plano Grátis:** Lote limitado pós-beta (ex.: até 5 programas/vez) como funil de aquisição perpetuado.
  - **Plano Fundador:** Preço travado vitalício exclusivo para beta testers.
- **Pontos de Refinação e Validação Pendentes:**
  1. Fechar os valores exatos finais dos planos Pessoal e Empresa.
  2. Formalizar o pacote exato de vantagens/preço do **Fundador (Beta)**.
  3. Definir o limite exato de corte do tier **Grátis** pós-beta (quantidade de arquivos ou funcionalidades bloqueadas).
  4. Estruturar a tabela exata de descontos progressivos por faixa de postos para empresas.
  5. Decidir se haverá um período de **Trial completo** (ex.: 15 dias sem limitações) precedendo o tier Grátis limitado.

### B. `docs/marketing/FlowNC_Gemini Guia de Monetização e Vendas.md` (Auditoria e Diferenciais)
- **O que estabelece:**
  - **Ancoragem Factual em Dólar:**
    - *CIMCO Edit:* Perpétua entre US$ 475 e US$ 3.629 (com módulos Mazatrol/DNC) ou assinatura US$ 15/mês a US$ 999/ano.
    - *NCPlot v2:* Licença digital por US$ 299 (com Trial de 15 dias).
    - *Predator CNC Editor:* Perpétua ~US$ 575 ou assinatura ~US$ 250/ano. Versão *Light* grátis (até 64 MB).
    - *G-Wizard Editor:* Descontinuado para venda autônoma (migrou para CutViewer na nuvem), gerando um público órfão gigantesco na busca por alternativas modernas desktop.
  - **Diferencial Único de Vendas (USP):** O FlowNC não compete apenas como "editor", mas como ferramenta de **Developer Experience (DX)** e **prevenção ativa de sinistros no fuso** (Linter multi-dialeto, detecção em tempo real de falta de G40/G80, paletas visuais clicáveis sem menus engessados).

### C. `docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md` (A Tradução na Comunicação)
- **O que estabelece:**
  - **Cenário 1 (Beta - Ativo):** Vende alívio da dor, economia de tempo ("uma tarde de edição manual reduzida a minutos") e risco zero (offline, sem instalação, sem cartão, 100% grátis durante o beta).
  - **Cenário 2 (Assinatura Pós-Beta - Pausado aguardando pendências):** Vende a aversão à perda (o custo inaceitável de voltar a editar um a um no Bloco de Notas), ancorando R$ 29/mês como "menos de R$ 1 por dia" ou "o valor de uma única fresa básica".

### D. `docs/PLANEJAMENTO/CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md` (Viabilidade e Unit Economics)
- **O que estabelece:**
  - Conecta o tráfego pago (Google Ads / LinkedIn Ads) com a conversão de leads do funil e o retorno em assinatura ou licença.
  - Permite simular se os preços propostos (R$ 29 Pessoal / R$ 49 Empresa) sustentam o Custo de Aquisição de Clientes (CAC) gerando um ROI positivo e LTV saudável.

---

## 3. Roteiro de Refinação, Correção e Validação (Próximos Ciclos)

Com esta varredura centralizada, os próximos passos para refinar e validar a monetização do FlowNC são:

1. **Validação Técnica de Licenciamento (Produto):**
   - Garantir que o `beta_guard.py` e a bridge (`web_bridge.py`) suportem a transição limpa do status `Trial` (Beta aberto) para `Licenciado` sem exigir conexão contínua obrigatória à internet, mantendo a regra canônica de software **offline-first**.
2. **Definição das 5 Pendências do Contrato de Preço:**
   - Submeter ao Mestre a decisão dos limites precisos do tier Grátis, regras da licença Pessoal (portabilidade entre empregadores) e condição do Fundador, registrando em `02-DIRETRIZES-E-REGRAS-CANONICAS.md`.
3. **Sincronização com o Marketing:**
   - Descongelar e atualizar a copy do **Cenário 2** (`14-COPY-DOIS-CENARIOS.md`) assim que as pendências de cancelamento e planos forem validadas, integrando à Página D (`site/v3/d.html`).
