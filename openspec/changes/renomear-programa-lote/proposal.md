## Why

O operador recebe vários programas CNC com números bagunçados (`1234.nc`, `5678.nc`, `99.nc`) e precisa renomeá-los em sequência (`1`, `2`, `3`…). Hoje o FlowNC só troca código e insere bloco — ambos operam em vários programas de uma vez; renomear é o oposto (1 programa → 1 nome único) e não existe no app. O design já foi aprovado no mockup `mockups/painel-final.v4.html` (contrato MOCKUP PRIMEIRO) e agora precisa ser portado para o app.

## What Changes

- Novo **3º tipo de edição "✎ Renomear programa"** no compositor da tela Lote, ao lado de "Inserir bloco".
- Dinâmica **1 programa por vez**: escolhe 1 programa marcado → confirma o novo nome → "+ Adicionar ao lote" → o número **incrementa sozinho** e o programa **sai da seleção** → repete. O operador pode digitar qualquer nome.
- Formato **personalizado**: prefixo (texto livre, opcional) + número inicial configurável.
- Renomeia o **nome do arquivo no disco** (extensão original preservada); o conteúdo interno não é tocado.
- **Trava de nome repetido**: dois cartões com o mesmo nome final = conflito (âmbar) e **bloqueiam a publicação**; colisão com arquivo já existente no disco também bloqueia.
- Conferência exibe um **resumo das renomeações** (`de → para`); Publicação executa a renomeação real de forma segura.
- **Nova operação de core**: renomear arquivo no disco com segurança (hoje o core só reescreve conteúdo in-place, nunca renomeou) — em duas fases (temp → final) para suportar trocas circulares.

## Capabilities

### New Capabilities
- `renomear-programa-lote`: renomeação de programas como tipo de edição do lote — compositor (aba dedicada, auto-incremento, auto-desmarcar, formato personalizado), modelo de dados da edição, função de core para renomear arquivo no disco com segurança, e integração na varredura/conferência/publicação (resumo, detecção de conflito e gravação real).

### Modified Capabilities
<!-- Nenhuma: segue o padrão do projeto (inserir-bloco é capability própria, não modifica compositor-v4-abas). -->

## Impact

- **Core (novo):** `flownc/core/rename_file.py` — função de renomeação segura (valida nome, preserva extensão, não sobrescreve, duas fases).
- **Modelo:** `Edicao` em `flownc/ui/components/compositor_v4.py` ganha `tipo="rename"` + campo `novo_nome`.
- **UI:** `compositor_v4.py` (3ª aba + lógica), `screens/lote_screen.py` (auto-desmarcar, cartão de rename, conflito), `lote_scan.py` (rename ignorado no texto + tracking/conflito).
- **Modais:** `modals/conferencia_modal.py` (resumo de renomeações + trava de conflito), `modals/publicacao_modal.py` (passo de renomeação em duas fases).
- **Testes:** novos em `flownc/tests/` (core de rename, scan, compositor, smoke). Manter pytest/mypy/ruff verdes — zero regressões.
- Sem mudanças de dependências.
