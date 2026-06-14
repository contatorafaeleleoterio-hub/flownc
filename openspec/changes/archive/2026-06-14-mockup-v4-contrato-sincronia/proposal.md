## Why

O mockup `mockups/painel-final.v4.html` é, por contrato, a **única versão alvo** e o
desenho aprovado do produto. Mas nas últimas sessões o fluxo se inverteu: várias
decisões foram propostas, ajustadas e implementadas **direto no app** (tela Lote), e o
mockup ficou para trás. Hoje ele ainda mostra backup por toda parte, o compositor antigo,
a lista de programas em popup e o conceito de "configuração = lote inteiro" — tudo já
superado no app. Isso quebra a função do mockup como fonte de verdade: quem olhar o
contrato visual vê algo diferente do que roda.

O Mestre decidiu: (1) **sincronizar o mockup** de forma integral com tudo que foi
proposto e ajustado nas changes recentes, e (2) **inverter o fluxo daqui pra frente** —
toda alteração e ajuste nasce **primeiro no mockup** (contrato), e só depois é portado
para o app.

## What Changes

- **Sincronizar o mockup com `lote-compositor-edicoes-inline`:**
  - Aba "Trocar código" do compositor **compacta** (menos vão vertical).
  - Lista de programas de uma edição vira **acordeão inline** dentro do cartão (a linha
    cresce empurrando os cartões seguintes), no lugar do popup flutuante.
  - **Configuração = uma troca** (origem → destino): ao carregar, **preenche os campos do
    compositor** (não monta lote); seletor de configuração legível (fim do fundo escuro).
  - Balanceamento: painel direito (Lote de edições) **mais largo**, painel esquerdo
    (Programas) mais compacto.
- **Sincronizar o mockup com `remover-backup` (BREAKING no mockup):** remover todo o
  backup do desenho — chip "📁 backup" no topo, "Pasta de backup" no salvar configuração,
  a `backup-line` da conferência ("🛡 Ao publicar… · Mudar pasta"), o backup no Histórico
  e o modal "Restaurar originais", além dos textos de intenção que prometem backup. A
  garantia passa a ser só **gravação atômica + conferência dupla SHA-256**.
- **Sincronizar o mockup com `abrir-programas-filtro-todos`:** onde o mockup descreve o
  diálogo "+ Adicionar programa(s)…", refletir que o filtro padrão é "Todos os arquivos".
- **Oficializar o fluxo "mockup primeiro":** registrar nos docs (CLAUDE.md / CONTEXTO-IA)
  que o mockup v4 é o contrato e que toda mudança começa nele.

## Capabilities

### New Capabilities
- `contrato-mockup-primeiro`: o mockup v4 é o contrato visual e de decisões; toda
  alteração nasce primeiro nele e o app deve refletir o mockup (sincronia obrigatória).

### Modified Capabilities
<!-- nenhuma — a sincronia do markup não muda requisitos de comportamento do app. -->>

## Impact

- `mockups/painel-final.v4.html` — markup, CSS e JS da tela Lote, Conferência e Histórico
  (remoção de backup; compositor compacto; acordeão inline; configs por troca; filtro).
- `CLAUDE.md` (raiz) e `docs/CONTEXTO-IA.md` — registrar o fluxo "mockup primeiro".
- Sem mudança em `flownc/` (app já implementado pelas changes de origem).
