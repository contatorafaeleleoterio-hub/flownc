# Plano 01 — Manual da Marca & Evolução do Design System Canônico

> **Alvo Principal:** `docs/_canonico/03-DESIGN-SYSTEM.html` e `docs/_canonico/04-DESIGN-SYSTEM.md`
> **Origens Integradas:** `docs/marketing/02-DS-PAGINA.html` (absorvido e fundido)
> **Status:** CONCLUÍDO (100% Executado e Validado — v4.0.0)
> **Revisão v1.1 (2026-07-04):** decisão 🔶 da sessão 8 RESOLVIDA — **mantém IBM Plex Sans/Mono e a paleta atual do DS** (azul `#2E6BE6` · laranja `#E85D04`); a proposta Inter + paleta HSL de 6 cores foi **descartada**. Âncoras de linha reconferidas por grep contra o HTML real (2174 linhas): ícones `:1834`/`:1883`, v2.4.0 `:1912`, ITEM-13 `:2020`, ITEM-05 `:2037`, aliases `--sp` `:17–20`, botões de abas `:1077–1080`, placeholder Vendas `:2071–2100`. Este plano **preserva todos os valores de tokens** — só reorganiza estrutura e navegação.

---

## 1. Objetivo e Escopo

O arquivo `docs/_canonico/03-DESIGN-SYSTEM.html` (atualmente com 2174 linhas) é a fonte de verdade dos tokens e componentes do FlowNC. No entanto, sua estrutura atual baseia-se em 4 abas acionadas por botões no topo (`1·App Claro`, `2·App Escuro`, `3·Vendas & Criativos`, `4·Manual identidade visual`), apresentando problemas estruturais: o Manual da Marca vem em último lugar, a aba Vendas é um placeholder genérico, não há menu lateral de navegação e existem redundâncias históricas acumuladas.

O objetivo deste plano é **refatorar integralmente o HTML e seu documento espelho em Markdown (`04-DESIGN-SYSTEM.md`)**, transformando o Design System em um **Manual da Marca interativo e definitivo**, adotando o padrão visual de menu lateral fixo (inspirado no `02-DS-PAGINA.html`), unificando tokens e preenchendo lacunas sem quebrar nenhum componente visual ou comportamento do aplicativo ao ar.

### Restrições Inegociáveis (Guarda-corpo):
- **Preservação de Valores de Tokens:** Os valores hexadecimais, espaçamentos, raios e escalas tipográficas do app permanecem **intactos por padrão**.
- **Regra do Alerta Laranja (🔶):** Qualquer alteração proposta em valores de tokens ou componentes visuais existentes deve ser explicitamente marcada com o ícone **🔶** no código e no relatório da sessão, requerendo aprovação prévia do Mestre antes da fusão.
- **Sincronização Obrigatória:** Nenhuma sessão do P1 é considerada concluída sem a respectiva atualização em `04-DESIGN-SYSTEM.md` e verificação no script de integridade (`flownc/.venv/Scripts/python.exe tools/verificar_projeto.py`).

---

## 2. Nova Arquitetura do Manual da Marca (Menu Lateral Fixo)

A navegação por 4 botões no cabeçalho será substituída por um **Menu Lateral Fixo (`.sidebar-nav`)**, organizando o conteúdo em uma hierarquia lógica e progressiva:

```
[00] APRESENTAÇÃO DA MARCA (Capa Institucional)
     ├── História, Missão e Visão de Longo Prazo
     ├── O Chão de Fábrica e o Público-Alvo (B2B / Gestores)
     └── Logomarca Oficial (Regras, respiro, variações e proibições de recriação)

[01–03] FUNDAMENTOS VISUAIS
     ├── 01. Cores e Temas (Toggle dinâmico Claro ↔ Escuro ↔ Vendas VC)
     │        Paleta ATUAL do DS preservada (valores intocados — decisão v1.1):
     │        • Azul marca:    #2E6BE6 (--brand-blue) · claro #5AA0FF
     │        • Laranja ação:  #E85D04 (--brand-orange / --accent) · claro #FF7A1E
     │        • Demais tokens de superfície/semânticos: os já definidos no :root
     │        Regra: cards documentam HEX (canônico) + contraste WCAG; sem re-tokenização.
     ├── 02. Tipografia (IBM Plex Sans + IBM Plex Mono — decisão v1.1: MANTIDAS)
     │        • Família primária: IBM Plex Sans (arquivos locais em flownc/assets/fonts,
     │          já empacotados no app — pesos 400/600/700)
     │        • Família mono: IBM Plex Mono (números e G-code — pesos 500/600/700)
     │        • Carregamento: @font-face local com font-display: swap (já existente)
     │        • Documentar a escala tipográfica e line-heights reais em uso no DS
     └── 03. Espaçamento, Raios, Sombras e Micro-movimento

[04+] COMPONENTES DO APLICATIVO (UI Desktop / WebEngine)
     ├── Botões, Ações e Barras de Ferramentas (.cta, .ghost, .iconly)
     ├── Chips de Alteração e Compositor de Abas (Lote)
     ├── Editor 2D (CodeMirror 6, Gutter, Sintaxe G-Code)
     ├── Modais, Toasts, Gavetas (.drawer-rail) e Popovers
     └── Seletor de Máquinas e Perfis Isolados

[PÁGINA DE VENDAS & SITE] (Conteúdo fundido do 02-DS-PAGINA.html)
     ├── Tema Claro VC (Vendas & Criativos) e Variáveis Específicas
     ├── Estrutura e Modelo de Página (Hero, Dores, Solução, ROI, FAQ)
     ├── Componentes de Conversão (Formulário, Accordion SmartScreen, Calculadora)
     └── Diretrizes de Imagens e SVGs Semânticos (Especificações)

[PEÇAS FUTURAS & MÍDIA] (Substitui o antigo placeholder da aba 3)
     ├── Templates de E-mail de Boas-vindas e Fim de Beta
     ├── Cards para Redes Sociais e LinkedIn (B2B Autoridade)
     └── Banners e Criativos para Anúncios (Ângulo: "Máquina Rodando Sem Parar")

[ANTIPADRÕES & DIRETRIZES DE USO]
     ├── O que NÃO Fazer (Erros visuais, contrastes incorretos, UI genérica)
     └── Voz & Tom (Comunicação "Chão de Fábrica", sem burocracia ou termos em inglês puro)

[GOVERNANÇA & CHANGELOG]
     ├── Registro Histórico de Evolução (Dedup de seções espalhadas)
     └── Regras de Manutenção e Porteiro
```

---

## 3. Auditoria de Refino e Checklist de Limpeza (Ancorada em Linha)

O refatoramento executará a limpeza sistemática dos seguintes itens mapeados em `03-DESIGN-SYSTEM.html`:

| Item Auditado no HTML Atual | Localização (Linhas) | Diagnóstico | Ação de Refatoração no Novo Manual |
| :--- | :--- | :--- | :--- |
| **Aba "Vendas & Criativos"** | `2071–2100` | Placeholder genérico contendo apenas texto bobo ("Bloco de benefício"). | **Substituir** por conteúdo real: fusão do `02-DS-PAGINA.html` (tokens VC, componentes de conversão) + nova seção de **Peças Futuras**. |
| **Seções Duplicadas de Ícones** | `1834` ("Ícones recomendados") e `1883` ("Ícones e acessibilidade visual") | Existem duas seções listando ícones e SVGs operacionais com regras fragmentadas. | **Unificar** em uma única seção canônica de Ícones & Ilustrações Vetoriais no módulo de Componentes do App. |
| **Seção "v2.4.0 · Edições em Lote"** | `1912` | Bloco solto descrevendo funcionalidades e histórico de lote no meio dos componentes. | **Integrar** os componentes de lote na seção respectiva; mover o texto explicativo/histórico para **Governança & Changelog**. |
| **Blocos Soltos ITEM-13 / ITEM-05** | `2020` (ITEM-13, estados da alteração) e `2037` (ITEM-05, badge de conclusão) | Registros de implementação das melhorias de UX (Situações e Badges) jogados no final do doc. | **Incorporar** os componentes na documentação oficial de Chips/Badges; mover notas de versão para o **Changelog**. |
| **Aliases de Espaçamento Duplicados** | `17–20` | Escala canônica `--sp-4…--sp-64` (`:17–18`) coexiste com aliases `--sp-2`, `--sp-6`, `--sp-10`, `--sp-14`, `--sp-20` (`:20`) apontando para os mesmos valores. | **Avaliar (🔶)**: Se não utilizados pelo app/painel, remover para limpar o `:root`; se em uso, documentar como alias legado no bloco de Fundamentos. |
| **Lacuna: Voz & Tom** | *Inexistente* | Ausência de diretrizes redacionais e verbais para a interface e marketing. | **Criar** seção canônica definindo a linguagem direta, técnica, honesta e sem invenções ("oficina" ➔ "fábrica", etc.). |
| **Lacuna: Ponte App ↔ Site** | *Inexistente* | Faltam regras documentando a herança e sobreposição de tokens entre `--brand-blue` e `--vc-primary`. | **Documentar** a tabela de equivalência e isolamento de escopo entre App (Escuro/Claro) e Site (VC). |

---

## 4. Detalhamento das Sessões de Execução (Atômicas)

### Sessão S1 — Estrutura Base, Menu Lateral Fixo e Capa de Apresentação
- **Objetivo:** Reestruturar o esqueleto de `03-DESIGN-SYSTEM.html` para adotar navegação lateral fixa, removendo os 4 botões de abas superiores, e implantar a seção `[00] Apresentação da Marca` como página inicial por padrão.
- **Arquivos-chave:** `03-DESIGN-SYSTEM.html` (botões de abas `:1077–1080`; Manual identidade visual `:2101–2174`), `02-DS-PAGINA.html` (padrão real: `.doc-nav` fixo de 264px, `:100–113`).
- **Ações:**
  1. Criar o container `.layout-root` dividindo a tela em `.sidebar-nav` (largura fixa 264px como no `.doc-nav` do `02-DS-PAGINA.html`, scroll independente) e `.main-content` (área fluida à direita).
  2. Implementar o menu de navegação com links âncora e destaque de seção ativa via IntersectionObserver JS.
  3. Mover e consolidar o atual "Manual identidade visual" (que estava no final do doc) para a seção `[00]`, fundindo com a introdução institucional do `02-DS-PAGINA.html`.
- **Critério de Conclusão Mensurável:** HTML renderiza com menu lateral fixo e funcional a 60fps. Ao abrir o arquivo no navegador, a primeira visão é a Apresentação da Marca e as regras da Logomarca oficial. Zero quebra de layout.
- **Gate de Aprovação:** Reportar diff estrutural e aguardar "pode seguir" do Mestre.

### Sessão S2 — Fundamentos Visuais e Toggle de Temas (Claro ↔ Escuro ↔ VC)
- **Objetivo:** Organizar a seção `[01–03] Fundamentos Visuais`, implementando um seletor dinâmico de tema (Toggle na barra superior da área de conteúdo) que alterna as variáveis CSS globais em tempo real para auditoria visual.
- **Arquivos-chave:** `03-DESIGN-SYSTEM.html` (bloco de tokens `:root`, `:15–75` — escala `--sp` em `:17–20`, cores da marca em `:32` e `:44`).
- **Ações:**
  1. Consolidar as tabelas de cores em cards visuais interativos (exibindo swatch, HEX canônico e razão de contraste WCAG). **Valores intocados** — azul `#2E6BE6`, laranja `#E85D04` e demais tokens do `:root` permanecem exatamente como estão (decisão v1.1).
  2. Criar o botão de Toggle de Temas no cabeçalho do conteúdo (`[ ☀️ App Claro ] [ 🌙 App Escuro ] [ 🎨 Site VC ]`), injetando a classe no `<body>` (`.theme-dark`, `.theme-light`, `.theme-vc`).
  3. Auditar e marcar com 🔶 qualquer alias de espaçamento (`--sp-2/-6/-10/-14/-20`, `:20`) candidato a remoção.
  4. **Documentar a tipografia IBM Plex** (decisão v1.1 — sem migração): IBM Plex Sans (interface, pesos 400/600/700) + IBM Plex Mono (números/G-code, pesos 500/600/700), `@font-face` local de `flownc/assets/fonts` com `font-display: swap` (já existente em `:8–13`). Registrar a escala tipográfica e line-heights reais em uso.
  5. Documentar escalas de espaçamento (4px grid) e sombras com valores concretos.
- **Critério de Conclusão Mensurável:** Alternância entre os 3 temas muda instantaneamente as cores de fundo, borda e texto de todas as tabelas e exemplos demonstrativos na tela sem reload. Contraste WCAG ≥4.9:1 preservado e exibido nos cards. Tipografia IBM Plex Sans/Mono renderizada corretamente em todos os temas, com valores de token idênticos aos de antes da refatoração.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S3 — Componentes do App e Dedup de Ícones/Lote
- **Objetivo:** Reorganizar a documentação de componentes de UI do aplicativo desktop (`[04+]`), eliminando as duplicações de ícones e integrando os blocos históricos dispersos de edições em lote e UX.
- **Arquivos-chave:** `03-DESIGN-SYSTEM.html` (linhas 180–2070).
- **Ações:**
  1. Unificar as duas seções de ícones (`:1834` e `:1883`) em uma matriz única com busca/filtro visual e botão de copiar código SVG.
  2. Incorporar os componentes soltos da v2.4.0 (`:1912`) e das melhorias ITEM-13 (`:2020`) e ITEM-05 (`:2037`) nas seções canônicas de *Chips de Alteração*, *Badges de Status* e *Compositor de Abas*.
  3. Mover os textos narrativos de histórico dessas seções para a nova aba de *Changelog*.
- **Critério de Conclusão Mensurável:** Todas as classes de botão catalogadas no DS (`.btn`, `.cta`, `.ghost`, `.iconly`, etc.), chips e modais estão renderizados em ambiente de teste limpo, sem seções duplicadas ou blocos de texto histórico órfãos.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S4 — Fusão do Site/Vendas e Criação de "Peças Futuras"
- **Objetivo:** Absorver o conteúdo do `02-DS-PAGINA.html` na nova seção *Página de Vendas & Site*, eliminar o placeholder da antiga aba 3 e criar a documentação canônica de *Peças Futuras & Mídia*.
- **Arquivos-chave:** `03-DESIGN-SYSTEM.html` (linhas 2071–2100), `02-DS-PAGINA.html` (arquivo inteiro).
- **Ações:**
  1. Extrair os componentes de conversão (Formulário, Accordion SmartScreen, Card de ROI, Badges B2B) do `02-DS-PAGINA.html` e transplantá-los para o Manual da Marca.
  2. Criar a subseção de *Peças Futuras*, documentando especificações e templates visuais para E-mails transacionais (boas-vindas/fim de beta), Cards de Autoridade para LinkedIn e Banners de Anúncio.
  3. Criar a seção de *Voz & Tom*, estabelecendo regras de redação B2B industrial (direto, honesto, sem anglicismos desnecessários ou falsas promessas).
- **Critério de Conclusão Mensurável:** O placeholder "Bloco de benefício" desaparece por completo. O novo Manual da Marca exibe com perfeição todos os componentes da página de vendas e os guias de marketing. O arquivo `02-DS-PAGINA.html` pode ser esvaziado/movido com segurança.
- **Gate de Aprovação:** Reportar resultado e aguardar "pode seguir" do Mestre.

### Sessão S5 — Antipadrões, Changelog e Sincronização do Contrato Markdown
- **Objetivo:** Concluir o Manual da Marca criando a seção de *Antipadrões*, consolidando o *Changelog* geral e sincronizando 100% as mudanças no arquivo escrito `04-DESIGN-SYSTEM.md`.
- **Arquivos-chave:** `03-DESIGN-SYSTEM.html` (final do arquivo), `04-DESIGN-SYSTEM.md`.
- **Ações:**
  1. Montar a grade de *Antipadrões (O que NÃO Fazer)* com exemplos visuais comparativos (Correto ✅ vs. Incorreto 🚫: ex. contrastes ruins, botões genéricos, logos distorcidos, depoimentos falsos).
  2. Compilar todo o histórico de revisões (incluindo as notas removidas da S3) em uma tabela estruturada em *Governança & Changelog*.
  3. Atualizar linha por linha do `04-DESIGN-SYSTEM.md` para espelhar perfeitamente a nova estrutura numerada, os novos tokens e as novas seções do HTML.
  4. Rodar o porteiro e script de validação: `flownc/.venv/Scripts/python.exe tools/verificar_projeto.py`.
- **Critério de Conclusão Mensurável:** O script `verificar_projeto.py` retorna exit code 0 sem alertas de quebra de contrato. Os arquivos `03-DESIGN-SYSTEM.html` e `04-DESIGN-SYSTEM.md` apresentam índice idêntico e total coerência arquitetural.
- **Gate de Aprovação Final P1:** Apresentar relatório de encerramento, solicitar autorização para mover `02-DS-PAGINA.html` para `_arquivo/` e aguardar "pode seguir" para avançar ao P3/P2.

---

## 5. Plano de Verificação e Definição de Pronto (DoD)

1. **Validação Visual e Interativa no Navegador:** Abrir `03-DESIGN-SYSTEM.html` no Chromium/Edge. Verificar que o menu lateral navega suavemente, o seletor de temas alterna as cores corretamente e todos os modais/popovers de demonstração abrem sem erros no console JS.
2. **Conferência Zero-Regressão de Tokens:** Confirmar via inspeção que nenhuma classe CSS ou variável global (`--brand-blue`, `--cta-orange`, `--bg-dark`, etc.) usada por `flownc/ui/web_shell.py` ou pelo painel (`01-PAINEL-CONTRATO-VISUAL.html`) teve seu valor alterado sem marcação 🔶 e aprovação.
3. **Sincronia de Contrato Duplo:** Confirmar que todas as seções e regras presentes no HTML estão rigorosamente descritas no `04-DESIGN-SYSTEM.md`.
4. **Validação Automatizada:** Execução bem-sucedida do comando de terminal:
   ```powershell
   flownc/.venv/Scripts/python.exe tools/verificar_projeto.py
   ```
