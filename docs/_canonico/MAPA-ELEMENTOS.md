# MAPA DE ELEMENTOS — FlowNC

**Versão: 2.1.2** · Atualizado: 2026-06-23
> **Fonte única da verdade = `docs/_canonico/design-system.html`.** Este mapa é o espelho do HTML: a Parte 1 lista, na ordem em que aparecem no contrato, todos os elementos que já existem; a Parte 2 registra o que ainda falta adicionar.
>
> Regra: o HTML só muda quando o contrato realmente precisa mudar. Os docs seguem o HTML, nunca o contrário.

Legenda: ✅ **no HTML** · ⏺ **falta adicionar**

---

# PARTE 1 — ITENS PRESENTES NO HTML (✅ fonte da verdade)
Ordem = a mesma do `design-system.html`.

## Área "App" (claro/escuro, via `data-theme`)

### 1. Cores — `.swatch`
✅ Amostra de cor clicável: bloco `.chip` (56px) + `.meta` (nome `.name` + hex `.hex` em mono). Estados: **hover**, **copiado** (`.copied`) e **falha ao copiar** (`.copyfail`). HEX vem do valor computado e atualiza ao trocar de tema.

### 2. Feedback rápido — `.pill`
✅ Pílula semântica: `.ok`, `.warn`, `.err`, `.acc`. Cada uma usa fundo + borda + cor do trio semântico.

### 3. Fundações — escala de espaçamento (`.scaleitem`)
✅ Régua de espaçamento: `4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64`.

### 4. Fundações — raio (`.raditem`)
✅ Amostras de raio: `2·xs · 4·sm · 8·md · 14·lg · pill`.

### 5. Fundações — elevação (`.elevitem`)
✅ Níveis: `0·plano` · `1·cartão flutuante` (`--shadow`) · `2·modal/menu` (`--shadow-2`).

### 6. Tipografia — `.typerow`
✅ Amostras: display · heading · body · ui · caption · label · mono com `--code-bg`.

### 7. Botões — seção "Botões · formas e estados"
✅ `.btn.cta` — ação principal.
✅ `.btn.sec` — secundário sólido.
✅ `.btn.ghost` — fantasma/contorno.
✅ `.btn.danger` — destrutivo.
✅ `.btn.disabled` — desabilitado.
✅ `.btn.focusring` — foco de teclado.

### 7B. Botões — variantes adicionais
✅ `.btn.danger-text` — perigo leve.
✅ `.btn.iconly` — botão-ícone.
✅ `.btn.iconly.sm` — botão-ícone compacto (32px, usado em tabelas).
✅ `.btn.tgl` — botão alternável.
✅ `.split` — ação + caret.
⛔ `.fab` — botão circular flutuante. **DESCONTINUADO** no painel (substituído pelo botão-fantasma "Adicionar programas"); mantido só como referência histórica marcada.
✅ `.cta.two` — CTA em 2 linhas. Caso terminal = **Executar** (CTA 56px com contorno interno de ação).

### 8. Gaveta retrátil canônica — `.sbnav` / `.sbnav-demo`
✅ Gaveta interativa retrátil colapsável com `.sbnav__brand` (logo em imagem e `.sbnav__tag`), lista `.sbnav__list` (com separador `.sbnav__sep`, cabeçalhos `.sbnav__grp` e itens `.sbnav__item` que mudam de estado via classes `.active`, `.soon` e submenu `.sbnav__sub`), e rodapé `.sbnav__foot` (com avatar `.sbnav__avatar` e dados de perfil `.sbnav__finfo`).

### 9. Indicadores — `.tile`
✅ Cartão-indicador com `.lbl` + `.val`.

### 10. Lista base — `.list` / `.lrow`
✅ Lista genérica com cabeçalho `.lhead`, linhas `.lrow`, caixinha `.chk`, id mono `.id` e métrica `.m`.

### 11. Seção recolhível — `.acc`
✅ Acordeão com cabeçalho `.acc-h`, seta `.chev` e composição "de → para" com `.field` + `.inp`.

### 12. Campos de formulário — `.fld` / `.fin`
✅ Campo 40px. Estados: padrão, foco `.foc`, erro `.err`, sucesso `.ok`, desabilitado `.dis`, com unidade `.unit`.

### 12B. Campos — busca, número e seleção pesquisável
✅ `.search` — busca com ícone nomeado de pesquisa (`SR`), placeholder/valor e limpar (`CL`).
✅ `.findbar` — barra de localizar/substituir do editor.
✅ `.spin` — campo numérico com passos.
✅ `.combo` — dropdown pesquisável aberto, com opção selecionada `.on` e vazio `.combo-empty`; a ação interna agora usa botão semântico `.linkbtn`.

### 13. Controles — `.toggle`, `.seg`, `.select`
✅ Liga/desliga, segmentado e seletor simples.

### 13B. Seleção — `.radio`, `.cbox`, `.rmchip`
✅ Radio com estados repouso, `.on`, hover, `.foc`, `.dis`.
✅ Checkbox com estados repouso, `.on`, `.foc`, `.dis`.
✅ Chip removível `.rmchip` com ação `.rx` e variantes de cores semânticas (`.rmchip.sub`, `.rmchip.ins`, `.rmchip.ren`, `.rmchip.rem`, `.rmchip.warn`).

### 13C. Navegação — `.sbnav-demo`, `.topbar`, `.tabs`, `.ctx`
✅ `.sbnav-demo` / `.sbnav` — gaveta interativa retrátil colapsável demonstrada em contexto funcional (ver item 8).
✅ `.topbar` — marca `.tbrand` (logo em imagem), caminho `.tfile` e ações `.tactions`; ações usam rótulos funcionais nomeados (`CF`, `FC`).
✅ `.tabs` + `.tab` — abas com sublinhado, ativa `.on` e desabilitada `.dis`.
✅ `.ctx` + `.ctx-item` — menu de contexto com destrutivo `.danger`, desabilitado `.dis` e separador `.ctx-sep`; ícones antigos foram substituídos por siglas nomeadas (`ED`, `DP`, `UP`, `SV`, `EX`).

### 14. Listas e cartões reaproveitáveis
✅ **Tabela estilo Explorer** — `.explorer` com cabeçalho `.exphead` e linhas `.exprow`; estados **padrão**, **hover**, **selecionado** `.sel` e **foco** `.foc`; grid de 5 colunas do contrato `32px minmax(0,1fr) 132px 80px 40px` (caixa · nome+**chips inline** `.chip-action` · modificado `.dt` · tamanho `.sz` · ação). Responsivo: 1280px esconde `.sz`, 1080px esconde `.dt`. Expansão inline `.exprow-expand`.
✅ **Estados nomeados do Editor de Lote** — `.ds-editor-hint` (dica âmbar de espera) e `.ds-blocker-banner` (colisão de Renomear, não-destrutiva); estado `await-import` atenua o corpo.
✅ **Cartão genérico** — `.card`; estados **normal**, **editando** `.editing`, **atenção/órfão** `.warn` e **perigo** `.danger`.
✅ **Cartão de resumo/registro** — `.sumcard` com topo `.sumtop`, índice `.sumidx`, texto `.sumtxt`, escopo `.sumscope` e barra de ações `.sumbar`.

### 15. Feedback e estados de tela
✅ **Toast** — `.toast` com variantes **sucesso** (base), `.warn`, `.err`, `.info`; o conteúdo visual usa siglas funcionais nomeadas (`OK`, `AV`, `ER`, `IN`).
✅ **Banner inline** — `.banner` com variantes `.warn` e `.info`, ícone `.bic`, conteúdo `.bcopy` e ações `.bactions`.
✅ **Modal / diálogo** — `.modaldemo` com `.scrim` aplicado no contexto real do modal, shell `.modal`, cabeçalho `.modal-h`, corpo `.modal-b` e rodapé `.modal-f`.
✅ **Estado vazio** — `.empty` com marcador nomeado `.eic`, título `.et1`, apoio `.et2` e CTA.
✅ **Drop zone** — `.dropzone`; estados **repouso**, `.drag` e `.drop`.
✅ **Tooltip** — `.tip` simples e `.tip.multi` multilinha.

### 16. Editor e utilitários visuais
✅ **Faixa lateral de arquivos** — `.strip` com linhas `.striprow`; estados **hover**, **ativo** `.active`, **foco** `.foc` e **dirty** `.dirty` com ponto `.sdot`.
✅ **Editor monoespaçado** — `.editor-shell` + `.editor-main`, gutter `.gutter` e código `.ecode`.
✅ **Realce de ocorrência** — `.eline.hit` (ocorrência comum) e `.eline.current` (ocorrência atual).
✅ **Separador** — `.separator` (1px, reutilizável).

### 17. Ícones e acessibilidade visual
✅ **Sistema mínimo de ícones** — `.iconwall` com cartões `.iconcard`, glifo nomeado `.glyph` e rótulo `.glabel` para: flowmark, lote/grid, editor, códigos/tag, histórico/clock, pasta, caret, aviso, duplicar, excluir, fechar.
✅ Áreas antigas do App também foram reconciliadas para o mesmo idioma visual por meio de siglas funcionais nomeadas.
✅ **Foco visível consistente** — `focusdemo` + foco explícito reaplicado em botões, radio, checkbox e componentes novos desta rodada.
✅ **Leitura além da cor** — erro/atenção/info dos componentes novos sempre vem com texto e/ou ícone junto.

### 18. Etiquetas / progresso / avisos
✅ `.badge` — neutro, `.ok`, `.warn`, `.err`.
✅ `.prog` — barra de progresso.
✅ `.toast` de sucesso também segue demonstrado aqui como estado de execução.

### 19. O que NÃO usar — `.dont`
✅ Grade de proibições `.x`: sem roxo, sem glow aleatório, sem sombra pesada, sem glifos decorativos, sem raios inconsistentes, sem brilho 3D de marketing no app.

## Área "Vendas & Criativos"
✅ `.vkicker` — kicker.
✅ `.vh1` — display grande com destaque `.or`.
✅ `.vsub` — subtítulo.
✅ `.vcta` — CTA de campanha.
✅ `.vfeat` — cartão de benefício.
✅ `.vscale` — escala tipográfica.
✅ `.vrules` / `.vrule.allow` / `.vrule.deny` — regras do ambiente comercial.

## Área "Marca & Favícon"
✅ `.logo` — wordmark com `.speed`.
✅ `.brand-clearspace` — área de proteção / tamanho mínimo.
✅ `.mcolor` — cores da marca.
✅ `.fav` / `.fmark` — favícon da marca de velocidade.

---

# PARTE 2 — FALTA ADICIONAR AO HTML (⏺ referência)
Escopo enxuto: só entra aqui o que ainda faz sentido como contrato visual estável para a proposta nova.

## Navegação, camadas e estados ainda ausentes
⏺ **Scrollbar estilizada do catálogo** — só se a proposta nova realmente assumir scrollbar custom como parte do contrato visual.
⏺ **Menu contextual ancorado em linha/tabela** — hoje existe o shell do menu; falta uma demonstração em contexto de linha caso isso vire padrão importante do redesign.

## Componentes de composição visual ainda opcionais
⏺ **Grupo de ações sticky de rodapé** — se o novo Lote travar um padrão visual de rodapé fixo compartilhado entre telas, vale entrar como componente.
⏺ **Bloco de cabeçalho de painel com busca + contador + ações** — só adicionar se for consolidado como molde repetido entre Lote, Códigos e Verificar.

---

## Avaliado e descartado (NÃO entra no HTML por ora)
- Componentes presos à dinâmica atual do app e que podem mudar com o redesign antes de virarem contrato.
- Controles operacionais muito específicos do compositor antigo.
- Estados que já estão suficientemente cobertos por componentes mais genéricos do catálogo novo.
