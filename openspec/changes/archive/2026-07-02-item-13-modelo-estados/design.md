## Context

O estado do lote vive na ponte `flownc/ui/web_bridge.py`: seleção em `selectedProgramIds` (`:78`), edições em `self._edits: list[tuple[str, Edicao]]` (`:144`) e projeção por programa em `chips` (`_rebuild_chips`, `:765`). Hoje cada chip carrega só `conflict:bool` + `conflictMsg` (`:789,809`) e a execução é uma flag global no JS (`01-…html:1643`). O domínio (`flownc/core/models.py`) já tem `Severity` (OK/WARNING/CRITICAL) e `ScanResult.files_without_matches`. O achado transversal do diagnóstico confirma que a seleção **já** está separada do domínio — a regressão temida não existe; o trabalho é formalizar + testar.

## Goals / Non-Goals

**Goals:**
- Um enum único de 5 situações (`pendente/aplicada/nao_encontrada/conflito/orfa`) no core, consumido pela ponte.
- Cada chip expõe `status`; `conflict:bool` passa a ser derivado (retrocompat, sem regressão visual).
- `execucao` por programa (`aplicadas/total/quando`) preenchido por `runCheck`/`publish`.
- Testes de serialização da ponte e de mapeamento das 5 situações.

**Non-Goals:**
- Migrar o render dos chips/avisos para consumir `status` (é dos itens 1/3/5).
- Persistir `execucao` entre sessões / histórico (fica para item de execução; aqui é só na sessão).
- Editor 2D e reverter (itens 8/9).

## Decisions

- **Onde mora o enum:** criar `StatusAlteracao(str, Enum)` em `flownc/core/models.py`, ao lado de `Severity`, com os 5 valores. Motivo: core é tipado (mypy strict) e testável; a ponte importa e serializa a string.
- **Derivação (não armazenar avisos):** `_rebuild_chips` calcula `status` a partir do scan/plano:
  - sem programa marcado → `orfa`;
  - zero ocorrências (`n==0`) → `nao_encontrada`;
  - duplicado/colisão (`r.duplicado or r.colide_disco`) → `conflito`;
  - senão, se `execucao` marcou aplicada → `aplicada`; caso contrário `pendente`.
- **Retrocompat:** `conflict = status in {nao_encontrada, conflito, orfa}` — reproduz exatamente o âmbar atual; `conflictMsg` mantido.
- **Execução:** `publish`/`runCheck` gravam `p["execucao"] = {"aplicadas": k, "total": t, "quando": ts}` e marcam as alterações efetivadas como `aplicada`. Bloqueio de execução quando houver `conflito`/`orfa`.
- **Mapeamento com `07-ARQUITETURA.md:103-109`:** `Válida→pendente`, `Órfã→orfa`, `Conflito→conflito`; acrescidos `aplicada` e `nao_encontrada`. Atualizar a tabela para não criar um terceiro dicionário.

## Risks / Trade-offs

- **Mudar o schema JSON pode quebrar o render se não sincronizado na mesma leva.** Mitigação: manter `conflict`/`conflictMsg` derivados; adicionar `status` de forma aditiva; testes de serialização cobrindo o formato consumido pelo HTML.
- **`nao_encontrada` hoje é tratado como `conflict=true` (âmbar).** Mantido igual nesta fase; a separação chip×aviso é o item 3 — evita mudança de comportamento fora de escopo.
- **Execução parcial:** definir `total` como nº de alterações tentadas naquele programa; ambiguidade resolvida no teste (contadores por programa, não globais).
