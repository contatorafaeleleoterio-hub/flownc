## Why

Para acelerar o lançamento comercial e viabilizar a monetização do FlowNC, é necessária uma página de vendas (landing page) de alta conversão estruturada com copywriting direcionado às dores do gestor de usinagem e alinhada à identidade visual "Precisão Laranja" do mockup v4. A página deve apresentar o produto, demonstrar seu funcionamento de forma interativa e coletar leads de interesse ou direcionar para planos de assinatura de forma clara e profissional.

## What Changes

- Criação da pasta `site/` na raiz do projeto para abrigar a landing page.
- Implementação de `site/index.html` contendo a estrutura semântica HTML5, otimização de SEO e a cópia de alta conversão.
- Implementação de `site/style.css` com CSS Vanilla contendo os tokens visuais, fontes IBM Plex Sans/Mono, e design responsivo (desktop, tablet, mobile).
- Implementação de `site/js/main.js` para gerenciar as seguintes interações dinâmicas da página:
  - Simulador interativo de G-code mostrando a transformação antes/depois de uma alteração em lote.
  - Toggle de preços (mensal vs. anual) com descontos nos cards de planos.
  - FAQ com efeito sanfona (accordion) suave.
  - Validação regex do formulário de captura de leads no footer.
- Adição dos assets gráficos em `site/assets/` (logo, imagem Open Graph, etc.).

## Capabilities

### New Capabilities

- `landing-page`: Desenvolvimento e estruturação da landing page de vendas do FlowNC na pasta `site/`, incluindo simulador de código G, tabela de planos com alternador e FAQ interativo.

### Modified Capabilities

<!-- Nenhuma funcionalidade existente do aplicativo desktop ou core está sendo modificada em seus requisitos. -->

## Impact

- **Código Existente**: Nenhum. O código do aplicativo Python/PySide6 em `flownc/` permanece intacto.
- **Novas Dependências**: Nenhuma (CSS e JS vanilla). Fontes IBM Plex Sans e Mono serão carregadas dinamicamente via Google Fonts no HTML.
- **Estrutura de Arquivos**: Adição da pasta e dos arquivos estáticos em `site/`.
