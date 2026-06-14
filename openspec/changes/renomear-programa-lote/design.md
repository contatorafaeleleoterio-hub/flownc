## Context

O design da função "Renomear programa" já está aprovado e prototipado no mockup `mockups/painel-final.v4.html` (contrato MOCKUP PRIMEIRO). Este documento descreve como portar para o app `flownc/`.

Estado atual relevante:
- `Edicao` (`flownc/ui/components/compositor_v4.py`) tem `tipo` em {"swap","ins"} e campo `programas: tuple[str,...]` (escopo). `CompositorV4` é um `QTabWidget` com 2 abas e um botão "+ Adicionar ao lote" compartilhado; `_montar_edicao()` cria a `Edicao` e `_emit_add()` emite para o lote.
- `LoteScreen` (`flownc/ui/screens/lote_screen.py`) renderiza cartões (`_EdicaoCard`), detecta conflito por origem e habilita o CTA "Conferir".
- `ProgramListV4` já tem `desmarcar_todos()` e `get_marcados()`.
- `lote_scan.py` aplica edições em cadeia por programa (texto puro). `publicacao_modal.py` grava conteúdo in-place atômico via `core/inplace_save.salvar_no_lugar` — **nunca renomeia arquivos**. `conferencia_modal.py` mostra os números reais.

## Goals / Non-Goals

**Goals:**
- Portar a aba "Renomear programa" fielmente ao mockup, com auto-incremento e auto-desmarcar.
- Renomear o arquivo no disco com segurança (validação, sem sobrescrever, duas fases).
- Integrar à varredura/conferência/publicação sem regressão nos tipos existentes.

**Non-Goals:**
- Não altera o conteúdo interno do programa (nada de mexer na linha `O0001` ou `%`).
- Não renomeia em massa por padrão/regex — é 1 por vez, com nome explícito.
- Sem desfazer/undo pós-publicação além do que o app já não oferece.

## Decisions

**1. Renomear como 3º `tipo` da `Edicao` (não uma entidade nova).** Reaproveita todo o fluxo existente (compositor → lote → cartão → conferência → publicação). `Edicao` ganha `tipo="rename"` e `novo_nome: str = ""`; `programas` carrega 1 caminho (o alvo). Alternativa descartada: estrutura paralela `Renomeacao` — duplicaria render de cartões, varredura e publicação.

**2. Escopo de 1 programa via seleção existente.** A aba de rename exige exatamente 1 programa marcado (usa `program_list.get_marcados()`); após adicionar, `LoteScreen` chama `program_list.desmarcar_todos()` (já existe) para limpar a seleção única. Alternativa descartada: um dropdown próprio de programas no compositor — divergiria do mockup e duplicaria estado.

**3. Auto-incremento com contador interno + derivação do nome.** O compositor mantém um contador iniciado em "Começar em Nº". O nome sugerido é `prefixo + contador`. Ao adicionar, se o nome usado terminar em dígitos, o próximo número deriva desse valor (prefixo+N → N+1); senão o contador apenas incrementa. Espelha `rnNextFrom` do mockup.

**4. Função de core dedicada `core/rename_file.py`.** Mantém a lógica de disco fora da UI e testável sem GUI, no mesmo espírito de `inplace_save.py`. Assinatura: `renomear_arquivo(origem: Path, novo_nome_base: str) -> ResultadoRename` (dataclass `ok`/`novo_path`/`mensagem`). Destino = `origem.parent / (novo_nome_base + origem.suffix)`. Usa `os.rename` (que falha se o destino existir no Windows = trava nativa contra sobrescrita), com checagem case-insensitive prévia. No-op quando destino == origem.

**5. Renomeação em duas fases na publicação.** Para suportar trocas circulares (`1↔2`), a publicação renomeia primeiro para nomes temporários únicos e depois para os finais. Ordem geral por programa: grava conteúdo (se houver edição de texto) na origem → renomeia o arquivo. Assim conteúdo e nome ficam consistentes.

**6. Varredura ignora rename no texto; tracking separado.** Em `lote_scan.py`, `tipo=="rename"` não aplica texto (`continue`). Adiciona contagem/lista de renomeações e detecção de duplicados/colisão para a Conferência. Conferência bloqueia publicação se houver nome repetido (decisão de produto: nomes não podem colidir).

## Risks / Trade-offs

- [Colisão com arquivo pré-existente no disco no momento da publicação] → `renomear_arquivo` recusa sobrescrever; a Conferência avisa antes; falha é exibida, nunca silenciada.
- [Programa com rename + edição de conteúdo no mesmo lote] → ordem definida: grava conteúdo na origem, depois renomeia; coberto por teste.
- [Case-insensitive no Windows (`A.nc` vs `a.nc`)] → comparação de colisão em minúsculas; renomear só-de-caixa tratado como no-op seguro quando aponta para o mesmo arquivo.
- [Divergência com o mockup] → portar 1:1 a lógica já validada (`rnConfirm`, `rnSync`, `renameConflicts`, duas fases do `finishPub`).

## Migration Plan

Sem migração de dados. Feature aditiva: tipos "swap"/"ins" inalterados. Rollback = reverter o change (a `Edicao` ganha campos com default, compatível com lotes existentes em memória).

## Open Questions

- Nenhuma bloqueante. Confirmado com o Mestre: muda nome do arquivo (não o conteúdo), formato personalizado (prefixo + início), 1 por vez com incremento e desmarcação.
