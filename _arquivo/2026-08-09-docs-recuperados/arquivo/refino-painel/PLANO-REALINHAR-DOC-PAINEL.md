# Plano — Realinhar TODA a documentação + Design System ao mockup refinado (fonte única)

> **Status:** plano aprovado para execução. Escopo = documentação + Design System (sem OpenSpec, sem port Qt).
> **Fonte da verdade:** mockup refinado aprovado 24/06/2026.

## Contexto

Foi aprovado um **mockup refinado** do painel principal do FlowNC, hoje em
`docs/operacional/refino-painel/mockup-refinado.html` (24/06/2026). Ele é a versão definitiva e
**única fonte da verdade** de como o painel deve ser.

O problema: durante a implementação e ao longo das sessões, a documentação acumulou referências a
**vários** mockups e a um design anterior, gerando divergências e ambiguidade. Mapeamento confirmou três falhas:

1. **Conflito de contrato (qual arquivo é a verdade).** Coexistem `mockups/FlowNC_painel_final_aprovado.html`
   (21/06), `docs/operacional/refino-painel/mockup-refinado.html` (24/06, o aprovado) e mockups antigos soltos
   (`mockups/painel_nova_proposta.html`). `CLAUDE.md` (linhas 9 e 13) ainda aponta para
   `mockups/painel_final_aprovado.html` — nome que nem existe (falta o prefixo `FlowNC_`).
2. **Divergência de conteúdo, não só de caminho.** O canônico `PAINEL-LOTE-WSD-v2.md` ainda descreve o layout
   antigo (FAB "➕ Adicionar Programas", botão "+ Adicionar edição") que o refinado **removeu** (botão vira
   "Adicionar edição aos arquivos"; FAB descontinuado; "Adicionar programas" vira botão-fantasma).
3. **Design System fora de sincronia.** `design-system.html` diverge do mockup em tokens de layout
   (sidebar 220 vs 232px, sem `--h-top`/`--h-bottom`/`--maxw`/`--gutter`), grids de tabela, breakpoints,
   easing de colapso e variante `--accent-ac` do chip Substituir.

**Decisões do Mestre (já tomadas):**
- **Mockup oficial:** promover o refinado para `mockups/` com nome canônico único; mover antigos para `_descarte/`.
- **Escopo:** somente **documentação + Design System** (NÃO mexer nas changes OpenSpec nem portar o código Qt agora).

**Resultado pretendido:** qualquer pessoa que abrir a documentação entende imediatamente qual é a versão
correta do painel, encontra um único arquivo-contrato, e o Design System reflete exatamente os tokens e
componentes do refinado — sem nenhuma rota alternativa que permita implementar algo diferente do aprovado.

---

## Etapa 1 — Estabelecer o artefato-contrato único (promoção do refinado)

Objetivo: existir **um só** arquivo HTML que é o contrato visual, no lugar que a regra "MOCKUP PRIMEIRO" já espera.

1. **Copiar** o conteúdo de `docs/operacional/refino-painel/mockup-refinado.html` para
   `mockups/FlowNC_painel_final_aprovado.html` (substituindo o conteúdo antigo de 21/06). Mantém-se o nome
   prefixado que os docs canônicos já usam → vira o contrato oficial com o conteúdo refinado.
2. **Inserir cabeçalho-banner** no topo do `<body>` (comentário HTML + faixa visível) do contrato:
   `CONTRATO VISUAL OFICIAL — FONTE ÚNICA DA VERDADE. Refinado e aprovado 24/06/2026. Qualquer divergência
   no app ou na doc é dívida a quitar contra este arquivo.`
3. **Mover para `_descarte/`** todos os mockups que não são o contrato:
   `mockups/painel_nova_proposta.html` e quaisquer `mockups/*.html` soltos que não sejam
   `FlowNC_painel_final_aprovado.html`. (Os já em `_descarte/` ficam.)
4. **Rebaixar** `docs/operacional/refino-painel/mockup-refinado.html` a cópia histórica: inserir no topo um
   aviso `// CÓPIA DE TRABALHO — o contrato oficial é mockups/FlowNC_painel_final_aprovado.html` e referenciá-lo.
   (Não apagar — preserva o rastro do refino R1/R2.)

Critério de conclusão: `ls mockups/*.html` retorna **exatamente um** arquivo; ele é byte-idêntico ao refinado
aprovado (fora o banner); `grep -r "painel_nova_proposta\|novo_lote_UX" mockups/` não retorna nada.

---

## Etapa 2 — Alinhar o Design System ao mockup (integral)

O `design-system.html` passa a refletir **exatamente** os tokens/componentes do contrato. Editar três arquivos
canônicos (autorização concedida pelo Mestre): `design-system.html`, `DESIGN-SYSTEM.md`, `MAPA-ELEMENTOS.md`.

**2a. Tokens de layout ausentes — adicionar ao `:root` de `design-system.html`:**
- `--h-top: 54px`, `--h-bottom: 72px`, `--maxw: 1240px`,
  `--gutter: max(20px, calc((100% - 1240px)/2))`.
- Sidebar: largura expandida **232px** (corrigir o atual 220px), colapsada **60px**.
- Side-panel direito: `width: clamp(560px, 50vw, 980px); max-width: 94vw`.

**2b. Tokens/medidas a corrigir para bater com o mockup:**
- Escala de espaçamento canônica = **4·8·12·16·24·32·40·48·64** (autoritativa). Documentar que valores fora
  da escala (sp-2/6/10/14/20) são apenas apelidos remapeados, não novos passos.
- `sbnav` padding `12px 8px`; item `9px 12px`; ícone **20×20**.
- Segmented `.segb` padding **9px 18px**.
- Lista do combo `max-height: **208px**`.
- Linha da tabela (explorer): grid **`32px minmax(0,1fr) 132px 80px 40px`** (5 colunas responsivas).
- Transição de colapso do menu: `width .3s cubic-bezier(.4,0,.2,1)`.
- Breakpoints responsivos: `1500px`, `1280px`, `1080px`.

**2c. Componentes/estados do refinado a registrar no DS (hoje faltam ou divergem):**
- Chip **Substituir** usa variante de texto `--accent-ac: #A8430A` (sobre `--accent-bg`).
- Botão **`.btn-addprog`** (fantasma, 34px) — registrar como secundário oficial.
- **FAB descontinuado** — anotar explicitamente que o padrão FAB foi removido do painel.
- Estado **`await-import`** do Editor de Lote (corpo a `opacity .5; pointer-events:none`) + hint âmbar.
- **`.blocker-banner`** (colisão de Renomear) e **`.editor-hint`** como componentes nomeados.
- Botão **Executar** = CTA terminal 56px com contorno interno de ação.
- Verificar que cada cor semântica do DS é hex-idêntica ao mockup (accent, ok, warn, err, info, brand-blue,
  on-accent #21130A, sec #2B3A4A). O mapeamento indica que batem — confirmar e corrigir o que destoar.

**2d. Tema escuro:** o mockup é claro-only. Manter o `[data-theme="escuro"]` do DS como **camada aditiva**
(não conflita com o contrato), mas anotar no topo do DS que o claro é o tema do contrato e o escuro deriva dele.

**2e.** Atualizar `DESIGN-SYSTEM.md` e `MAPA-ELEMENTOS.md` para descrever exatamente o que ficou no HTML
(eles são derivados do HTML — manter a relação "HTML = verdade, .md = espelho").

Critério: tabela de divergências do mapeamento zerada — cada item acima refletido no `design-system.html`.

---

## Etapa 3 — Realinhar o documento canônico do painel (conteúdo)

`docs/_canonico/PAINEL-LOTE-WSD-v2.md` é o espelho descritivo do painel. Reescrever as seções que descrevem o
layout antigo para refletir o refinado:
- **§2 Layout de zonas:** remover o FAB "➕ Adicionar Programas" do diagrama; corrigir rótulo do botão para
  "Adicionar edição aos arquivos"; refletir "Adicionar programas" como botão-fantasma na toolbar da Área de Trabalho.
- Atualizar o bloco "Contrato visual" para apontar o `mockups/FlowNC_painel_final_aprovado.html` (refinado) como
  contrato, mantendo `design-system.html` como fonte dos tokens — agora já alinhado (Etapa 2).
- Conferir as 24 decisões / guia de interações contra o `HANDOFF-PAINEL-REFINADO.md` (que tem as 10 decisões de
  interação refinadas) e ajustar qualquer texto que descreva comportamento antigo.

Critério: ler o diagrama de zonas do `.md` e o mockup lado a lado não revela divergência de elementos/rótulos.

---

## Etapa 4 — Corrigir referências e contradições em toda a documentação

Padronizar para **um único caminho** em todo o repo: `mockups/FlowNC_painel_final_aprovado.html`.

**Tier 1 (crítico — apontam para o arquivo errado/inexistente):**
- `CLAUDE.md` linhas **9 e 13**: `mockups/painel_final_aprovado.html` → `mockups/FlowNC_painel_final_aprovado.html`,
  e acrescentar à frase "MOCKUP PRIMEIRO" a nota: *contrato é o refinado aprovado em 24/06 — material anterior em `_descarte/`*.
- `docs/_canonico/CONTEXTO-FLOWNC.md` (~linha 202): mesma correção de nome.

**Tier 2 (apoio que cita mockup/design):**
- `AGENTS.md` (raiz), `docs/_canonico/ARQUITETURA.md`, `DECISOES.md`, `PRD.md` — varrer e corrigir nome do mockup.
- `docs/CONTEXTO-IA.md`, `docs/GUIA-INTERACOES.md`, `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md` — idem.
- `docs/impl/I8-*`, `I9-*`, `I0-REFERENCIA-COMPLETA.md` — corrigir nome.

**Tier 3 (marcar como histórico, não corrigir conteúdo):**
- `docs/impl/I0-mockup-redesign-lote.md`, `docs/PROPOSTA-REDESIGN-LOTE.md`,
  `docs/PLANO-REALINHAR-PAINEL-WSD-v2.md` (rascunho da reconstrução do `painel_nova_proposta.html`),
  `docs/PALETA_PRECISAO_LARANJA.md`, `docs/RESPONSIVIDADE.md` — inserir banner no topo:
  `> ⚠️ HISTÓRICO — refere-se a um modelo anterior. Contrato atual: mockups/FlowNC_painel_final_aprovado.html`.

Método: usar `grep -rn "painel_final_aprovado\|painel_nova_proposta\|novo_lote_UX\|painel-final\.v" docs/ *.md`
para achar todas as ocorrências e tratar uma a uma. Nenhuma ocorrência de nome antigo deve sobrar sem banner ou correção.

Critério: `grep -rn "mockups/painel_final_aprovado\.html\|painel_nova_proposta" docs/ *.md` (sem prefixo FlowNC_)
retorna **zero** fora de arquivos marcados como histórico.

---

## Etapa 5 — Declaração explícita de fonte única + processo de manutenção

Criar/atualizar a "constituição" que impede ambiguidade futura.

1. **Bloco padrão de fonte única** (copiar verbatim no topo dos contratos: `CLAUDE.md`, `CONTEXTO-FLOWNC.md`,
   `PAINEL-LOTE-WSD-v2.md`, `LEIA-ME.md` do `_canonico`):
   > **FONTE ÚNICA DA VERDADE — PAINEL.** O contrato visual é `mockups/FlowNC_painel_final_aprovado.html`
   > (refinado aprovado 24/06/2026). Os tokens/componentes vêm de `docs/_canonico/design-system.html`,
   > alinhado a esse mockup. Qualquer divergência (app, doc ou outro HTML) é dívida a quitar contra este par.
   > Material anterior vive em `_descarte/` e **não deve ser consultado nem implementado**.
2. **Atualizar o índice** `docs/_canonico/LEIA-ME.md` e `docs/README.md` para listar o contrato único e o DS alinhado.
3. **Processo de validação** (adicionar como seção curta em `CONTRIBUTING.md` ou no `LEIA-ME.md`): toda alteração
   de UI segue o ciclo *mockup → design-system → doc canônico → app*, nessa ordem; um checklist de 5 itens
   (nome do arquivo certo? token no DS? doc espelha? sem referência antiga? banner de fonte única presente?).
4. **Atualizar continuidade:** `HANDOFF.md` (raiz) e `docs/_canonico/CONTEXTO-FLOWNC.md` registram que a doc foi
   realinhada e que o próximo passo (port do código / FASE 2) está fora deste plano.

Critério: os quatro contratos abrem com o mesmo bloco de fonte única, idêntico ao caractere.

---

## Arquivos-chave a tocar

- **Promoção/limpeza:** `mockups/FlowNC_painel_final_aprovado.html` (recebe o refinado),
  `docs/operacional/refino-painel/mockup-refinado.html` (vira cópia histórica), `mockups/painel_nova_proposta.html` → `_descarte/`.
- **Design System:** `docs/_canonico/design-system.html`, `DESIGN-SYSTEM.md`, `MAPA-ELEMENTOS.md`.
- **Canônicos:** `docs/_canonico/PAINEL-LOTE-WSD-v2.md`, `CONTEXTO-FLOWNC.md`, `LEIA-ME.md`, `ARQUITETURA.md`, `DECISOES.md`, `PRD.md`.
- **Raiz/apoio:** `CLAUDE.md`, `AGENTS.md`, `HANDOFF.md`, `docs/CONTEXTO-IA.md`, `docs/GUIA-INTERACOES.md`,
  `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md`, `docs/README.md`, `CONTRIBUTING.md`.
- **Histórico (só banner):** `docs/impl/I0-mockup-redesign-lote.md`, `docs/PROPOSTA-REDESIGN-LOTE.md`,
  `docs/PLANO-REALINHAR-PAINEL-WSD-v2.md`, `docs/PALETA_PRECISAO_LARANJA.md`, `docs/RESPONSIVIDADE.md`.

## Fora de escopo (decisão do Mestre)

- Changes OpenSpec (`portar-painel-refinado-app`, `mockup-painel-wsd-v2`, arquivar `mockup-redesign-lote`).
- Port do código Qt (`flownc/`) para refletir o refinado (FASE 2).
Estes seguem em planos próprios depois que a documentação estiver alinhada.

## Verificação (fim a fim)

1. `ls mockups/*.html` → exatamente 1 arquivo (`FlowNC_painel_final_aprovado.html`).
2. `grep -rn "painel_nova_proposta\|novo_lote_UX\|mockups/painel_final_aprovado\.html" docs/ *.md` →
   zero fora de arquivos com banner HISTÓRICO.
3. Abrir `mockups/FlowNC_painel_final_aprovado.html` e `docs/_canonico/design-system.html` no navegador e conferir
   que os tokens da Etapa 2 (sidebar 232, h-top/h-bottom/maxw, grid 5 col, chip `--accent-ac`) batem visualmente.
4. Ler §2 de `PAINEL-LOTE-WSD-v2.md` contra o mockup — sem FAB, rótulos corretos.
5. Conferir que `CLAUDE.md`, `CONTEXTO-FLOWNC.md`, `PAINEL-LOTE-WSD-v2.md` e `LEIA-ME.md` abrem com o bloco de fonte única idêntico.
6. (Opcional, recomendado pelas REGRAS) rodar `openspec validate` para garantir que nada de spec quebrou ao mover arquivos.

> Pausas: pela regra do Mestre, parar e reportar ao fim de **cada etapa** (1→5) aguardando "pode seguir" antes da próxima.
