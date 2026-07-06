# 00 — ORDEM DE EXECUÇÃO (LER PRIMEIRO)

> **Regra de ouro:** o número do arquivo (`ITEM-01`, `ITEM-02`…) é só **etiqueta de identificação**, **NÃO** é a ordem de fazer. A ordem correta de execução está na tabela abaixo. Começar pela fundação; nunca pelo número menor.

## Por que a ordem importa
Os itens de interface (chips, seleção, execução) **mostram** dados que só existem depois que a **fundação** (modelo de dados + estados) estiver pronta. Fazer a interface antes da fundação = construir a etiqueta antes de existir o dado que ela exibe = retrabalho garantido. Detalhe técnico e dependências em `00-MAPA-DEPENDENCIAS.md`.

## Ordem correta de execução

| Fase | Passo | Item | O que é (linguagem simples) |
|------|-------|------|------------------------------|
| **P0 — Fundação** | 1 | **ITEM-13** | Modelo de dados: as 5 situações da alteração (`pendente / aplicada / nao_encontrada / conflito / orfa`). |
| P0 | 2 | **ITEM-11** | Formalizar/testar as 4 dimensões de estado (separar o que é seleção do que é domínio). |
| P0 | 3 | **ITEM-10** | Travar o acúmulo de alterações por programa, com testes de regressão. |
| **P1 — Chips e estados** | 4 | **ITEM-01** | Padronizar a etiqueta da alteração (chip): ícone + resumo curto + tooltip + ✕ (e ✎, ver decisão abaixo). |
| P1 | 5 | **ITEM-03** | Diferenciar chip (alteração) de aviso (erro/estado). |
| P1 | 6 | **ITEM-05** | Estado de "execução concluída". |
| P1 | 7 | **ITEM-06** | Reset da seleção + desfazer (undo) em lote. |
| **P2 — Refino de layout** | 8 | **ITEM-12** | Ordem dos indicadores na linha. |
| P2 | 9 | **ITEM-02** | Overflow controlado (+N quando há muitos chips). |
| P2 | 10 | **ITEM-04** | Seleção da lista (clique na linha marca + mantém checkbox). |
| P2 | 11 | **ITEM-07** | Reposicionar o botão "Limpar". |
| **P3 — Editor** | 12 | **ITEM-08** | Editor de código livre (CodeMirror 6, MIT, offline). Maior esforço. |
| P3 | 13 | **ITEM-09** | Reverter (depende do snapshot definido no ITEM-08). |

## Workflow por item — ANTES de gerar o plano de execução (decidido 02/07/2026)
Para **cada item**, nesta ordem, e só então gerar o plano:
1. **Cópia do contrato primeiro.** Gerar **uma cópia do próprio contrato** `01-PAINEL-CONTRATO-VISUAL.html` dentro desta pasta de planejamento (`SUGESTAO-ITEM-NN-<slug>.html`). A nova atualização de interface é aplicada **na cópia** — o contrato canônico `01` **não** é tocado nesta fase.
2. **Aprovação do Mestre** sobre a cópia. Só **depois de confirmado** a mudança é passada para o contrato oficial `01`.
3. **Design System.** Se o componente — e suas **interações e regras de animação** — ainda não existir no DS (`03`/`04`), criar lá (bump de versão). DS ↔ painel são espelhos.
4. **Contrato oficial `01`.** Passar o componente reutilizável para o contrato (a legenda/gallery fica só no DS/planejamento).
5. **Plano de execução (OpenSpec).** `openspec new change` → 4 artefatos → `openspec validate`. Depois `/opsx:apply` para implementar.
6. **Implementação Bridge → Core → App + testes**, marcando tasks `[x]`.

## Playbook rápido por item (economia de tokens — validado no ITEM-13)
Sequência enxuta que evita leitura redundante e retrabalho (detalhe em `PROTOCOLO-DE-MELHORIAS.md §5.1`):
- **Confie no `ITEM-NN`, mas confirme o símbolo** com um `grep -n` antes de editar — nomes derivam (ex.: doc dizia `_rebuild_chips`, real é `_rebuild_derived`).
- **Leia por range** (função-alvo) e **tokens `--var` uma vez**; nunca o arquivo inteiro.
- **`cp` do contrato + bloco escopado** no topo da cópia (`<style>` com classe própria); nunca reescrever o HTML gigante.
- **Mudança aditiva + sinal derivado** (ex.: `conflict` derivado de `status`) → suíte verde sem tocar no front-end.
- **Fundação ≠ religar UI**: fechar com testes de **estado (JSON)**, não de render. Religar chips/avisos é dos itens de interface.
- **Baseline de `pytest` antes** de escrever testes novos; depois some os do item.
- **Fundação já quase pronta:** seleção já separada do domínio (`web_bridge.py:78,144`) — não re-investigar.

## Playbook para itens VISUAIS (validado no ITEM-01 — máxima economia de token)
O contrato `01` tem ~3600 linhas: **nunca** o leia inteiro nem o reescreva. Sequência:
1. **Não use a tool Edit na cópia** (exigiria ler o arquivo gigante). Em vez disso: escreva **um script Python no scratchpad** que lê o `01`, aplica `str.replace` com `assert count==1` por troca, e grava a cópia `SUGESTAO-ITEM-NN-*.html`. Rode com o venv. Barato e verificável.
2. **Descubra os alvos por `Grep -n -C`** (CSS do componente, função de render, helpers) — só os ranges necessários, nunca o arquivo todo. Confirme nomes de função/variável antes (`switchTab`, `val`, `chipDetail`, `renderFiles`).
3. **Mostre a cópia ao Mestre** (só o caminho em bloco de código) e espere o GATE.
4. **Após aprovado, aplique as MESMAS trocas** — agora com a tool Edit (as strings antigas são únicas e curtas) — em: `03-DESIGN-SYSTEM.html` (CSS+demo), `04-DESIGN-SYSTEM.md` (bump de versão) e `01-…html`. Contrato deve ficar **idêntico** à cópia (confirme com `diff`; diferença só de CRLF/LF é OK).
5. **Reuso > backend novo:** confira se o bridge já entrega os campos que o front precisa (`_rebuild_derived` monta `from/to/block/pos/prefix/code/editId`). Fluxos novos (ex.: ✎ corrigir) costumam ser religáveis com funções JS existentes (`switchTab`+`removeProgramEdit`) — **sem** método de bridge novo.
6. **Item visual não muda backend → só rode `pytest` para provar zero regressão**; a validação de fidelidade é a **revisão visual** (o Mestre aprova a cópia = revisão feita). Não escreva teste de render em pytest.
7. **Atualize TODA demo do componente no DS**, não só uma: o chip aparece na seção "Estados da alteração" **e** em "Listas e cartões". Um `Grep 'class="chip'` no DS lista todas.
8. **`.chips-cell` e afins:** ao reusar um contêiner do contrato no DS, cheque se a classe existe no DS (senão o layout colapsa) — espelhe a regra do `01`.

> Fluxo completo por item = **6 passos** (cópia→aprova→DS→contrato→OpenSpec→implementa). Itens de **fundação** (13/11/10) pulam passos 1–4 (sem visual); itens **visuais** (01, 03, 05, 12…) fazem todos.

> Início do workflow: **ITEM-13** ✅ · **ITEM-11** ✅ · **ITEM-10** ✅ · **ITEM-01** ✅ · **ITEM-03** ✅ · **ITEM-05** ✅ · **ITEM-06** ✅ · **ITEM-12** ✅ · **ITEM-02** ✅ · **ITEM-04** ✅ (P0 completa + P1 completa + 3 P2). **Próximo: ITEM-07** (reposicionar botão Limpar). 250 testes verdes.

## ⚡ Playbook ULTRA-enxuto v2 (meta: metade dos tokens — validado no ITEM-05)
Aplicar SEMPRE. Cada regra abaixo corta leitura/etapa redundante:
1. **Leitura de contexto = 3 arquivos e só.** No "continuar": `CLAUDE.md` (auto) + `02-CONTEXTO §17.2` (o resto do doc raramente muda a tarefa) + `HANDOFF.md`. Depois: **este `00`** + o `ITEM-NN` do item. **Nada mais.** Não reabrir `00-MAPA-DEPENDENCIAS`, PRD, arquitetura etc. salvo dúvida real.
2. **Alvos num único `Grep`.** Junte todos os símbolos do item numa só chamada `Grep -n` (regex com `|`). Depois 1–2 `Read` por *range* (nunca arquivo inteiro). Tokens dos `--var` uma vez.
3. **Cópia por script `str.replace` + `assert count==1`** no scratchpad (venv). Arquivo CRLF → `newline=""` e use `\r\n` em strings-alvo multi-linha (LF nas inseridas é tolerado — diff só CRLF/LF).
4. **Contrato `01` = `cp` da cópia aprovada** (não reaplicar os Edits um a um). Confirme com `diff -q` → "IDENTICOS". Garante fidelidade e zera re-leitura do arquivo gigante.
5. **DS: só CSS + 1 demo/legenda** perto da seção temática (achada por `Grep`), + bump no `04`. Não varrer o DS inteiro.
6. **PULAR OpenSpec em item puramente visual/sem backend.** Registro formal = o bump do `04` + esta linha de status. `pytest` prova a não-regressão; não criar change nem escrever teste de render. (OpenSpec só quando há mudança real de Bridge/Core.)
7. **Validação visual só quando o Mestre pedir.** Não sugerir por padrão; a aprovação da cópia (passo 2 do ciclo) já é a revisão de fidelidade.
8. **Nunca reler arquivo recém-editado** para "conferir" — o Edit/Write falha se não casar.

## Fluxo de implementação de cada item (inegociável)
Para todo item com parte visual, seguir nesta ordem: **Design System (`03`/`04`) → Contrato Visual (`01`) → Bridge (`web_bridge.py`) → Core (`flownc/core/`) → JS/HTML do app**. DS ↔ painel são espelhos; nada de "port aproximado".

## Decisões travadas do Mestre (02/07/2026)
1. **ITEM-04 (seleção):** clique na linha marca/desmarca o programa; o checkbox continua funcionando (os dois selecionam). Editor abre só pelo ✎.
2. **ITEM-08 (editor):** CodeMirror 6 (grátis, MIT, offline no EXE). Gravação do core intacta. Entra por último (P3), com testes.
3. **ITEM-13 (modelo):** lista única de 5 situações (`pendente/aplicada/nao_encontrada/conflito/orfa`). "Rascunho" descartado.
4. **ITEM-01 (chip) — ✎ e gaveta (decidido 02/07/2026):**
   - O **✎ (lápis) mora na etiqueta da alteração (chip)** e serve para **corrigir os dados daquela alteração** (ex.: mudar "M03→M04" para "M03→M05"). **Não** é o Editor 2D (ITEM-08) nem abre o editor de código — são coisas diferentes. Mestre aprovou o ✎ no chip.
   - **Manter a gaveta de detalhe** (clicar no corpo do chip expande os detalhes completos). Boa prática de UI/UX: chip mostra o resumo essencial na hora, detalhe completo fica a um clique (resumo → detalhe sob demanda). O ✕ e o ✎ vivem no próprio chip (com `stopPropagation`); o clique no corpo continua abrindo a gaveta.

## Próximo passo
P0 + P1 + 3 P2 concluídos (13/11/10/01/03/05/06/12/02/04). **Próximo: ITEM-07** (reposicionar botão Limpar), seguindo o **Playbook ULTRA-enxuto v2** acima. Só ao receber ordem explícita do Mestre.
