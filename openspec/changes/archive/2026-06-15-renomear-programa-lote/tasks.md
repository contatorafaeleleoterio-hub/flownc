## 1. Core — renomeação segura de arquivo

- [x] 1.1 Criar `flownc/core/rename_file.py` com dataclass `ResultadoRename` (`ok: bool`, `novo_path: Path | None`, `mensagem: str`)
- [x] 1.2 Implementar `renomear_arquivo(origem: Path, novo_nome_base: str) -> ResultadoRename`: destino = `origem.parent / (novo_nome_base + origem.suffix)`; validar nome (não vazio, sem `\ / : * ? " < > |`); no-op ok se destino == origem; recusar destino existente (case-insensitive Windows); `os.rename`; nunca silenciar falha
- [x] 1.3 Implementar helper de renomeação em duas fases para uma lista de `(origem, novo_nome_base)` (temp único → final), suportando troca circular
- [x] 1.4 Testes `flownc/tests/test_rename_file.py`: extensão preservada, colisão bloqueada, nome inválido, no-op mesmo nome, troca circular em duas fases

## 2. Modelo de dados

- [x] 2.1 Em `flownc/ui/components/compositor_v4.py`, estender `Edicao`: aceitar `tipo="rename"` e adicionar campo `novo_nome: str = ""` (manter dataclass frozen/hashável; `duplicada()` inalterada)

## 3. Compositor — aba "Renomear programa"

- [x] 3.1 Adicionar 3ª aba "✎ Renomear programa" no `QTabWidget` do `CompositorV4` com: campo Prefixo, campo "Começar em Nº" (spin/int), exibição do programa selecionado e campo "Novo nome do arquivo" com extensão exibida
- [x] 3.2 Implementar contador interno + nome sugerido `prefixo + número`; sincronizar ao trocar de seleção, prefixo, número inicial e aba (espelhar `rnSync`/`rnReset` do mockup)
- [x] 3.3 `_montar_edicao()`/`_emit_add()` para rename: criar `Edicao(tipo="rename", novo_nome=…, programas=(path,))`; ao adicionar, incrementar o número (derivando do nome usado quando terminar em dígitos) e sinalizar a tela para desmarcar
- [x] 3.4 `_refresh_add()`: habilitar o botão só com exatamente 1 programa marcado + nome válido; validar caracteres inválidos com aviso
- [x] 3.5 `carregar_edicao()` para rename (✎ do cartão): reabrir a aba, remarcar o programa e carregar o nome

## 4. Tela Lote — cartão, desmarcar e conflito

- [x] 4.1 Em `flownc/ui/screens/lote_screen.py`, após adicionar rename, chamar `program_list.desmarcar_todos()`
- [x] 4.2 `_EdicaoCard`: renderizar `tipo="rename"` como "atual → novo.ext" com ✎ editar e ✕ excluir; sem duplicar e sem seletor de escopo
- [x] 4.3 Detecção de conflito de nomes finais repetidos (case-insensitive): aviso âmbar no cartão + chip de estado do lote

## 5. Varredura / Conferência / Publicação

- [x] 5.1 `flownc/ui/lote_scan.py`: `tipo=="rename"` não aplica texto (pular em `aplicar_edicoes`/`scan_lote`); adicionar tracking de renomeações `(atual, novo)`, contagem e detecção de duplicado/colisão com disco
- [x] 5.2 `flownc/ui/modals/conferencia_modal.py`: exibir resumo "N programas serão renomeados" + lista `de → para`; bloquear publicação quando houver nome repetido
- [x] 5.3 `flownc/ui/modals/publicacao_modal.py`: passo de renomeação em duas fases via `core.rename_file` após a gravação de conteúdo; contar renomeações no resumo e no Histórico
- [x] 5.4 Testes `flownc/tests/test_lote_scan.py`: rename ignorado no texto; tracking, duplicado e colisão

## 6. Verificação final

- [x] 6.1 Testes do compositor (montar rename, auto-incremento, validação de 1 marcado) e smoke do app com 3 abas
- [x] 6.2 `pytest`, `mypy` e `ruff` verdes no venv `flownc/.venv` (PySide6 6.11.1) — zero regressões
- [x] 6.3 Smoke manual: lote misto (troca + rename), Conferir (renomeações + colisão), Publicar em pasta de teste e confirmar arquivos renomeados com conteúdo intacto — *aprovado pelo Mestre na GUI*
