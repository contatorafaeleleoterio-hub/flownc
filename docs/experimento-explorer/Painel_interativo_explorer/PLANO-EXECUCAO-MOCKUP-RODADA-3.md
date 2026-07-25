# Plano de Execução — Rodada 3: Refatoração de clareza do Mockup Explorador + Área de Trabalho

> ⛔ **EXECUTADO E SUPERADO (25/07/2026).** As 8 etapas (0–7) concluídas; regras registradas no `03-DECISOES-PAINEL.md` §11. Registro histórico — não usar como plano. O único plano vivo da frente Explorer é `05-PLANO-DE-EXECUCAO-MVP.md` (nesta pasta).

**Alvo único:** `docs/experimento-explorer/01-MOCKUP-EXPLORER.html` (mockup isolado — contrato canônico e DS **não são tocados**).
**Regra-mãe:** a dinâmica aprovada NÃO muda (Explorador → Preparar lote → Enviar → Área agrupada por ponto zero → gaveta Setup/Por código → Conferir → Executar). Só clareza, correção e regras de usinagem.
**Docs a atualizar no fim:** `03-DECISOES-PAINEL.md` (novas regras), `NOTAS-DS.md` (componentes novos).

## Contexto

O Mestre reportou: interação confusa, excesso de informação, fuga da proposta e violação de regras de usinagem. A auditoria ao vivo (navegador, 12/07/2026) confirmou e achou a causa raiz: o mockup **abria 100% vazio** por um `ReferenceError` no `renderFiles()` (já corrigido — linha 3429, loop `_it` vs `f/fi`). Por baixo, 3 famílias de problemas: (1) bugs que mentem sobre o estado (Conferir vestido de execução, botão destrutivo, formulário que não zera, números que não batem); (2) contradições com as 20 decisões de 11/07 (chips `G54→G55` que a A1 extinguiu, refrigeração sem rótulos humanos); (3) lacunas de regra de usinagem (multi-ferramenta sem aviso, rótulo "Rotação Máxima" mentindo sobre o S, G68 sem centro). E falta uma camada de orientação de próximo passo.

## Índice (regra global de acompanhamento)

~~0. Gavetas do trilho direito — exclusão mútua + fim da lista duplicada no Editor rápido — **intermediário** *(achado do Mestre em 12/07)*~~
~~1. Conferir ≠ Executar — separar os dois relatórios — **avançado**~~
~~2. Aplicar a A1 de verdade — extinguir chip de ponto zero — **intermediário**~~
~~3. Higiene de estado — zerar formulário, Esc, plural, números — **pequeno**~~
~~4. Vocabulário de usinagem — refrigeração, Rotação (S), centro do G68 — **pequeno**~~
~~5. Regra de conflito multi-ferramenta (espelho da regra 3 do WCS) — **intermediário**~~
~~6. Camada de orientação — linha de etapas + redução de ruído — **intermediário**~~
~~7. Registro nos docs + smoke final — **pequeno**~~

---

### Etapa 0 — Gavetas do trilho direito (achado do Mestre, 12/07)

**Problema 1 — gavetas empilhadas:** `side-panel` (Editar rápido/Importar), `fx-drawer` (Editor/Calc/Tabelas) e `cfg-drawer` (Configuração) são todas `position:fixed; right:72px; z-index:60` e cada uma abria sem fechar as irmãs — abrir a Calculadora com o Editor aberto deixava o Editor por cima. **Regra definida:** o slot à esquerda do trilho é ÚNICO; itens fixos = trilho (sempre) e rodapé Conferir/Executar (no Lote); itens alternáveis = as 3 gavetas, sempre uma por vez (`closeRightDrawers(except)` chamado por `fxDrawerOpen`, `openPanelShell` e `cfgOpenFn`). Exceção documentada: Editor 2D do Lote (coreografia própria na área central — decisão B3).

**Problema 2 — lista duplicada/redundante:** o Editor rápido tinha lista de programas própria (`fx-ed-list`, 188px) duplicando a lista principal que continua na tela; e a coluna Códigos seguia visível com o código aberto do lado. **Regra definida:** uma lista, uma verdade — a lista principal É o navegador do editor (clique na linha troca o arquivo; linha ativa destacada; bolinha laranja = edição não salva). Com QUALQUER gaveta aberta, a lista compacta para só Nome em qualquer largura (regra B7 ampliada — antes só ≤1366px; Códigos/Modificado/Tamanho voltam ao fechar).

Status: **implementada em 13/07** (mutua exclusão, remoção da `fx-ed-list`, compactação global, dirty-dot na lista principal).

### Etapa 1 — Conferir ≠ Executar (dependência de tudo; é o bug mais perigoso)

Hoje `openCheckReport()` (linha ~3992) reusa `#modal-report` (linha ~2492), cujo título é fixo "Relatório de execução" e cujos botões são "Limpar concluídos da área" / "Voltar ao Explorador". Pior: `buildReport()` seta `lastReportTargets = files`, então `reportClearCompleted()` (linha ~4149) **apaga a área inteira sem nada ter sido executado**.

- Dar 2 modos ao `#modal-report` via flag (`reportMode = 'check' | 'exec'`):
  - **Modo conferência** (chamado pelo botão Conferir): título "Relatório de conferência", subtítulo "Nada foi gravado ainda", rodapé com `[Voltar e ajustar]` (ghost) + `[Executar agora]` (CTA laranja → chama `openConfirm()`). Sem "Limpar concluídos".
  - **Modo execução** (chamado ao fim de `executeAll()`): mantém título e as 2 saídas atuais ("Limpar concluídos da área" / "Voltar ao Explorador") — decisão A6 intacta.
- `reportClearCompleted()` só pode agir sobre programas com `execucao` concluída (guarda de segurança mesmo no modo exec).
- Texto do item de relatório na conferência em tempo futuro ("→ será G55"), no de execução em passado ("→ virou G55 ✓").

### Etapa 2 — A1 de verdade: ponto zero vive SÓ no grupo

O motor já obedece (campo `wo` do Setup só move de grupo — `cfgApplyWithUndo`, linha ~5149). Quem viola é:
- **`DEMO_STATE`** (linha ~2712): remover os chips `{type:'sub',from:'G54',to:'G55'}` de O2500 e O2502; o estado "vai virar G55" deve nascer do `wo:'G55'` + varredura `fxCheckWCS` (que já gera "Encontrado G54 → será G55" no relatório). Recompor os chips demo de O2502 com outro exemplo (ex.: `S2500→S3000`) para a lista continuar rica.
- **Formato "Por código"**: se o operador digitar G54–G59/G54.1 no campo DE ou PARA da aba Substituir, bloquear com dica inline "Ponto zero é definido pelo grupo — arraste o programa ou use o bloco Ponto Zero do Setup" (segue a decisão A1: "o chip explícito deixa de existir para ponto zero"; reversível se o Mestre preferir só avisar).
- A linha da lista pode mostrar o **badge informativo** de WCS detectado ≠ grupo (ex.: `G54 ⭢ grupo` em cinza, tooltip "a Conferência fará a troca") — informação, não edição; sem botões de chip.

Status: **implementada em 17/07** (chips `sub G54→G55` removidos de O2500/O2502 no `DEMO_STATE`; O2500 e O2503 agora demonstram a conversão via mismatch `wo` × G-code real detectado por `fxCheckWCS`; O2502 ganhou exemplo não-WCS `S3000→S3500`; modelo salvo "Offset G54→G55" trocado por "M09→M08"; campo De/Para da aba Substituir bloqueia G54–G59/G54.1 com dica inline "Ponto zero é definido pelo grupo…"; badge informativo cinza `<código> ⭢ <grupo>` adicionado na linha da lista via `wcsBadge()`). Sintaxe JS validada (`node -e`); **revisão visual no navegador ainda pendente** — sem Claude-in-Chrome conectado nesta sessão para smoke automático, servidor local não deixado no ar.

### Etapa 3 — Higiene de estado (pequenas mentiras da UI)

- `cfgApplyClick()` (linha ~5166): após aplicar, **limpar os campos do Setup**, esconder a prévia viva, desabilitar o CTA e manter a seleção (padrão 2.9.0 do DS: seleção só zera no Executar). Elimina o clique-duplo que duplica chips.
- **Esc fecha** `#modal-report`, `#modal-confirm` e popovers (listener global de keydown, respeitando modal de progresso).
- Plural: `woHeaderEl()` linha ~4507 gera "edição"+"ões" = "ediçãoões". Trocar por `${n===1?'edição':'edições'}`. Varredura pelos demais "…ção(ões)"/"programa(s)" em CTAs e prévia viva → texto plural correto ("4 edições em 2 programas").
- **Uma verdade por número:** rodapé (`s-progs/s-edits/s-warns`, linha ~3896), cabeçalhos de grupo (`woHeaderEl`) e prévia viva devem sair todos da MESMA função de contagem (criar `countPlanned()` única que soma chips + conversões WCS pendentes). Hoje rodapé diz 12, chips somam 10.

Status: **implementada em 17/07**. `cfgApplyClick()` agora chama `cfgClearFields()` (zera T/H/S/refrigeração/rotação/ponto zero do Setup, mantém a seleção) depois de aplicar — elimina a duplicação por clique duplo. Esc já fechava `#modal-report`/`#modal-confirm`/combos via listener existente (linha ~6254) — só faltava o popover "Modelos salvos", adicionado agora. Bug de plural `edição`+`ões`="ediçãoões" corrigido em `woHeaderEl` e no modal de execução (`renderConfirmStatsAndGroups`); prévia viva e botão "Aplicar" do Setup também corrigidos. Criada `countPlanned(list)` (soma chips + conversão WCS pendente) e adotada em `checkBlocker()`, `updateStats()`, `woHeaderEl()` e `renderConfirmStatsAndGroups()` — fonte única; `fxFileHasWarning()` (helper duplicado e com bug — `chk.conflicts` não existe no retorno de `fxCheckWCS`) removida por ficar órfã. Sintaxe JS validada; revisão visual no navegador ainda pendente (mesma limitação da Etapa 2 — sem Claude-in-Chrome nesta sessão).

### Etapa 4 — Vocabulário de usinagem (nome do campo = efeito do campo)

- Refrigeração (linha ~2410): botões viram `M7 · Ar` / `M8 · Fluido` / `M9 · Desligar` (rótulo humano permanente, decisão do doc §5.3 da spec; o `cfg-cool-lbl` dinâmico continua como reforço).
- RPM: rótulo "Rotação Máxima (RPM)" → **"Rotação (S)"**, hint mantido ("substitui a rotação S existente"). "Máxima" é limite (G50/G92 S), outro conceito — o nome atual mente.
- G68: acrescentar à hint "Gira em torno do zero da peça (X0 Y0 do ponto zero do grupo)". Sem campo novo.

Status: **implementada em 17/07**. Botões de refrigeração agora "M7 · Ar" / "M8 · Fluido" / "M9 · Desligar" (rótulo permanente no botão; `cfg-cool-lbl` dinâmico intocado, continua reforçando). Título do bloco RPM trocado de "Rotação máxima (RPM)" para "Rotação (S)" (hint mantido). Hint do bloco de rotação de peça ganhou a frase sobre o centro do G68. Só HTML/texto — sem mudança de JS, sem risco de sintaxe.

### Etapa 5 — Regra de conflito multi-ferramenta (espelho da regra 3 do WCS)

`fxCheckWCS` (linha ~4468 em diante) já implementa as 5 regras Fanuc para G54–G59. Criar `fxCheckTools(f)` análoga, usada pelo Setup e pela Conferência:
- 1 ferramenta (mesmo T repetido) → troca automática de todas as ocorrências; relatório "encontrado T01 (2×) → será T05".
- **2+ T distintos no arquivo → aviso de conflito, nunca troca cega** (o operador decide na linha, padrão do RPM múltiplo).
- Nenhum T → aviso "programa sem ferramenta declarada".
- Mesma regra vale para H (compensação). O badge da coluna Códigos do Explorador já mostra os T detectados — ganha ⚠ quando multi-T, igual ao multi-WCS.
- Prévia viva e relatório de conferência passam a citar o alcance real ("T01→T05 em todas as 2 ocorrências").

Status: **implementada em 17/07**. `fxCheckTools(f)` criada (mede T/H distintos no G-code real do arquivo). `cfgIntentChips()` (Setup) agora consulta essa função antes de criar o chip de T/H: 1 valor distinto → chip normal com `scopeNote` mostrando o alcance real (`chipDetail` passou a exibir `T01 (2×) → T05` em vez do genérico `T → T05`); 0 ou 2+ valores distintos → chip nasce com `conflict:true` e `conflictMsg` explicando o motivo (sem ferramenta declarada / conflito com a lista de T's encontrados) — nunca troca cega, mesmo padrão do aviso de RPM múltiplo. Hint dinâmico `#cfg-tool-hint` no Setup avisa multi-T antes mesmo de aplicar (espelha o hint de RPM em `cfgRefresh()`). Badge "Códigos" do Explorador (`fxScanCodesHTML`): multi-T agora usa `.fx-badge.warn` com ⚠ (igual ao multi-WCS, antes era neutro); sem T declarado ganhou badge de aviso "Sem T" (antes não mostrava nada). Regra vale igualmente para H (compensação). Sintaxe JS validada; revisão visual no navegador ainda pendente.

### Etapa 6 — Camada de orientação (o "usuário perdido")

Sem mudar nenhum mecanismo:
- **Linha de etapas** discreta no topo da Área de Trabalho: `1 Agrupar · 2 Configurar · 3 Conferir · 4 Executar`, com a etapa atual acesa (deduzida do estado: sem edições=1/2; com edições=3; pós-conferência=4). É texto+CSS, não navegação.
- **Grupos vazios colapsados em 1 linha** ("G56 — vazio · arraste para cá"), sem a frase longa duplicada.
- **"Replicar no grupo (N)"** só aparece quando o campo do bloco está preenchido (hoje são 5 links permanentes = ruído). **Remover do bloco Ponto Zero** (replicar destino no grupo é semanticamente vazio — todos já têm o mesmo destino).
- Cabeçalho da gaveta diz o PORQUÊ da seleção: "2 programas selecionados — recém-enviados do Explorador" na chegada via A2.
- CTA do Setup: "Aplicar 4 edições em 2 programas" (número vivo, plural correto — já coberto na etapa 3).

Status: **implementada em 17/07**. Linha `1 Agrupar · 2 Configurar · 3 Conferir · 4 Executar` adicionada no topo do cartão da Área de Trabalho (`#wt-steps`, texto+CSS via `wtRenderSteps()`, chamada no fim de `renderFiles()`); etapa acesa deduzida do estado (sem programas=1, sem edições=2, com edições=3, `wtConferredCount` bate com o total atual após Conferir=4 — se o total mudar depois, volta pra 3 sozinho). Grupos vazios agora em 1 linha ("G56 — vazio · arraste para cá" / "G56 — nada nesta busca", antes eram frases longas). Botão "Replicar no grupo" removido do bloco Ponto Zero (replicar destino no próprio grupo não faz sentido) e nos 4 blocos restantes só aparece quando o campo correspondente está preenchido (`data-rf` + `cfgFieldsFilled()` em `cfgRefresh()` — antes eram 5 links permanentes). Cabeçalho da gaveta (`cfg-status`) agora diz "— recém-enviados do Explorador" quando a seleção chegou via A2 (`f.justArrived`). Sintaxe JS validada; revisão visual no navegador ainda pendente.

### Etapa 7 — Registro + smoke final

- `03-DECISOES-PAINEL.md`: adicionar seção "Rodada 3 (refino de clareza)" com as regras novas (relatório em 2 modos, regra multi-T, bloqueio de WCS no Por código, linha de etapas).
- `NOTAS-DS.md`: catalogar linha de etapas e badge "WCS ⭢ grupo" como componentes candidatos.
- Smoke no navegador (fluxo completo: seed → preparar lote → enviar → setup → aplicar 2× (não duplica) → conferir (modo check) → executar (modo exec) → limpar concluídos) + conferir em 1366×768 (B7).

Status: **concluída em 17/07 — validada pelo Mestre no navegador.** `03-DECISOES-PAINEL.md` ganhou a seção `## 11. Rodada 3 (refino de clareza)` (6 subitens, um por etapa 1-6, formato Problema/Decisão/Por quê igual ao resto do doc). `NOTAS-DS.md` ganhou as linhas 13 (`.wt-steps`) e 14 (`.wcs-badge`) na tabela de componentes candidatos. Fiz rastreio manual de código (não navegador) do roteiro do smoke — seed→preparar→enviar→setup→aplicar 2×→conferir→executar→limpar — sem achar quebra: `cfgApplyClick()` zera os campos após aplicar, então o 2º clique bate em `fields.size===0` e é bloqueado antes de duplicar; `openCheckReport()`/`setReportMode('check')` nunca oferece "Limpar concluídos"; ids de DOM referenciados pelas mudanças desta rodada (`cfg-tool-hint`, `wt-steps`, `sub-wcs-msg`, `models-popover`) todos existem no HTML. **Não consegui abrir navegador real nesta sessão** (sem Claude-in-Chrome conectado; computer-use só dá acesso leitura a browsers) — falta a passada visual de verdade e o teste em 1366×768. Índice da Rodada 3 mantido sem riscar o item 7 até esse smoke rodar de fato.

## Verificação

Servir a pasta (`python -m http.server` em `docs/experimento-explorer/`) e percorrer no navegador o roteiro do smoke da Etapa 7, conferindo: (a) Conferir nunca mostra "Concluído" nem oferece "Limpar concluídos"; (b) nenhum chip `G54→G55` existe em lugar nenhum; (c) rodapé = soma dos cabeçalhos de grupo = prévia viva; (d) Aplicar 2× não duplica; (e) Esc fecha modais; (f) arquivo multi-T gera ⚠ e não troca cega; (g) plural correto em todos os contadores. Sem console errors no F12.

## Fora de escopo (não fazer)

- Qualquer mudança no contrato canônico `docs/_canonico/` ou no app Python.
- Port das regras ao app real (vira change própria pós-aprovação do experimento).
- Import por grupo 📁+, placar de fatos, sequenciador (registrados, futuros).
