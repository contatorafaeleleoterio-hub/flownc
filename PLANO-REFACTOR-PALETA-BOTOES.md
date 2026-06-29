# Plano de execução — Paleta de códigos + Botões de ação

Data: 2026-06-28 · Alvo: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (contrato visual) e `docs/_canonico/03-DESIGN-SYSTEM.html` (DS).
Regra: **mockup/contrato primeiro**, app depois. Só cor/tamanho/comportamento — sem redesenho.

---

## Diagnóstico (já investigado)

**Paleta de códigos** = `.snippanel` (painel deslizante das famílias G/M/Ciclos/Cabeçalho/Sub-rotinas/Meus snippets).
- CSS: `01:808` → `width: 300px`. Lista: `.sp-list` (`01:815`).
- Abre/fecha: `openPanelShell2D(v)` (`01:2509`); cópia de item: `copyCode(code, snip)` (`01:2278`).
- Hoje, ao copiar, a paleta **continua aberta** (só faz `renderPanel()` + `renderEditor2D()`).

**Botões de ação inferiores** = barra `.resumo-bar` (`01:416`), botão **Executar** `#btn-exec` (`.btn cta`, `01:1243`) e "Abrir no Verificador" (`.btn ghost`).
- Causa do encolhimento: o contrato `01` **referencia** `--h-btn`/`--h-cta`/`--h-ghost` (linhas 82/87/94) mas **não define** esses tokens no `:root`. Sem altura, os botões colapsam para a altura do conteúdo.
- O DS (`03:24`) **já tem os valores corretos**: `--h-cta:56px; --h-btn:44px; --h-ghost:34px`. Ou seja, o DS está certo; o contrato é que perdeu os tokens. Referência de tamanho "igual ao botão do menu": item de menu = 40px (`.sbnav__item` min-height 40px) → CTA 56 / btn 44 ficam coerentes e maiores, como pedido.

---

## Tarefa 1 — Reduzir ~30% a paleta de códigos

1. Em `01:808`, `.snippanel { width: 300px }` → **`width: 210px`** (≈ -30%).
2. Conferir que `.sp-list`, `.sp-head`, busca e itens `.snip` continuam legíveis no novo width (sem overflow horizontal). Ajustar só padding se necessário (`.sp-list` `padding: 4px 8px 12px`).
3. Nada de mudar lógica; só largura.

**Verificação:** abrir o HTML, abrir a paleta (›), conferir que todas as famílias e o campo de busca funcionam e cabem.

## Tarefa 2 — Fechar a paleta automaticamente após copiar

1. Em `copyCode()` (`01:2278`), após `renderPanel(); renderEditor2D();`, adicionar **`openPanelShell2D(false);`** para fechar a paleta.
2. Garantir que `pendingCode` e a guia (`guide2D`) seguem funcionando — a cópia continua válida com a paleta fechada (o usuário clica no editor para aplicar).
3. Conferir que reabrir a paleta depois (clicando na família) volta ao normal.

**Verificação:** selecionar família G → copiar um código → a paleta fecha sozinha e o editor fica livre; a mensagem-guia aparece; aplicar no editor ainda funciona.

## Tarefa 3 — Restaurar tamanho dos botões de ação (DS → contrato)

1. **DS primeiro:** confirmar `03:24` (`--h-cta:56px; --h-btn:44px; --h-ghost:34px`). Já está correto → **sem mudança no DS** (se estivesse errado, corrigir aqui antes).
2. **Refletir no contrato:** adicionar ao `:root` de `01` (junto de `--h-top`/`--h-bottom`, linha 22) a linha:
   `--h-cta:56px;--h-btn:44px;--h-ghost:34px;`
3. Conferir que `.btn`, `.cta`, `.ghost`, `.btn.iconly` voltam à altura padrão em toda a UI (não só o Executar).

**Verificação:** barra inferior com Executar e "Abrir no Verificador" no tamanho cheio; botões do compositor (Salvar/Substituir) e demais `.cta`/`.ghost` consistentes com o DS e com o item de menu.

## Tarefa 4 — Corrigir o botão ✕ (fechar) da paleta de famílias

1. Causa: em `01:1175` o ✕ chama `closePanel()` (`01:1967`), que fecha o `side-panel` (gaveta), não a paleta `.snippanel`.
2. Trocar para **`onclick="openPanelShell2D(false)"`** — função correta que fecha a paleta e atualiza o rail.

**Verificação:** abrir a paleta (›), clicar no ✕ → a paleta fecha de fato.

## Tarefa 5 — Desativar a seção "Verificador em Lote" (nada decidido)

Motivo: a tela de verificação ainda não foi definida; deve ficar inacessível ("Em breve") até decidir.
Pontos de acesso desativados em `01`:
1. Item de menu (`01:923`) → vira `<span class="sbnav__item soon" aria-disabled="true">` com badge **Em breve** (padrão dos demais itens futuros).
2. Botão "Abrir no Verificador" na barra inferior (`01:1238`) → `disabled aria-disabled="true"`, título "em breve".
3. Atalho de teclado tecla `3` (`01:2621`) → comentado (não abre mais).
Obs.: a tela `#sc-verify` e a função `openVerifier()` permanecem no código, só sem entradas de acesso — fácil reativar quando decidido.

**Verificação:** menu mostra "Verificador em Lote" esmaecido com "Em breve"; botão inferior desabilitado; tecla 3 não navega.

## Tarefa 6 — Busca no painel Importar (pasta com 300–500 programas) ✅ FEITO

Cenário: operador abre a pasta, a gaveta lista TODOS os programas; precisa achar/selecionar ~10.
Antes: o painel Importar (`#mode-import`) não tinha busca — só a lista `imp-list`.
Implementado em `01`:
1. Barra de busca `.imp-search-wrap` com ícone (lupa azul) + input "Pesquisar programa na pasta…" (`#imp-search-input`, `oninput=renderImporter()`).
2. Botão **"Selecionar visíveis"** (`selectVisibleImports()`) — marca de uma vez todos os que aparecem na busca.
3. `renderImporter()` filtra por nome (case-insensitive), mostra "N de TOTAL" no contador e estado vazio `.imp-empty`.
4. Busca é limpa toda vez que a gaveta abre (`_openImportDrawer`).
Obs.: a "Pesquisa de arquivos" (`#file-search-input`) e o "Ir para linha" (`#gotoLineInput`, Ctrl+G) já existiam — esta tarefa cobre o lugar que faltava (a pasta-fonte).

## Tarefa 7 — Realce de cores do código no Editor 2D ✅ FEITO

Padrão JÁ definido no DS `03:708-713` (Syntax Highlighting do G-code):
`.nc-g`=Azul(info) · `.nc-m`=Laranja(accent) · `.nc-coord`=Verde(ok) · `.nc-param`=Âmbar(warn) · `.nc-comment`=Cinza itálico.
Causa do problema: o Editor 2D do contrato `01` aplicava as classes `nc-*` no JS (`tokenize2D`), mas **o `01` não tinha as regras CSS** → código aparecia sem cor. (O painel Substituir usa classes paralelas `.g-*`, que já tinham cor.)
Correção: adicionado o bloco `.nc-*` em `01` (após `.tok.hit`), espelho exato do DS `03`. Dívida de sincronia DS↔contrato quitada.

**Verificação:** abrir um programa no Editor 2D → G/N em azul, M em laranja, X/Y/Z em verde, F/S/T em âmbar, comentários em cinza itálico.

## Tarefa 8 — Cores autodidáticas nas famílias da lateral ✅ FEITO

Objetivo: a lateral ensina a associação cor↔tipo, igual ao realce do código.
Mapa (espelho de `nc-*`): **G** e **Ciclos fixos** = azul (info) · **M** e **Sub-rotinas** = laranja (accent) · Buscar/Cabeçalho/Meus = neutro (evita ensinar associação errada).
Implementado em `01`:
1. `renderRail()` aplica classe de cor (`nc-g`/`nc-m`) ao ícone de cada família via mapa `FAMCOL`.
2. CSS `.tr-item.active.nc-g/.nc-m` mantém a cor mesmo com a família selecionada.
3. `renderPanel()` colore o título da paleta (ex.: "Código G" em azul) conforme a família aberta.

**Verificação:** no trilho lateral, o "G" aparece azul e o "M" laranja; ao abrir cada família, o título da paleta sai na mesma cor.

Complemento (FEITO): apenas as **linhas de exemplo de código** da paleta ("G98 G81 X__ Y__ Z__ R__ F__") recebem realce, via `hlNC()` na `.p` de `addSnip()`. Título e descrição (texto livre, ex.: "Inicialização segura") permanecem SEM cor — colorir o título pintava letras soltas do texto descritivo (corrigido).

---

## Ordem sugerida e fechamento
Tarefa 5 (desativar verificação) → Tarefa 3 (regressão dos botões) → Tarefa 4 (bug do ✕) → Tarefa 1 → Tarefa 2. Tudo no `01` (+ checagem no `03`).
Após aprovar no HTML: **sincronizar o app** (`flownc/ui` / theme/CSS) numa etapa seguinte.
Sem `git commit` automático — só ao encerrar a sessão ou quando o Mestre pedir.
