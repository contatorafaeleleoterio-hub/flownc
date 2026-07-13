# Diretrizes e Regras Canônicas de Monetização e Licenciamento

> **Fonte de Verdade da Monetização:** Este documento centraliza todas as regras de negócio, premissas de licenciamento, diretrizes éticas de comunicação e estrutura de planos do FlowNC.
> **Última Atualização:** 2026-07-12 · **Status:** Em Vigor (Consolidado dos Contratos Canônicos)

---

## 1. Princípios Fundamentais e Regras de Negócio

1. **Software Offline-First e Portátil (Sem Pegadinhas de Rede):**
   - O FlowNC é, por arquitetura e contrato, um aplicativo **desktop offline** e portátil.
   - **Regra inegociável de licenciamento:** A verificação ou ativação de qualquer licença, assinatura ou trial **NUNCA** pode bloquear a execução do software no chão de fábrica por ausência de internet. O modelo deve utilizar verificação criptográfica local (chaves digitais, tokens assinados ou checagem periódica store-and-forward tolerante a desconexão).
2. **Gravação Segura e Respeito aos Arquivos do Usuário:**
   - O sistema opera sob gravação atômica com dupla conferência SHA-256. Mesmo quando um trial expirar ou uma assinatura for interrompida, os arquivos e programas G-code locais do usuário permanecem intocados, legíveis e acessíveis normalmente fora do app.
3. **Honestidade Absoluta na Comunicação Comercial (Copy & Marketing):**
   - **Proibido Depoimentos Inventados:** Nunca criar, simular ou publicar depoimentos, avaliações ou nomes de clientes fictícios em landing pages ou materiais de venda.
   - **Sem Escassez Artificial:** É expressamente proibido usar frases de urgência falsa (como "Grátis até amanhã" ou contadores regressivos regressivos falsos). A urgência deve ser real e baseada no encerramento do Beta (expiração em **01/09/2026**) ou nas condições verídicas de lançamento.
   - **Terminologia Respeitosa:** Usar sempre o vocabulário real do chão de fábrica ("fuso", "fresa", "magazine", "ficha de processo", "bloco de notas"). Nunca retratar a bancada do fresador com setups sucateados ou monitores CRT obsoletos; a realidade é o técnico com guarda-pó, monitor LCD plano e Bloco de Notas aberto.

---

## 2. Modelo de Cobrança: Assinatura Recorrente (SaaS B2B)

A monetização do FlowNC é baseada em **recorrência (assinatura)**, estruturada em duas fases complementares:

### Fase 1 — Aquisição Individual (Plano Pessoal)
- **Público-Alvo:** Operadores, preparadores e programadores CNC autônomos ou empregados que desejam a ferramenta para seu próprio conforto e produtividade imediata.
- **Preço de Referência:** **R$ 29/mês** ou **R$ 290/ano** (equivalente a 2 meses grátis).
- **Alavanca Psicológica:** Acessibilidade absoluta — "menos de R$ 1 por dia" ou "o preço de uma única fresa básica". Pago do próprio bolso do operador, sem necessitar de aprovação, burocracia ou ordem de compra da empresa.

### Fase 2 — Licença Corporativa (Plano Empresa por Posto)
- **Público-Alvo:** Donos de ferramentarias, usinagens, gerentes de produção e gestores industriais (os decisores de orçamento).
- **Preço de Referência:** **R$ 49/mês por posto** ou **R$ 490/ano por posto** (com desconto progressivo de ~20% para pacotes de 5 ou mais postos).
- **Alavanca Psicológica:** Redução do custo invisível de máquina parada ("esperando programa"), mitigação do risco de colisão no fuso e padronização da equipe com relatórios de alteração por arquivo.

### Planos Especiais e Funil de Entrada
- **Plano Grátis (Funil Pós-Beta):** Versão permanente com limitações de lote (ex.: edição em lote limitada a 5 programas simultâneos) para atuar como *Lead Magnet* e espelhar o sucesso do modelo *Predator Light*.
- **Plano Fundador (Beta Testers):** Condição única de recompensa para quem testou e lapidou o software no beta aberto, garantindo **preço travado vitalício** ou condições comerciais imbatíveis no lançamento.

---

## 3. Ancoragem Competitiva de Preços (Dólar vs. Real)

A copy e as negociações corporativas do FlowNC utilizam a ancoragem factual de mercado como principal argumento de fechamento:

| Concorrente Internacional | Modelo e Preço Verificado (jun/2026) | Onde Falha em Relação ao FlowNC |
| :--- | :--- | :--- |
| **CIMCO Edit** | Assinatura US$ 15/mês a US$ 999/ano ou Perpétua de **US$ 475 a US$ 3.629** | Extremamente caro em Dólar, complexo e sem foco em edição/substituição em lote nativa e simples. |
| **NCPlot v2** | Licença digital de **US$ 299** (~R$ 1.600) | Interface arcaica ("anos 2000"), verificação manual passo a passo, sem paletas visuais de snippets. |
| **Predator CNC Editor** | Assinatura ~US$ 250/ano ou Perpétua **~US$ 575** | Voltado a redes legadas DNC, foco corporativo pesado, sem UX moderna de IDE de desenvolvimento. |
| **G-Wizard Editor** | **Descontinuado** (era US$ 99/ano) | Deixou um mercado órfão que necessita urgentemente de um substituto moderno no desktop. |

> **O Golpe Comercial do FlowNC:** *"A ferramenta moderna, com inspeção em tempo real e edição em lote real que os softwares gringos de US$ 3.000 não fazem — em português, offline e cobrada em Real (R$ 29 a R$ 49/mês)."*

---

## 4. Matriz de Situações e Proteção da Experiência (UX do Usuário Pagante)

Para garantir que a percepção do valor do software seja inabalável, o motor do FlowNC impõe que qualquer alteração programada (seja no plano Grátis ou Pago) siga estritamente o **Modelo das 5 Situações Canônicas de Alteração (`ITEM-13`)**:

1. **`pendente`:** Alteração configurada e montada na paleta, aguardando execução.
2. **`aplicada`:** Código substituído/inserido com sucesso após execução.
3. **`nao_encontrada`:** Aviso âmbar indicando que o código-alvo não existia no arquivo (nenhum dano causado).
4. **`conflito`:** Alerta crítico indicando duplicidade ou incompatibilidade impeditiva.
5. **`orfa`:** Alteração cujo programa original foi desmarcado ou removido da fila.

---

## 5. Checklist de Decisões Pendentes (Para Travamento Final com o Mestre)

Antes da virada oficial do Cenário 1 (Beta Grátis) para o Cenário 2 (Monetização Ativa), as seguintes 5 pendências deverão ser revisadas e travadas em definitivo:

- [ ] **1. Valor exato dos planos:** Confirmar ou reajustar os R$ 29 (Pessoal) e R$ 49 (Empresa por posto).
- [ ] **2. Regras e vantagens exclusivas do Fundador:** Especificar o que exatamente o usuário beta que participou até 01/09/2026 receberá (ex.: licença Pessoal vitalícia por R$ 290 ou 1º ano grátis no Empresa).
- [ ] **3. Limite do Tier Grátis pós-beta:** Definir a trava técnica exata (ex.: máximo 5 arquivos por lote ou desabilitação de verificação avançada).
- [ ] **4. Política de Portabilidade da Licença Pessoal:** Confirmar que o programador pagante do plano Pessoal pode instalar/usar sua licença no computador de qualquer ferramentaria onde estiver prestando serviço ou contratado.
- [ ] **5. Política e Garantia de Reembolso/Cancelamento:** Formalizar os prazos de garantia incondicional (ex.: 30 dias de devolução 100%) e regras de cancelamento sem multa.
