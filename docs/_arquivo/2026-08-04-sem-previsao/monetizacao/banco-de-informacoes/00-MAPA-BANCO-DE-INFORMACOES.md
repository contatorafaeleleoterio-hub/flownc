# Mapa do Banco de Informações e Acervo Curado (`banco-de-informacoes/`)

> **Data de Criação:** 2026-07-12 · **Status:** Referência Quase-Canônica de Verificação e Refinamento
> **Para Agentes e IA:** LER ESTE MAPA PRIMEIRO ao entrar no diretório `docs/monetizacao/banco-de-informacoes/`. Este arquivo cataloga todas as fontes de verdade secundárias (pesquisas curadas, manuais técnicos, inteligência de concorrência e planos validados).

---

## 1. Propósito e Nível de Autoridade ("Quase-Canônico")

Os documentos catalogados neste **Banco de Informações** possuem um status especial no ecossistema do FlowNC: **Quase-Canônicos (`Curated Reference`)**.

- **O que significa:** Eles passaram por pesquisa aprofundada, curadoria técnica ou validação de mercado e contêm dados factualizados (ex.: códigos ISO do manual Fanuc, preços verificados de concorrentes em dólar, salários reais do CAGED, cálculos de ROI do funil).
- **Como os Agentes devem utilizá-los:**
  - Sempre que precisar tomar uma decisão de produto, precificação, copy, validação sintática G-code ou simulação financeira, **consulte primeiro os documentos deste acervo** antes de supor ou pesquisar externamente.
  - Se houver qualquer divergência entre um documento deste acervo e um contrato protegido de `docs/_canonico/` (`01` a `10`), **o contrato de `_canonico/` prevalece em absoluto**. Este banco serve para **enriquecer, refinar e embasar** os contratos canônicos e o código da aplicação.

---

## 2. Índice Geral Rápido dos 14 Documentos Curados

Os 14 documentos curados estão organizados em **4 categorias temáticas**. Para evitar duplicação pesada de arquivos no repositório, cada categoria possui um arquivo de catálogo detalhado nesta pasta (`01-…md` a `04-…md`), contendo o resumo, gatilho de leitura e link absoluto para o arquivo fonte original.

```
docs/monetizacao/banco-de-informacoes/
├── 00-MAPA-BANCO-DE-INFORMACOES.md          ← (Este arquivo) O Mapa Central para Agentes
├── 01-PESQUISAS-E-CONCORRENCIA.md           ← Pesquisas de mercado, concorrentes e demografia
├── 02-FONTES-E-MANUAIS-TECNICOS.md          ← Manual Fanuc, anatomia de máquinas CNC e auditoria
├── 03-PLANOS-E-ESTRATEGIAS-DE-VENDAS.md     ← Copy dos 2 cenários, calculadora ROI, Beta e ICP
└── 04-ACERVO-DE-COPY-E-REGISTROS.md         ← Histórico de versões, banco de ideias e frases curadas
```

---

## 3. Matriz de Navegação e Gatilhos para Agentes

Consulte a tabela abaixo para localizar rapidamente o arquivo exato para cada necessidade de verificação ou refinamento:

| Se a sua tarefa envolver... | Abra imediatamente o documento fonte | Categorizado em |
| :--- | :--- | :--- |
| **Comparar preços, funcionalidades ou falhas de concorrentes (CIMCO, NCPlot, Predator, G-Wizard)** | [`FlowNC_Gemini Guia de Monetização e Vendas.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/FlowNC_Gemini%20Guia%20de%20Monetiza%C3%A7%C3%A3o%20e%20Vendas.md) | `01-PESQUISAS` |
| **Entender como ferramentarias compram software e estruturas de páginas B2B industriais** | [`Páginas de Venda gpt deep-research-report (1).md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/P%C3%A1ginas%20de%20Venda%20gpt%20deep-research-report%20(1).md) | `01-PESQUISAS` |
| **Dados demográficos, salários e raio-x dos operadores e programadores CNC no Brasil** | [`2026-07-12-PESQUISA-CATEGORIA-MERCADO.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/pesquisas/2026-07-12-PESQUISA-CATEGORIA-MERCADO.md) | `01-PESQUISAS` |
| **Dores diárias no chão de fábrica e exigências de TI/Segurança nas usinagens** | [`REQUISITOS-SETOR.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/REQUISITOS-SETOR.md) | `01-PESQUISAS` |
| **Verificar sintaxe, comandos G/M, ciclos ou validação para o Linter de G-code Fanuc** | [`Manual_Programacao_Fanuc_CNC.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md) | `02-MANUAIS` |
| **Comportamento físico de fusos, correções de ferramentas, zero-peça G54/G55 e eixos** | [`ESTUDO-ANATOMIA-MAQUINAS.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/ESTUDO-ANATOMIA-MAQUINAS.md) | `02-MANUAIS` |
| **Diagnóstico 360 do estado técnico do FlowNC em relação ao mercado** | [`AUDITORIA-360.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/AUDITORIA-360.md) | `02-MANUAIS` |
| **Copy, headlines e estrutura dos 2 momentos do app (Beta Grátis vs. Assinatura)** | [`14-COPY-DOIS-CENARIOS.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md) | `03-PLANOS` |
| **Simulações matemáticas de tráfego, conversão, CAC, LTV e retorno de anúncios** | [`CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md) | `03-PLANOS` |
| **Regras, prazos e funcionamento da aquisição e expiração do Beta (`01/09/2026`)** | [`PLANO-BETA-TESTADORES.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md) | `03-PLANOS` |
| **Valores propostos, planos (Pessoal R$ 29 vs. Empresa R$ 49) e regras iniciais de preço** | [`PRECIFICACAO.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/PRECIFICACAO.md) | `03-PLANOS` |
| **Perfil detalhado do Cliente Ideal (ICP: Operador vs. Dono) e respostas a objeções** | [`CONTEXTO-ESTRATEGICO.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/CONTEXTO-ESTRATEGICO.md) | `03-PLANOS` |
| **Verificar o histórico oficial de versões e o que já foi entregue ou corrigido no app** | [`HISTORICO-VERSOES.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/operacional/HISTORICO-VERSOES.md) | `04-ACERVO` |
| **Buscar ideias de copy, frases, depoimentos honestos ou argumentos de venda validados** | [`BANCO-DE-IDEIAS-COPY.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/BANCO-DE-IDEIAS-COPY.md) | `04-ACERVO` |

---

## 4. Como Navegar por Categorias

Para aprofundamento específico, abra o catálogo temático correspondente:
- **[`01-PESQUISAS-E-CONCORRENCIA.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/monetizacao/banco-de-informacoes/01-PESQUISAS-E-CONCORRENCIA.md):** Contém resumo detalhado, trechos-chave e instruções para as 4 pesquisas de mercado.
- **[`02-FONTES-E-MANUAIS-TECNICOS.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/monetizacao/banco-de-informacoes/02-FONTES-E-MANUAIS-TECNICOS.md):** Contém os manuais Fanuc, anatomia das máquinas CNC e auditoria 360.
- **[`03-PLANOS-E-ESTRATEGIAS-DE-VENDAS.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/monetizacao/banco-de-informacoes/03-PLANOS-E-ESTRATEGIAS-DE-VENDAS.md):** Contém os 5 planos estratégicos, 2 cenários, calculadora de ROI e ICP.
- **[`04-ACERVO-DE-COPY-E-REGISTROS.md`](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/monetizacao/banco-de-informacoes/04-ACERVO-DE-COPY-E-REGISTROS.md):** Contém o histórico de versões e o acervo curado de ideias de copy.
