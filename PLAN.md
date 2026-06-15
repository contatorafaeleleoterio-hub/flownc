# PLAN — Finalização do FlowNC (lançamento)

status: pronto para execução

> **Contexto completo:** `docs/CONTEXTO-FLOWNC.md` (fonte de verdade única). Contrato visual: `mockups/painel_final_aprovado.html`. Estado entre sessões: `HANDOFF.md`.
>
> **Histórico:** Fase 1 (protótipo v4) e Fase 2 (porte visual ao app) **concluídas** — o app já é funcional (4 telas, Conferir→Publicar real). O detalhe daquelas fases está nas changes OpenSpec **arquivadas**. Este plano cobre a **finalização** para lançar.

## Regra de ouro
Nenhuma UI no app sem estar antes no mockup aprovado (`painel_final_aprovado.html`). Divergência mockup↔app = dívida a quitar. Verificação sempre no venv `flownc/.venv` (PySide6 6.11.1): pytest + mypy + ruff verdes, zero regressões.

## Fase 0 — Continuidade ✅ (feita nesta sessão)
- Plano salvo em `PLAN.md`; contexto consolidado em `docs/CONTEXTO-FLOWNC.md`; protocolos de início/fim de sessão no `CLAUDE.md`; `HANDOFF.md` apontando o próximo passo.

## Fase 1 — Renomear programa ✅ (concluída e aprovada — 2026-06-15)
Implementada via `/opsx:apply` (change `renomear-programa-lote` **arquivada**, 20/20 tasks):
- Core novo `flownc/core/rename_file.py` (renomeação segura no disco; duas fases p/ troca circular; tudo-ou-nada) + testes.
- `Edicao` ganha `tipo="rename"` + `novo_nome` (`compositor_v4.py`); 3ª aba (auto-incremento, auto-desmarcar, validação 1-marcado).
- `lote_screen.py` (desmarcar após adicionar; cartão de rename), `lote_scan.py` (rename não mexe no texto + tracking/conflito), `conferencia_modal.py` (resumo + trava de nome repetido), `publicacao_modal.py` (renomeação em 2 fases + contagem; Histórico com renomeações).
- Extra aprovado: botão "+ Adicionar programa" em azul da marca (#2563EB); correção do fundo do Editor. 203 testes verdes.

## Fase 2 — Padronizar cartões e ações (nova change `padronizar-cartoes-e-acoes`)
Portar do mockup para o app:
- Componente único de botão de ação (ícone+texto) **Editar / Duplicar / Excluir** + QSS — reusado em cartões, lista de Programas e biblioteca.
- `_EdicaoCard`: resumo read-only nos 3 tipos; fim da edição inline do swap; escopo sempre visível; feedback "editando" (banner + destaque + "Atualizar").
- `ProgramListV4`: "Abrir"→"Editar", **remover o "Excluir"**, colunas estilo Explorer.
- `codigos_screen.py`: remover com 🗑 "Excluir" padrão. Histórico: contar renomeações.

## Fase 3 — Logo e identidade (nova change `sincronizar-logo-identidade`)
- Símbolo de rail alinhado à logo nova em `ui/icons.py` (usado por `rail.py`).
- Mockup: logo real no topo + símbolo no rail + refletir o banner de alteração externa do Editor.
- Conferir/regerar assets (`tools/gera_logo_assets.py`); `FlowNC.spec` já aponta o `.ico`.

## Fase 4 — Verificação
- pytest + mypy + ruff verdes (venv). Smoke manual: lote misto (troca+bloco+rename), Conferir, Publicar em pasta de teste; logo no topo/rail/janela; banner de alteração externa.

## Fase 5 (ÚLTIMA) — Atualização geral de TODA a documentação
**Só após Fases 1–4 concluídas e verificadas.** Refletir o estado final em todos os docs vivos e trocar referências `painel-final.v4.html` → `painel_final_aprovado.html`.

> **Adiantamento parcial (2026-06-15):** os docs técnicos/produto já foram sincronizados ao estado pós-Fase 1 (sem backup, 3 abas, renomear, novo path do mockup): `GUIA-DE-USO`, `README`, `CONTEXTO-IA`, `DECISOES`, `PRD`, `PRODUTO`, `CHANGELOG`, `PALETA`, `flownc-estado`, `docs/README`, `PLAN`. **Pendente:** revisão final após Fases 2–4 e decisão comercial em `MONETIZACAO`/`PAGINA-DE-VENDAS` (ainda citam backup/restaurar).
- **Raiz:** `CLAUDE.md`, `PLAN.md`, `HANDOFF.md`, `README.md`, `GUIA-DE-USO.md`, `MEMORY.md`.
- **docs/ produto:** `CONTEXTO-FLOWNC.md`, `CONTEXTO-IA.md`, `PRD.md`, `PRODUTO.md`, `DECISOES.md`, `CHANGELOG.md`, `README.md`.
- **docs/ visual:** `RESPONSIVIDADE.md`, `PALETA_PRECISAO_LARANJA.md`.
- **docs/ marketing (revisar, mexer só se citar UI):** `MONETIZACAO.md`, `PAGINA-DE-VENDAS.md`, `BENCHMARK-MERCADO.md`, `UTILITARIOS-CNC.md`, `UTILITARIOS-CNC-DETALHADO.md`, `PLANO-LANDING-PAGE.md`. `Manual_Programacao_Fanuc_CNC.md` = referência, sem mudança.
- **OpenSpec:** arquivar as changes concluídas (`/opsx:archive`) e atualizar specs vivas afetadas.
- **Não** mexer em changes arquivadas nem em `_descarte/`.
- **Fecho:** busca confirmando que não restou referência ao nome antigo do mockup.

## Ordem
Fase 1 → 2 → 3 (cada uma é uma change OpenSpec própria, "uma por vez") → 4 (verificação) → 5 (docs + arquivamento).
