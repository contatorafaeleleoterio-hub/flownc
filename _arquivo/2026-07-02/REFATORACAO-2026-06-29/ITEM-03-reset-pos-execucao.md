# ITEM 03 — Reset automático após executar

**Status:** pendente (plano revisado e completo) · **Tipo:** comportamento · **Prioridade:** 3 · **Depende de:** —
**Revisado em 2026-06-30** após auditoria de código (`web_bridge.py`: `publish` 527-564, `_rebuild_derived` 647-700, `_recompute_summary` 714-725, `_aplicar_renomeacoes` 615-632; init `_edits/_edit_seq` 134-135).

## Objetivo
Após uma publicação **bem-sucedida**, zerar automaticamente as edições configuradas e todos os indicadores derivados delas (chips por programa, contadores do resumo), deixando o painel pronto para uma nova operação sem estados antigos. **Os programas importados permanecem.**

## Meta (critério de conclusão)
Depois de `publish()` sem erros: `self._edits == []`, `self._edit_seq == 0`, `_state["edits"] == []`, todo `p["chips"] == []`, `_state["summary"] == {programsWithEdits:0, plannedEdits:0, warnings:0}`, e `len(_state["programs"])` inalterado. Coberto por teste novo; suíte existente verde (pytest no venv `flownc/.venv`), sem regressão.

## Decisões fechadas (resolvem as dúvidas do plano antigo)
- **Mantém os programas, zera só edições/indicadores.** Confirmado pela coerência com o ITEM 04 ("interface mostra apenas os programas, como recém-adicionados") — ambos preservam a área de trabalho. Não precisa perguntar ao Mestre.
- **Reset só no sucesso pleno (`not erros`).** Se houve erro parcial, manter as edições para o usuário corrigir/repetir; o modal de resultado já expõe os erros.

## Causa raiz (validada no código)
- ✔ Hoje `publish()` (527-564) **não** limpa nada: monta o modal de resultado e recarrega mtime/size (559-563), mas `self._edits` e os `p["chips"]` ficam intactos → próxima operação herda o estado.
- ✔ Os indicadores são **derivados**, não persistidos: `_rebuild_derived()` (647-700) reconstrói `p["chips"]`, `_state["edits"]` e o summary inteiramente a partir de `self._edits`. Logo, **zerar `self._edits` + chamar o rebuild já apaga todos os indicadores** — não há estado paralelo a caçar.
- ✎ A "coluna Editado" do ITEM 05 **ainda não existe** no código. O passo que a limpa é condicional à entrega do ITEM 05 (não inventar campo agora).

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — **Extrair `_reset_edits()`** (função única, reusada pelo ITEM 04): `self._edits = []`; `self._edit_seq = 0`; `self._rebuild_derived()`. O rebuild já zera chips/edits/summary lendo de `_edits` vazio. *Verifica:* teste unitário chamando `_reset_edits()` e conferindo a Meta.
Passo 2 — **Chamar `_reset_edits()` no fim de `publish()` apenas quando `not erros`**, depois de montar `_state["modal"]` (o reset não toca em `modal`, então o resultado continua visível). *Verifica:* teste "publicou com sucesso → estado zerado, modal preservado".
Passo 3 — **Reconciliar nome/identidade pós-rename.** Após renomear, `_aplicar_renomeacoes` (615-632) atualiza `self._paths` para o novo nome, mas `p["id"]`/`p["name"]` continuam os antigos — o estado "limpo" exibiria nome velho e `_scan_lote`/`_paths.get(p["id"])` pode falhar (chave `id` vs `name`). No fluxo de sucesso, antes do reset, atualizar `p["id"]`/`p["name"]` para o nome novo em disco. *Verifica:* teste "rename + publish → card mostra nome novo e `_paths.get(p['id'])` resolve".
Passo 4 — **(Condicional)** Quando o ITEM 05 (coluna "Editado") existir, incluir a limpeza do seu campo dentro de `_reset_edits()`. Gate: só após ITEM 05 mergeado.
Passo 5 — **Teste de não-regressão** em `flownc/tests/`: cobre Passos 2 e 3 (estado zerado, programas preservados, modal intacto, nome pós-rename).

## Auditoria (dentro do plano)
### Lacunas
- Plano antigo não definia "sucesso parcial" → resolvido (reset só em `not erros`).
- Faltava notar que chips são derivados → reset não precisa varrer indicadores manualmente.
- Faltava o passo de reconciliação de nome pós-rename (Passo 3).

### Suposições
- Presume-se que o modal de resultado é lido pelo JS a partir de `_state["modal"]` independentemente de `summary`/`chips`; o reset zera estes mas não `modal` (551-557) → resultado segue exibido. Confirmar no re-render JS ao fechar o modal.

### Riscos (prob × impacto)
- **Reset cedo demais (média × alto):** zerar edições mesmo com erro parcial faria o usuário perder a configuração — mitigado pelo gate `not erros`.
- **Nome stale pós-rename (média × médio):** sem o Passo 3, "estado limpo" mostra nome antigo e quebra `_paths.get(p["id"])` (chave `id` ≠ `name` no disco renomeado) — Passo 3 cobre.
- **I/O na GUI (baixa × baixo):** `_rebuild_derived()` chama `_scan_lote()` que relê os arquivos; aceitável por ser pós-publicação (não em digitação).

### Pontos cegos
- **Re-render JS:** garantir que, ao fechar o modal, o JS aplique o `getState()` já zerado (sem cache do estado anterior no front).
- **`_edit_seq`:** zerar evita ids `e{n}` crescerem indefinidamente entre operações; não é só cosmético — testes que casam ids ficam estáveis.
- **Renomeação sem publicação de conteúdo:** `publish` pode ter `gravados==0` e `renomeados>0` e ainda assim `not erros` → reset deve disparar (rename é execução válida).

## Mudança central desta revisão
O reset não é "apagar muitos estados", é **uma linha de verdade**: zerar `self._edits`/`_edit_seq` e deixar `_rebuild_derived()` reconstruir vazio. A revisão fecha as duas ambiguidades (preserva programas; reset só no sucesso pleno) e acrescenta o passo esquecido de reconciliar o nome do programa após renomear, sem o qual o "estado limpo" fica inconsistente com o disco.

## Processo
Comportamento puro de backend (sem mudança de UI/contrato). Não passa por DS/contrato `01`; só código Python + teste. (O botão manual equivalente é o ITEM 04, que reusa `_reset_edits()`.)

## Arquivos-chave
- `flownc/ui/web_bridge.py` — `publish` (527-564, ponto de chamada do reset); `_rebuild_derived` (647-700, motor dos indicadores); `_recompute_summary` (714-725); `_aplicar_renomeacoes` (615-632, atualiza `_paths`, **não** `p["id"]/name`); init `_edits/_edit_seq` (134-135).
- `flownc/tests/` — adicionar teste de reset pós-publish (espelhar fixtures dos testes de `publish` existentes).
