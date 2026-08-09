# Plano — Elevar o Design System a catálogo de alto nível

> **STATUS: PENDENTE (aguardando execução).** Aprovado em conceito; não iniciar até o Mestre dar o "pode seguir". Execução em fases, com gate (pausa) ao fim de cada uma.

## Contexto

Hoje, sempre que o Mestre quer mudar algo na interface, precisa tirar print, anexar e explicar qual elemento é — lento e ambíguo. O `docs/_canonico/design-system.html` é o contrato visual (fonte da verdade), mas tem três problemas:

1. **Sem endereço por item.** Não há um código estável pra apontar "mexe nesse" sem screenshot.
2. **Navegação fraca.** A página usa uma barra de "pills" no topo com 4 views (App Claro, App Escuro, Vendas, Marca); tudo do App é uma rolagem única e longa de ~19 seções.
3. **Doc derivado já desatualizando.** `MAPA-ELEMENTOS.md` espelha o HTML por classe CSS e já cita `.rail`/`.drw`/`.tabs` que foram substituídos nesta sessão.

**Resultado desejado:** um catálogo profissional, limpo e token-eficiente que continua sendo a fonte da verdade, com (a) **menu lateral navegável por categorias** e home na marca, (b) **cada item com um código estável e clicável que copia `CÓDIGO · Nome`** pra colar no chat, (c) **blocos reutilizáveis com cópia do HTML/CSS**, e (d) um **registro plano e greppável** que resolve código→elemento gastando pouquíssimos tokens.

### Decisões já tomadas (com o Mestre)
- **Cópia ao clicar:** `CÓDIGO · Nome` (ex: `BTN-03 · Botão CTA`). Auto-descritivo no chat.
- **Arquitetura:** um **único `design-system.html`**, sem build (abre com duplo-clique). Storybook/Node foi avaliado e **rejeitado** (quebra o "abrir direto", complexo pra não-dev). URL deep-link foi avaliado e preterido (código curto custa menos token no chat que uma URL).
- **Blocos reutilizáveis:** dois botões — copiar **referência** (`CÓDIGO · Nome`) e copiar **HTML/CSS** do bloco.
- **Temas:** **interruptor global claro/escuro** no rodapé do menu (cada categoria aparece 1× só).

### Base de referência (pesquisa)
- Taxonomia **Atomic Design** (Brad Frost): Fundações → Átomos → Moléculas → Organismos. — https://atomicdesign.bradfrost.com/chapter-2/
- Boas práticas de doc com **sidebar**: estado ativo, rótulos curtos, ícone+rótulo, evitar hierarquia profunda, busca, anatomia+código por componente (USWDS, Apple HIG, Adobe Spectrum). — https://designsystem.digital.gov/components/side-navigation/ · https://developer.apple.com/design/human-interface-guidelines/sidebars · https://spectrum.adobe.com/page/side-navigation/

### Autorização
`docs/_canonico/` é PROTEGIDO (`LEIA-ME.md` exige autorização explícita). **O Mestre autorizou** esta reformulação completa neste pedido. Mudança será registrada em `docs/operacional/HISTORICO-VERSOES.md`.

---

## Sistema de códigos (o coração da entrega)

**Formato:** `PREFIXO-NN` — prefixo de 3 letras = categoria; `NN` = número de 2 dígitos.

**Regra de ouro — estabilidade:** o número é atribuído na ordem visual atual e **nunca é renumerado nem reaproveitado**. Item novo recebe o próximo número livre da categoria; item removido deixa o número aposentado (não recicla). Assim um código colado no chat hoje aponta pro mesmo elemento amanhã.

**Granularidade:** um código por **item catalogado** (o componente e seus estados ficam juntos no card). Estados não recebem código próprio — aponta-se o item e descreve-se o estado.

**Prefixos por categoria:**

| Prefixo | Categoria | Exemplos |
|---|---|---|
| `BRD` | Marca (home + manual) | logo, área de proteção, cores da marca, usos |
| `CLR` | Cores | swatches, pílulas semânticas |
| `FND` | Fundações | espaçamento, raio, elevação |
| `TYP` | Tipografia | display, heading, body, mono |
| `ICN` | Ícones | recomendados, sistema mínimo, acessibilidade |
| `BTN` | Botões & Ações | cta, sec, ghost, danger, iconly, tgl, split, fab |
| `FLD` | Campos & Formulário | campo, busca, findbar, spin, combo |
| `SEL` | Seleção & Controles | toggle, segmentado, select, radio, checkbox, chip |
| `NAV` | Navegação | gaveta/sidebar, topbar, abas, menu de contexto |
| `LST` | Listas & Cartões | lista, tabela explorer, card, sumcard, tiles |
| `FBK` | Feedback & Estados | toast, banner, modal, vazio, dropzone, tooltip, badge, progresso |
| `EDT` | Editor & Utilitários | faixa de arquivos, editor mono, separador |
| `SAL` | Vendas & Criativos | kicker, display, cta de campanha, benefício, regras |
| `DONT` | O que NÃO usar | grade de proibições (diretriz, sem código copiável) |

**Mecânica (reaproveita o que já existe):**
- Cada item ganha `data-code="BTN-03" data-name="Botão CTA"` no wrapper.
- Um passo de JS injeta um **chip clicável** (`.codechip`) mostrando o código; clicar copia `"BTN-03 · Botão CTA"` usando o helper **`copyText()` já existente** no script do arquivo, com flash de confirmação (reusa o padrão `.copied` dos swatches).
- **Blocos reutilizáveis** (moléculas/organismos das categorias de Componentes) ganham um 2º botão "</> HTML" que copia o `outerHTML` limpo do demo. Átomos/fundações têm só o chip de referência.
- Âncora `id="BTN-03"` em cada item → permite também deep-link `#BTN-03` (bônus, não substitui o código).

**Registro greppable (token-eficiente):** `MAPA-ELEMENTOS.md` é reescrito como índice plano, 1 linha por código, derivado dos atributos do HTML:
```
BTN-03 · Botão CTA · .btn.cta · Botões & Ações
NAV-01 · Gaveta retrátil (sidebar) · .sbnav · Navegação
```
No chat eu resolvo um código com um `grep` de 1 linha, sem carregar o HTML inteiro.

---

## Novo formato (shell navegável)

Substituir a barra de pills + 4 views por **shell de 2 colunas**: menu lateral fixo + área de conteúdo com uma "página" por categoria (mostra/esconde via JS, igual SPA).

- **Menu lateral = dogfooding do próprio componente `NAV-01`** (a gaveta `.sbnav` criada nesta sessão). O catálogo navega usando o componente que ele documenta. Colapsa a ícones, persiste estado.
- **Home = Marca (`BRD`):** logo wordmark, área de proteção, tamanho mínimo, cores da marca e usos permitidos/proibidos (essência). Link "ver manual completo" abre a categoria Marca completa.
- **Agrupamento do menu** (raso, ~3 grupos):
  - *Fundações:* Cores · Tokens & Fundações · Tipografia · Ícones
  - *Componentes:* Botões & Ações · Campos · Seleção & Controles · Navegação · Listas & Cartões · Feedback & Estados · Editor
  - *Diretrizes:* O que NÃO usar · Vendas & Criativos · Manual da Marca (completo)
- **Busca no topo do menu:** filtra itens por **código ou nome**; digitar um código (ex `FBK-04`) rola até ele. (Boa prática de doc + ganho de praticidade.)
- **Interruptor global de tema** (sol/lua) no rodapé do menu, aplicando `[data-theme]` num container que embrulha todas as páginas.
- **Animações sóbrias:** transição suave de página, flash do chip copiado, colapso do menu (já existe), realce do resultado de busca. Nada de glow gratuito (respeita a diretriz `DONT`).

**Preservar:** todo o CSS/markup dos componentes é bom e continua — muda o **invólucro** (navegação + organização em páginas) e adiciona-se a camada de códigos. Não é reescrever componentes.

---

## Plano de execução (em fases, com gate a cada fim — pausa pro Mestre)

### Fase 0 — Convenção + governança (sem código)
Fixar a tabela de prefixos acima, a regra de estabilidade e o formato de cópia neste plano. Mapear cada seção atual → categoria → faixa de códigos. **Gate.**

### Fase 1 — Novo shell navegável
Em `design-system.html`: trocar `.topnav`/`.view` por `.ds-shell` (sidebar dogfood + páginas por categoria), criar a home da Marca, mover as ~19 seções para suas páginas, interruptor de tema global, busca. Reescrever o controlador JS (navegação + tema + busca) reconciliando o que já existe (swatch copy, toggles, sbnav). **Verificar no navegador. Gate.**

### Fase 2 — Sistema de códigos
Adicionar `data-code`/`data-name` + âncoras em todos os itens; JS que injeta chips e copia `CÓDIGO · Nome`; botão "</> HTML" nos blocos reutilizáveis; busca por código ativa. **Verificar cópia (colar e conferir o payload). Gate.**

### Fase 3 — Índice + sincronizar docs
Reescrever `MAPA-ELEMENTOS.md` como registro plano (derivado do HTML). Nota em `DESIGN-SYSTEM.md` (derivado, regenerar do novo HTML). Entrada em `docs/operacional/HISTORICO-VERSOES.md`. `git add`+`commit` (sem push) **quando o Mestre pedir.**

---

## Arquivos

- `docs/_canonico/design-system.html` — **principal.** Novo shell (sidebar+páginas), camada de códigos+chips, busca, tema global. Reusa `copyText()` e o componente `.sbnav` já presentes.
- `docs/_canonico/MAPA-ELEMENTOS.md` — reescrito como **registro plano de códigos** (greppable).
- `docs/_canonico/DESIGN-SYSTEM.md` — derivado; nota/regeneração após o HTML estabilizar.
- `docs/operacional/HISTORICO-VERSOES.md` — entrada de changelog do contrato.

## Verificação (fim a fim)
1. Abrir `design-system.html` no navegador (duplo-clique ou Chrome MCP).
2. Navegar por cada categoria pelo menu lateral; conferir estado ativo, colapso do menu, home na Marca.
3. Alternar tema global claro↔escuro; confirmar que todas as páginas mudam.
4. Buscar por nome e por código (ex `FBK-04`) → filtra/rola.
5. Clicar num chip → colar num editor → confirmar payload `CÓDIGO · Nome`.
6. Num bloco reutilizável, clicar "</> HTML" → colar → confirmar o snippet.
7. Conferir que não sobrou referência aos removidos (`.topnav`/`.navbtn`/`.view`).
8. Validar `MAPA-ELEMENTOS.md`: cada código do HTML tem 1 linha no registro.
