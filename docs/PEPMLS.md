# PEPMLS v2.0 — Protocolo de Estruturação para Planejamento de Monetização e Lançamento de Software

## Metadados
- **Versão:** 2.0
- **Tipo:** protocolo de análise estratégica (instrução para gerar um panorama macro, não um documento técnico).
- **Quando usar:** sistema já concluído, validado e testado; objetivo é planejar a passagem de "produto funcional" para "produto comercializável".

## Finalidade
Produzir uma visão estratégica e conceitual do caminho entre um software pronto e sua disponibilização comercial — para entender o fluxo geral **antes** de decidir detalhes técnicos e implementar.

## Escopo
Aplica-se a qualquer formato de entrega: **web, desktop/instalável, mobile ou API**; e a qualquer modelo de receita: **assinatura recorrente, licença vitalícia (pagamento único), freemium ou híbrido**. Cobre também o planejamento inicial de operação, distribuição e infraestrutura.

## Princípios (diretrizes gerais)
A análise deve: manter foco estratégico e conceitual; apresentar só as etapas essenciais; **nomear capacidades e decisões, nunca ferramentas, código ou configuração**; permanecer neutra a tecnologias; e **declarar explicitamente as suposições** quando um input faltar.

## Critérios de priorização
Recomendar, preferencialmente: custo zero ou mínimo; planos gratuitos; sem investimento inicial; **sem exigir domínio próprio**; uso de serviços/domínios de terceiros quando necessário (incluindo **plataformas que assumem a venda e o imposto — Merchant of Record**); soluções amplamente adotadas e sustentáveis; **baixo lock-in / reversibilidade**; e arquitetura fácil de evoluir depois.

---

## Estrutura obrigatória da análise

### Etapa 0 — Contexto e entradas
Antes de tudo, fixar: tipo e formato do produto (web/desktop/mobile/API); público-alvo e problema resolvido; modelo de receita pretendido; região fiscal/idioma do cliente. Se algum item faltar, **assumir o cenário mais comum e declarar a suposição**.

### Etapa 1 — Validação de disposição a pagar
Em nível conceitual: confirmar que existe quem pague antes de montar a cobrança — sinais de demanda, comparação com alternativas do mercado e faixa de preço aceitável. Evita construir infraestrutura de venda para um produto que ninguém compra.

### Etapa 2 — Posicionamento e precificação
Definir, em alto nível: a proposta de valor em uma frase; o **modelo de receita** (assinatura, vitalícia, freemium ou híbrido); a **métrica de valor** (a unidade pela qual o cliente percebe ganho — ex.: por usuário, por uso, por volume); e a **estrutura de planos** (padrão Good-Better-Best, com poucos níveis e degraus claros de preço). Critério de escolha freemium × teste grátis: **freemium** para produtos de alto volume/efeito de rede; **teste por tempo** para produtos que precisam de tempo até mostrar valor.

### Etapa 3 — Distribuição e empacotamento do produto
Conceitualmente: necessidade ou não de adaptar o sistema para distribuição; formatos de entrega ao usuário conforme o tipo de produto (instalador/executável, acesso por navegador, loja de aplicativos, chave de licença); e considerações gerais de publicação e atualização.

### Etapa 4 — Hospedagem e infraestrutura
Visão geral, **bifurcada por formato**: produto **web** → onde roda o serviço e onde ficam os dados (priorizando planos gratuitos e recursos já existentes); produto **desktop/instalável** → onde fica apenas o *arquivo de download* e o *servidor de licença/atualização* (a "hospedagem" é mínima). Aproveitar recursos já disponíveis e serviços gratuitos sempre que possível.

### Etapa 5 — Cobrança e monetização
Em alto nível: o fluxo básico de cobrança (escolha → pagamento → liberação de acesso); a diferença estratégica entre **gateway de pagamento** (você assume imposto, fraude e compliance) e **Merchant of Record** (o terceiro vende em seu nome e assume imposto/compliance global — caminho mais rápido para custo e burocracia mínimos); e o funcionamento conceitual de **assinatura recorrente** × **licença vitalícia** (cobrança única + política de atualizações).

### Etapa 6 — Camadas complementares (capacidades, não ferramentas)
Relacionar as capacidades normalmente necessárias para operar comercialmente: autenticação, controle de acesso por plano, **emissão e verificação de licença**, proteção contra cópia/uso indevido proporcional ao valor do produto, e segurança básica (dados e credenciais). Manter no nível de "o que precisa existir", não "como construir".

### Etapa 7 — Gestão de usuários e contas
Conceitualmente: quando uma área de login é necessária (regra: **assinatura e produto web quase sempre exigem; licença vitalícia desktop muitas vezes dispensa**, bastando chave de ativação); cenários recomendados; e as abordagens mais comuns e sustentáveis.

### Etapa 8 — Jurídico e fiscal
Panorama, sem aprofundar: formalização para emitir nota e receber legalmente (no Brasil, normalmente **MEI/CNPJ**); **emissão de nota fiscal** (própria ou delegada ao Merchant of Record); incidência de imposto sobre a venda; e documentos mínimos ao cliente (**termos de uso, política de privacidade, conformidade com LGPD**, política de reembolso).

### Etapa 9 — Aquisição e lançamento (go-to-market)
Os 4 pilares: público-alvo, proposta de valor, preço, **canais de distribuição**. Em alto nível: por onde os clientes vão descobrir o produto (comunidades do nicho, vitrines de lançamento, conteúdo/boca a boca, parcerias); e a janela de lançamento (**~30 dias** se já há audiência; **~90 dias** se é o primeiro lançamento ou produto complexo).

### Etapa 10 — Métricas e pós-venda
O que acompanhar para saber se está funcionando: **conversão** (visitante→pagante), **churn/retenção**, **receita recorrente (MRR)** e relação **custo de aquisição × valor do cliente (CAC/LTV)**. E a operação contínua: suporte, atualizações, e retenção.

### Etapa 11 — Fluxo geral (síntese)
Encadear as etapas anteriores em uma sequência lógica única, mostrando como o produto pronto vira receita: validar → precificar → empacotar → hospedar → cobrar → proteger → contas → regularizar → divulgar → medir.

---

## Restrições
A resposta **não deve conter**: código; exemplos de implementação; configuração detalhada; documentação técnica aprofundada; decisão fechada de arquitetura; nem prescrição de ferramenta única. **Pode** citar categorias de solução e, no máximo, um exemplo ilustrativo entre parênteses.

## Formato de saída
Conciso e econômico em tokens; etapas numeradas na ordem acima; linguagem clara e objetiva; foco no panorama geral. Suposições declaradas no início. Profundidade alto-nível mesmo com mais etapas — completude **na cobertura**, não no detalhe.

## Objetivo esperado
Ao final, o leitor compreende o fluxo macro completo para transformar um sistema funcional em produto que gera receita — com base sólida para as etapas seguintes de detalhamento técnico e execução.

---

## Fontes das práticas validadas
- Paddle — How to evaluate a Merchant of Record: https://www.paddle.com/resources/how-to-evaluate-a-merchant-of-record
- Freemius — Best Merchant of Record for software developers: https://freemius.com/blog/best-merchant-of-record-software-developers/
- Maxio — Guide to SaaS pricing models & best practices: https://www.maxio.com/blog/guide-to-saas-pricing-models-strategies-and-best-practices
- Built This Week — Product launch checklist: https://www.builtthisweek.com/blog/product-launch-checklist-2025
- Hotmart — MEI para vender produtos digitais: https://hotmart.com/pt-br/blog/mei-para-vender-produtos-digitais
- eNotas — Nota fiscal para venda de produtos digitais: https://enotas.com.br/blog/nota-fiscal-para-a-hotmart/
