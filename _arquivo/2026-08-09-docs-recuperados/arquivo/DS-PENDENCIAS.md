# DS-PENDÊNCIAS — o que falta para fechar o Design System

**Versão: 1.0.0** · Criado: 2026-06-19
> Documento de trabalho para a **próxima sessão**. O Mestre vai percorrer item a item e definir cada um. Quando todos estiverem ✅, o DS está fechado e liga-se o "pronto" → daí parte o mockup do redesign do Lote.

## Definição do Mestre (escopo do DS)
O Design System cobre **apenas**: regras de **cor**, regras de **botões**, e **como cada item se comporta**. Pop-up/carregando/skeleton/toast NÃO entram aqui — são camada de *tela*, vão no mockup.

## Já existe no catálogo (`docs/_canonico/design-system.html`) — não refazer
Cores · Fundações (espaçamento, raio, elevação) · Tipografia · Botões (formas e estados) · Menu/rail + Lista (estrutura e seleção) · Seção recolhível + campos · Campos de formulário (estados) · Controles (liga/desliga, segmentado, seletor) · Etiquetas, progresso e avisos · O que NÃO usar · (Vendas) · (Marca & Favícon).

---

## FRENTE 1 — Estados de cada item (comportamento visual)
Cravar como cada elemento reage. Para CADA um, definir: **repouso · hover · foco de teclado · pressionado · desabilitado** (e quando houver: selecionado/ativo, erro, carregando).
- [ ] Botão primário (laranja) — confirmar os 5 estados (já há base; revisar foco de teclado e pressionado)
- [ ] Botão secundário / contorno
- [ ] Botão de perigo (Excluir / lixeira)
- [ ] Botão-ícone (sem texto)
- [ ] Campo de texto / busca — foco, preenchido, erro, desabilitado
- [ ] Dropdown / combo — fechado, aberto, item em hover, item selecionado
- [ ] Aba (do compositor) — ativa, inativa, hover, foco
- [ ] Caixinha de seleção (checkbox) — marcada, desmarcada, hover, foco
- [ ] Toggle (liga/desliga) — confirmar foco de teclado
- [ ] Item de lista / linha (Programas) — repouso, hover, selecionado, foco
- [ ] Item de menu (rail) — ativo (barra laranja), hover, foco
- [ ] Cartão de alteração — repouso, hover, destacado "editando", órfão (amarelo)

## FRENTE 2 — Sistema de ícones
- [ ] Definir conjunto único de ícones (substituir glifos soltos ✓ ⌄ ▶ ✎ ✕ ⧉ ↶ ↷ ⚠)
- [ ] Tamanho padrão (ex.: 16/20/24 px) e espessura de traço
- [ ] Cor por contexto (neutro, ação, perigo, desabilitado)
- [ ] Mapa ícone → significado (editar, duplicar, excluir, adicionar, desfazer, refazer, alerta, expandir)

## FRENTE 3 — Componentes do app a catalogar (com sua regra fixa)
Itens que o mockup do Lote vai reusar e que ainda NÃO estão no catálogo:
- [ ] Dropdown **pesquisável** aberto (com campo de busca + lista filtrada)
- [ ] Abas do compositor (4 abas: Substituir · Inserir bloco · Renomear · Remover código)
- [ ] **Cartão de alteração** (resumo read-only + escopo + barra de ações Editar/Duplicar/Excluir)
- [ ] **Chip removível** (etiqueta com ✕)
- [ ] **Tooltip** (balão de ajuda / prévia em hover)
- [ ] **Tabela / lista estilo Explorer** (colunas Nome/Modificado/Tamanho, larguras fixas)
- [ ] **Barra de progresso sutil** (~4px, laranja com seta, sem números) — confirmar regra
- [ ] **Drop zone** (área de soltar arquivo/pasta) — se for usada
- [ ] **Editor de código** (área monoespaçada com numeração) — se for catalogado aqui
- [ ] **Scrollbar** estilizada (claro/escuro)
- [ ] Acordeão de programas dentro da Receita

## FRENTE 4 — Acessibilidade básica (regra transversal, parte do "comportamento")
- [ ] `:focus-visible` real e visível em TODOS os itens interativos (anel azul, conforme paleta)
- [ ] Área de clique mínima (≥ 24px) em botões-ícone, caixinhas e chips
- [ ] Papéis/rótulos (aria) nos controles principais — confirmar se entra no DS ou fica pro app

---

## Como conduzir na próxima sessão
1. Abrir `docs/_canonico/design-system.html` lado a lado com este checklist.
2. Percorrer Frente 1 → 2 → 3 → 4, o Mestre decide cada item, eu aplico no catálogo.
3. Ao marcar tudo ✅: subir versão do CONTEXTO, marcar DS = **FECHADO**, então partir para refinar `docs/PROPOSTA-REDESIGN-LOTE.md` e só depois o mockup.

> Paridade claro/escuro: cada decisão precisa valer nos DOIS temas.
> Dívida pendente: paleta do app (`flownc/ui/theme.py` + `style.qss`) ainda na cor antiga — portar só DEPOIS do DS fechado.
