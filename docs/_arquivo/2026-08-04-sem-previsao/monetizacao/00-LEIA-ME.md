# `monetizacao/` — Central de Monetização, Preços e Licenciamento do FlowNC

> **Criado em:** 2026-07-12 · **Status:** Fonte Canônica e Centralizadora de Monetização
> **Objetivo:** Reunir e centralizar todas as informações, diretrizes, regras, relatórios de varredura, pesquisas de mercado e arquivos canônicos sobre o modelo de monetização do FlowNC.

---

## 1. Papel e Visão Geral

Esta pasta é o ponto único de consolidação para todas as estratégias, regras de negócio, tabelas de precificação, modelos de licenciamento e relatórios de inteligência relacionados à **monetização do FlowNC**.

A monetização é um domínio transversal que conecta três pilares do projeto:
1. **Marketing & Vendas (`docs/marketing/`):** Copy dos cenários de venda (Aquisição vs. Assinatura), ancoragem contra concorrentes em dólar e comunicação de valor.
2. **Produto & Arquitetura (`docs/_canonico/` e `flownc/core/`):** Mecanismos de proteção do software, verificação de licenças, controle de Trial/Beta (`beta_guard.py`), perfis de postos e funcionamento offline.
3. **Planejamento & Finanças (`docs/PLANEJAMENTO/`):** Projeções de tráfego, conversão, CAC, LTV e calculadora interativa de ROI.

---

## 2. Estrutura da Pasta

- `00-LEIA-ME.md` — Este manifesto e índice geral da central de monetização.
- **`01-INVENTARIO-VARREDURA.md`** — Mapeamento exaustivo e auditoria de todos os documentos históricos e ativos relacionados a preços, vendas, planos e concorrência no repositório.
- **`02-DIRETRIZES-E-REGRAS-CANONICAS.md`** — As regras inegociáveis de negócio, modelos de assinatura (Pessoal vs. Empresa), condição de fundador, regras do Beta e diretrizes de comunicação.
- **`03-REFINAMENTO-DAS-5-PENDENCIAS.md`** — Estudo técnico e recomendações canônicas definitivas para destravar os valores dos planos, regras do Fundador, limite do Tier Grátis, portabilidade e garantia.
- **`04-AUDITORIA-CRITICA-MONETIZACAO.md`** — Relatório de validação das fontes de dados factuais vs. inferências e a versão revisada/corrigida da estratégia de monetização em 7 seções.
- **`05-SPEC-TECNICA-LICENCIAMENTO-OFFLINE.md`** — Arquitetura de chaves criptográficas (`license.key`), validação Ed25519 e tolerância de desconexão no chão de fábrica.
- **`06-TERMOS-E-EULA-SIMPLIFICADO.md`** — Proteção jurídica cível (responsabilidade na usinagem), garantia incondicional de 30 dias (CDC) e privacidade (LGPD).
- **`07-PLAYBOOK-VENDAS-CORPORATIVAS-E-DESCONTOS.md`** — Guia comercial B2B, tabela de descontos progressivos para fábricas (até 40%) e fluxo de orçamentos CNPJ.
- **`08-PLANO-RETENCAO-E-PREVENCAO-DE-CHURN.md`** — Período de carência de 7 dias (`Grace Period`), notificações respeitosas e pesquisa de resgate de clientes.
- **`09-PROGRAMA-PARCERIAS-E-EMBAIXADORES.md`** — Estratégia de expansão via escolas técnicas (SENAI/ETECs), técnicos externos e influenciadores digitais.
- **`10-POLITICA-DE-SUPORTE-E-SLA.md`** — Níveis de serviço técnico (SLA), suporte prioritário por WhatsApp/e-mail para pagantes vs. base de conhecimento para gratuitos.
- **`banco-de-informacoes/` (Subpasta e Acervo Quase-Canônico)** — O banco curado de fontes confiáveis, manuais técnicos (Fanuc/CNC), pesquisas profundas de mercado e estratégias aprovadas, com mapa e índices individuais para verificação de agentes (`00-MAPA-BANCO-DE-INFORMACOES.md`).

---

## 3. Regras de Ouro da Monetização (Resumo Rápido)

1. **Modelo Padrão: ASSINATURA (Recorrente).** Padrão SaaS B2B com receita previsível. Licença vitalícia é benefício exclusivo e travado para os **Fundadores (Beta Testers)**.
2. **Duas Fases Estratégicas:**
   - **Fase 1 (Aquisição Pessoal):** Preço ultra-acessível pago pelo operador/programador do próprio bolso, sem depender de aprovação da empresa.
   - **Fase 2 (Licença Corporativa por Posto):** Pacotes para fábricas e usinagens, padronizando a equipe com suporte multi-posto e relatórios.
3. **Ancoragem Econômica:** Preço em **Real (R$)** contra concorrentes caros e sem edição em lote real cobrados em **Dólar (US$)** (CIMCO, NCPlot, Predator).
4. **Honestidade Absoluta:** Proibido uso de depoimentos inventados, contadores falsos de usuários ou escassez artificial em botões/títulos ("grátis até data X"). A escassez deve ser legítima e comunicada de forma profissional.
