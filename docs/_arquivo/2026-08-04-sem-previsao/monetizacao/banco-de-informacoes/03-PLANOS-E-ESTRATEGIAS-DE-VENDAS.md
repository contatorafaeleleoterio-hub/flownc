# Catálogo 03: Planos Validados, Estratégias de Vendas e ROI

> **Categoria:** Estratégia de Negócio e Comunicação · **Status:** Quase-Canônico (Diretrizes de Vendas)
> **Objetivo:** Orientar a construção de páginas web, simulações financeiras e transição dos períodos Beta/Assinatura.

---

## 1. `14-COPY-DOIS-CENARIOS.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md`
- **Tamanho:** 42 KB · **Tipo:** Especificação Completa de Copy dos 2 Momentos do Produto
- **Resumo e Conteúdo-Chave:**
  - **Cenário 1 (Beta / Aquisição - Ativo):** Vende alívio da dor, agilidade ("uma tarde de edição reduzida a minutos") e risco zero (offline, sem instalação, grátis no beta).
  - **Cenário 2 (Monetização / Assinatura - Pausado/Pronto para Ativação):** Vende a aversão à perda de tempo e segurança, ancorando R$ 29/mês como "menos de R$ 1 por dia" e apresentando garantia de 30 dias.
- **Quando o Agente deve usar:**
  - **Obrigatório:** Sempre que for criar ou alterar qualquer página de vendas (`site/v3/d.html`, `index.html`, etc.). A copy da página deve ser extraída deste documento.

---

## 2. `CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/CALCULADORA-TRAFEGO-INVESTIMENTO-RETORNO.md`
- **Tamanho:** ~3,5 KB · **Tipo:** Especificação de Funil de Mídia e Viabilidade Financeira
- **Resumo e Conteúdo-Chave:**
  - Modelagem interativa (que conecta com o protótipo HTML `flownc-calculadora-trafego-investimento-retorno.html`).
  - Projeta tráfego pago (CPC), conversão de leads (1–20%), conversão em clientes pagantes (1–50%), Faturamento, Lucro Líquido, CAC (Custo de Aquisição) e LTV (Lifetime Value).
- **Quando o Agente deve usar:**
  - Para testar ou simular o impacto de mudanças de preço na sustentabilidade de campanhas de tráfego pago no Google Ads ou LinkedIn.

---

## 3. `PLANO-BETA-TESTADORES.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md`
- **Tamanho:** ~12 KB · **Tipo:** Plano de Operação e Expiração do Beta Aberto
- **Resumo e Conteúdo-Chave:**
  - Define o funcionamento do funil de testadores durante o período Beta (`01/09/2026`).
  - Regras de captura de e-mails, entrega do executável portátil `.zip` e transição futura dos beta testers para o plano Fundador.
- **Quando o Agente deve usar:**
  - Para verificar ou refatorar o comportamento da trava de expiração (`beta_guard.py`) e avisos na ponte visual (`web_bridge.py`).

---

## 4. `PRECIFICACAO.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/PRECIFICACAO.md`
- **Tamanho:** ~8 KB · **Tipo:** Matriz Inicial de Preços e Posição de Mercado
- **Resumo e Conteúdo-Chave:**
  - Documento pioneiro que definiu a divisão em Fase 1 (Pessoal R$ 29) e Fase 2 (Empresa R$ 49/posto), âncoras de mercado e as 5 pendências estratégicas originais.
- **Quando o Agente deve usar:**
  - Para consulta rápida da evolução e justificativa dos preços do projeto.

---

## 5. `CONTEXTO-ESTRATEGICO.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/CONTEXTO-ESTRATEGICO.md`
- **Tamanho:** ~9 KB · **Tipo:** Dossiê Unificado de ICP, Objeções e Provas
- **Resumo e Conteúdo-Chave:**
  - Perfil detalhado de 2 personas: **O Operador / Programador (Usuário)** e **O Dono da Usinagem (Decisor)**.
  - Banco de 5 objeções reais (Notepad++ grátis, controlador antigo, TI que não deixa instalar, CAM que já faz código, medo de comprar) com as respectivas **Respostas e Provas**.
- **Quando o Agente deve usar:**
  - Para garantir que a linguagem do painel ou do site atenda simultaneamente as dores do técnico e do empresário.
