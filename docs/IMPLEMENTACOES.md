# IMPLEMENTAÇÕES — FlowNC

**Versão: 1.2.0** · Última atualização: 2026-06-17

> Índice central de todas as implementações pendentes. Cada item tem seu próprio documento em `docs/impl/`.
>
> **Regra de versionamento (obrigatória):** a cada mudança neste índice (novo grupo/item, troca de status), suba a **Versão** (MAJOR.MINOR.PATCH — ver `docs/GUIA-INTERACOES.md` §"Regra de versionamento"), atualize a data e registre no histórico abaixo.

### Histórico de versões
| Versão | Data | Mudança |
|--------|------|---------|
| 1.2.0 | 2026-06-17 | Novo item I10 (favicon a partir do elemento da logo — deixar para o final) + status ⏸️. |
| 1.1.0 | 2026-06-17 | Adotada regra de versionamento; novo GRUPO A — I9 Reestruturar o menu lateral. |
| 1.0.0 | 2026-06-17 | Índice inicial (I0–I8). |

---

## PRÉ-REQUISITO (bloqueador de tudo)

| # | Documento | Status |
|---|-----------|--------|
| 0 | [Redesenhar as telas no protótipo visual](impl/I0-mockup-redesign-lote.md) | ⏳ Aguarda execução |

---

## GRUPO A — Estrutura e Navegação

| # | Documento | Status |
|---|-----------|--------|
| 9 | [Reestruturar o menu lateral (seções + telas novas)](impl/I9-reestruturar-menu-lateral.md) | 🔒 Aguarda GATE |

---

## GRUPO B — Tela de Lote

| # | Documento | Status |
|---|-----------|--------|
| 1 | [Limpar botão desnecessário do Lote](impl/I1-limpeza-rodape-lote.md) | 🔒 Aguarda GATE |
| 2 | [Linha de programa mais completa](impl/I2-linha-de-programa-unica.md) | 🔒 Aguarda GATE |

---

## GRUPO C — Biblioteca de Códigos

| # | Documento | Status |
|---|-----------|--------|
| 3 | [Organizar biblioteca em duas seções + botão editar](impl/I3-biblioteca-codigos-e-blocos.md) | 🔒 Aguarda GATE |
| 4 | [Salvar vários tipos de alteração na configuração](impl/I4-config-edicao-multitipo.md) | 🔒 Aguarda GATE |

---

## GRUPO D — Funcionalidades Novas

| # | Documento | Status |
|---|-----------|--------|
| 5 | [Nova tela: Verificar](impl/I5-tela-verificacao.md) | 🔒 Aguarda GATE |
| 6 | [Salvar histórico ao fechar o app](impl/I6-persistir-historico.md) | 🔒 Aguarda GATE |

---

## GRUPO E — Editor e Acabamento

| # | Documento | Status |
|---|-----------|--------|
| 7 | [Reformular barra de busca e substituição](impl/I7-editor-busca-substituir.md) | 🔒 Aguarda GATE |
| 8 | [Varredura visual geral do app](impl/I8-conformidade-visual.md) | 🔒 Aguarda GATE |
| 10 | [Favicon/ícone do app a partir do elemento da logo](impl/I10-favicon-elemento-logo.md) | ⏸️ Deixar para o final |

---

## Legenda de status
- ⏳ Aguarda execução — change OpenSpec criada, pronta para `/opsx:apply`
- 🔒 Aguarda GATE — planejada no PLAN.md, sem OpenSpec criada ainda; só começa após o Mestre aprovar o mockup (I0)
- ⏸️ Deixar para o final — acabamento; só após o núcleo funcional/visual estar pronto
- ✅ Concluída — arquivada em `openspec/changes/archive/`
