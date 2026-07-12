# Relatório de Descoberta (Fase 1)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Inventário de Análise concluído, aguardando validação para avanço à Fase 2.
> **Modo:** Refatoração de interface existente (mockup experimental de ponto zero em cópia separada).

---

## 1. Estrutura de Pastas e Arquitetura Relacionada ao Escopo

O escopo da refatoração está focado no arquivo do painel visual, que foi copiado para:
- `docs/experimento-ponto-zero/01-PAINEL-CONTRATO-VISUAL.html` (Mockup experimental)

Os arquivos de referência e apoio no projeto original que ditam os padrões técnicos e visuais são:
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — Contrato visual do painel em produção.
- `docs/_canonico/02-CONTEXTO-FLOWNC.md` — Fonte única de verdade de regras de negócio e evoluções de produto.
- `docs/_canonico/03-DESIGN-SYSTEM.html` — Página do Design System (HTML de tokens).
- `docs/_canonico/04-DESIGN-SYSTEM.md` — Manual da Marca e documentação dos tokens do Design System.
- `docs/_canonico/09-GUIA-INTERACOES.md` — Guia de comportamentos, estados e atalhos do aplicativo.
- `flownc/assets/fonts/` — Pasta de fontes locais (IBM Plex Sans/Mono) carregadas via `@font-face`.
- `docs/logo/` — Ativos oficiais da logo (imagens e ícones).

---

## 2. Tecnologias e Padrões de Design em Uso no Front-end

- **Tecnologias Core:** HTML5 semântico, CSS3 Vanilla (tokens e variáveis customizadas), JavaScript nativo (ES6) síncrono e assíncrono.
- **Bibliotecas Embarcadas:** CodeMirror 6 (embutido offline em `codemirror.bundle.js` para realce de sintaxe G-code no editor deslizante).
- **Tipografia:** IBM Plex Sans (para a interface e controles) e IBM Plex Mono (para nomes de arquivo, coordenadas, numeração de linhas e código G-code).
- **Paleta de Cores (Design System v4.0.0):**
  - Ações Primárias (CTAs): Laranja `#E85D04` (`--accent`) com texto escuro `#21130A` (`--on-accent`).
  - Estrutura e Foco: Azul `--brand-blue` (`#2E6BE6`), Slate-frio para neutros e bordas.
  - Semânticos: Verde `--ok` (sucesso), Vermelho `--err` (erro/conflitos), Amarelo `--warn` (avisos/órfãs).
- **Movimento e Animações:** Transições curtas CSS (`--t-fast: .12s`, `--t: .18s`, `--t-slow: .3s`) com respeito a acessibilidade de movimento (`prefers-reduced-motion: reduce`).

---

## 3. Mapeamento de Componentes Reutilizáveis (HTML/CSS)

Para a nova Área de Trabalho, os seguintes componentes e classes já disponíveis no painel serão reaproveitados:
- **Tabela Explorer (`.exprow` e `.exphead`):** Estrutura em Grid CSS de 6 colunas (`28px minmax(0,1fr) 60px 80px 116px 76px`) com responsividade interna a 1280px e 1080px.
- **Chips e Avisos (`.chip` / `.aviso`):** Tags horizontais de 24px com ícone e ações rápidas ✎ (corrigir) e ✕ (remover) integradas em `:hover` e foco.
- **Badges de Conclusão (`.edited-mark`):** Tags `.planned` (neutro com número), `.done` (✓ verde) e `.partial` (âmbar com `n/m`).
- **Gaveta Inline da Linha (`.exprow-expand`):** Accordion vertical que desliza sob a linha do arquivo.
- **Modal Overlay (`.modal-overlay`, `.modal-box`):** Estrutura de diálogos para confirmações, progresso de gravação e relatório.
- **CodeCombo (`.cc`):** Dropdown pesquisável com autocomplete e favoritos.
- **Painel Direito Deslizante (`.editwrap` / `.side-panel`):** Gaveta de edição rápida (G-code via CodeMirror 6) ou importador de arquivos.

---

## 4. Estado de Implementação Atual das Funcionalidades

- **Tela de Edições em Lote:** Funcional no painel de produção com 4 abas no topo, lista plana de arquivos (com chips e gavetas de detalhe) e rodapé de resumo.
- **Tela de Verificação:** Funcional no painel de produção com tabela dedicada de códigos checados.
- **Editor de Código:** Funcional e integrado na gaveta deslizante utilizando CodeMirror 6.
- **Seletor de Máquinas e Snippets:** Estáveis.
- **Área de Trabalho Agrupada por Ponto Zero:** **Não implementada**. O objetivo deste trabalho é criar o mockup experimental dessa área de trabalho a partir do contrato visual clonado.

---

## Checklist de Saída da Fase 1
- [x] Relatório cobre a estrutura, tecnologias, componentes reutilizáveis e estados das features.
- [x] Nenhuma solução ou melhoria do agrupamento de ponto zero foi descrita (limitado a inventariar o que já existe).
- [ ] Confirmação do usuário/mestre para prosseguir.
