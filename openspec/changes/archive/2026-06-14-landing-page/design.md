## Context

O projeto FlowNC precisa de uma página de vendas (landing page) otimizada para o público B2B de chão de fábrica (ferramentarias, oficinas de usinagem) para capturar leads e apresentar os planos de assinatura. A landing page deve residir na pasta `site/` do repositório, mantendo isolamento do código da aplicação em Python (`flownc/`), mas seguindo a risca a identidade visual "Precisão Laranja" do mockup v4.

## Goals / Non-Goals

**Goals:**
- Criar uma landing page de carregamento rápido e responsiva (Mobile, Tablet, Desktop).
- Implementar copy focada nas dores financeiras (parada de máquina, colisão de cabeçote, custos de refugo).
- Seguir a risca a identidade visual do mockup v4 (fundo claro geral, topo/footer/hero em slate escuro, laranja reservado estritamente para CTAs primários).
- Construir um simulador interativo de código G funcional no navegador para demonstrar substituições em lote de forma prática.
- Oferecer interatividade simples e elegante para alternador de preços (anual/mensal) e sanfonas de FAQ.
- Coletar leads de newsletter/interesse no rodapé com feedback imediato via JS e persistência em memória local (para posterior envio a uma API ou planilha).

**Non-Goals:**
- Não integrar com backend dinâmico ou banco de dados nesta etapa.
- Não processar pagamentos de verdade via Stripe/Gateway nesta entrega (será apenas direcionamento visual/simulação de cliques nos botões dos planos).
- Não utilizar frameworks pesados de JS (React, Vue, Next.js) ou utilitários complexos (Tailwind, Sass) que adicionem etapas de build. O site deve rodar abrindo diretamente o `index.html`.

## Decisions

### 1. Stack Tecnológica: Vanilla HTML, CSS e JavaScript
- **Escolha**: HTML5 semântico, Vanilla CSS e Vanilla JS puro, sem compiladores ou bundlers.
- **Racional**: Garante zero dependências, carregamento instantâneo, compatibilidade total com navegadores e simplicidade de manutenção. Qualquer desenvolvedor consegue rodar o site localmente simplesmente abrindo o arquivo `index.html` ou usando um live server simples.

### 2. Sistema de Design base CSS Variables
- **Escolha**: Definir todos os tokens de cores de `PALETA_PRECISAO_LARANJA.md` e tipografia IBM Plex Sans/Mono na raiz `:root` do arquivo CSS.
- **Racional**: Centraliza as decisões de design, facilitando ajustes futuros de cores se necessário. O laranja `#E85D04` será restrito a CTAs primários e badges "em edição".

### 3. Simulador de Código G com JavaScript Local
- **Escolha**: Um script JavaScript simples que gerencia o estado do simulador de G-code em 3 colunas/painéis (Original → Ação → Resultado).
- **Racional**: Demonstrar a transformação visual de G-code sem requisições HTTP ao app ou servidor. Os trechos de código e a lógica de substituição são definidos estaticamente em JS e animados em loop ou por interação com hover/clique.

### 4. Layout Responsivo com CSS Flexbox e Grid
- **Escolha**: Uso de CSS Grid para a tabela comparativa de planos e para os 3 painéis do simulador (com fallback de empilhamento vertical via media queries no Mobile).
- **Racional**: Layout robusto, moderno e flexível que não quebra em dispositivos móveis.

## Risks / Trade-offs

- **[Risco] Dependência de JS para o Simulador e FAQ** → Se o JS do usuário estiver desabilitado, o simulador exibirá um estado estático padrão e o FAQ ficará aberto por padrão.
- **[Risco] Envio de leads sem backend** → Sem backend ativo, o formulário de leads salvará as submissões localmente (ex: LocalStorage ou console.log) com uma mensagem de sucesso simulada. Posteriormente, este formulário será conectado à API de e-mail/CRM escolhida.
