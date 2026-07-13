# Plano de Execução — Rodada 3: Refatoração de clareza do Mockup Explorador + Área de Trabalho

**Alvo único:** `docs/experimento-explorer/01-MOCKUP-EXPLORER.html` (mockup isolado — contrato canônico e DS **não são tocados**).
**Regra-mãe:** a dinâmica aprovada NÃO muda (Explorador → Preparar lote → Enviar → Área agrupada por ponto zero → gaveta Setup/Por código → Conferir → Executar). Só clareza, correção e regras de usinagem.
**Docs a atualizar no fim:** `03-DECISOES-PAINEL.md` (novas regras), `NOTAS-DS.md` (componentes novos).

## Contexto

O Mestre reportou: interação confusa, excesso de informação, fuga da proposta e violação de regras de usinagem. A auditoria ao vivo (navegador, 12/07/2026) confirmou e achou a causa raiz: o mockup **abria 100% vazio** por um `ReferenceError` no `renderFiles()` (já corrigido — linha 3429, loop `_it` vs `f/fi`). Por baixo, 3 famílias de problemas: (1) bugs que mentem sobre o estado (Conferir vestido de execução, botão destrutivo, formulário que não zera, números que não batem); (2) contradições com as 20 decisões de 11/07 (chips `G54→G55` que a A1 extinguiu, refrigeração sem rótulos humanos); (3) lacunas de regra de usinagem (multi-ferramenta sem aviso, rótulo "Rotação Máxima" mentindo sobre o S, G68 sem centro). E falta uma camada de orientação de próximo passo.

## Índice (regra global de acompanhamento)

0. Gavetas do trilho direito — exclusão mútua + fim da lista duplicada no Editor rápido — **intermediário** *(achado do Mestre em 12/07)*
1. Conferir ≠ Executar — separar os dois relatórios — **avançado**
2. Aplicar a A1 de verdade — extinguir chip de ponto zero — **intermediário**
3. Higiene de estado — zerar formulário, Esc, plural, números — **pequeno**
4. Vocabulário de usinagem — refrigeração, Rotação (S), centro do G68 — **pequeno**
5. Regra de conflito multi-ferramenta (espelho da regra 3 do WCS) — **intermediário**
6. Camada de orientação — linha de etapas + redução de ruído — **intermediário**
7. Registro nos docs + smoke final — **pequeno**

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

### Etapa 3 — Higiene de estado (pequenas mentiras da UI)

- `cfgApplyClick()` (linha ~5166): após aplicar, **limpar os campos do Setup**, esconder a prévia viva, desabilitar o CTA e manter a seleção (padrão 2.9.0 do DS: seleção só zera no Executar). Elimina o clique-duplo que duplica chips.
- **Esc fecha** `#modal-report`, `#modal-confirm` e popovers (listener global de keydown, respeitando modal de progresso).
- Plural: `woHeaderEl()` linha ~4507 gera "edição"+"ões" = "ediçãoões". Trocar por `${n===1?'edição':'edições'}`. Varredura pelos demais "…ção(ões)"/"programa(s)" em CTAs e prévia viva → texto plural correto ("4 edições em 2 programas").
- **Uma verdade por número:** rodapé (`s-progs/s-edits/s-warns`, linha ~3896), cabeçalhos de grupo (`woHeaderEl`) e prévia viva devem sair todos da MESMA função de contagem (criar `countPlanned()` única que soma chips + conversões WCS pendentes). Hoje rodapé diz 12, chips somam 10.

### Etapa 4 — Vocabulário de usinagem (nome do campo = efeito do campo)

- Refrigeração (linha ~2410): botões viram `M7 · Ar` / `M8 · Fluido` / `M9 · Desligar` (rótulo humano permanente, decisão do doc §5.3 da spec; o `cfg-cool-lbl` dinâmico continua como reforço).
- RPM: rótulo "Rotação Máxima (RPM)" → **"Rotação (S)"**, hint mantido ("substitui a rotação S existente"). "Máxima" é limite (G50/G92 S), outro conceito — o nome atual mente.
- G68: acrescentar à hint "Gira em torno do zero da peça (X0 Y0 do ponto zero do grupo)". Sem campo novo.

### Etapa 5 — Regra de conflito multi-ferramenta (espelho da regra 3 do WCS)

`fxCheckWCS` (linha ~4468 em diante) já implementa as 5 regras Fanuc para G54–G59. Criar `fxCheckTools(f)` análoga, usada pelo Setup e pela Conferência:
- 1 ferramenta (mesmo T repetido) → troca automática de todas as ocorrências; relatório "encontrado T01 (2×) → será T05".
- **2+ T distintos no arquivo → aviso de conflito, nunca troca cega** (o operador decide na linha, padrão do RPM múltiplo).
- Nenhum T → aviso "programa sem ferramenta declarada".
- Mesma regra vale para H (compensação). O badge da coluna Códigos do Explorador já mostra os T detectados — ganha ⚠ quando multi-T, igual ao multi-WCS.
- Prévia viva e relatório de conferência passam a citar o alcance real ("T01→T05 em todas as 2 ocorrências").

### Etapa 6 — Camada de orientação (o "usuário perdido")

Sem mudar nenhum mecanismo:
- **Linha de etapas** discreta no topo da Área de Trabalho: `1 Agrupar · 2 Configurar · 3 Conferir · 4 Executar`, com a etapa atual acesa (deduzida do estado: sem edições=1/2; com edições=3; pós-conferência=4). É texto+CSS, não navegação.
- **Grupos vazios colapsados em 1 linha** ("G56 — vazio · arraste para cá"), sem a frase longa duplicada.
- **"Replicar no grupo (N)"** só aparece quando o campo do bloco está preenchido (hoje são 5 links permanentes = ruído). **Remover do bloco Ponto Zero** (replicar destino no grupo é semanticamente vazio — todos já têm o mesmo destino).
- Cabeçalho da gaveta diz o PORQUÊ da seleção: "2 programas selecionados — recém-enviados do Explorador" na chegada via A2.
- CTA do Setup: "Aplicar 4 edições em 2 programas" (número vivo, plural correto — já coberto na etapa 3).

### Etapa 7 — Registro + smoke final

- `03-DECISOES-PAINEL.md`: adicionar seção "Rodada 3 (refino de clareza)" com as regras novas (relatório em 2 modos, regra multi-T, bloqueio de WCS no Por código, linha de etapas).
- `NOTAS-DS.md`: catalogar linha de etapas e badge "WCS ⭢ grupo" como componentes candidatos.
- Smoke no navegador (fluxo completo: seed → preparar lote → enviar → setup → aplicar 2× (não duplica) → conferir (modo check) → executar (modo exec) → limpar concluídos) + conferir em 1366×768 (B7).

## Verificação

Servir a pasta (`python -m http.server` em `docs/experimento-explorer/`) e percorrer no navegador o roteiro do smoke da Etapa 7, conferindo: (a) Conferir nunca mostra "Concluído" nem oferece "Limpar concluídos"; (b) nenhum chip `G54→G55` existe em lugar nenhum; (c) rodapé = soma dos cabeçalhos de grupo = prévia viva; (d) Aplicar 2× não duplica; (e) Esc fecha modais; (f) arquivo multi-T gera ⚠ e não troca cega; (g) plural correto em todos os contadores. Sem console errors no F12.

## Fora de escopo (não fazer)

- Qualquer mudança no contrato canônico `docs/_canonico/` ou no app Python.
- Port das regras ao app real (vira change própria pós-aprovação do experimento).
- Import por grupo 📁+, placar de fatos, sequenciador (registrados, futuros).
