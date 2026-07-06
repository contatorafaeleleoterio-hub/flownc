> **DECIDIDO (entrevista 06/07)** — especificação vigente e tarefa correspondente em `02-BACKLOG-REFINADO.md`. Este PEND é o registro do achado da auditoria, não a spec.

# PEND-02 — Layout/formato da lista inadequado — reverter ao comportamento anterior

**Severidade:** 🔴 · **Origem:** blocos B1–B4 do plano UX Explorer · **Status:** pendente de decisão + correção

## O que o Mestre reportou (06/07)
O layout e o formato da lista de programas ficaram inadequados e não atendem ao design esperado. **A lista deve retornar ao comportamento anterior.**

## Estado verificado
A grade atual do explorer (contrato `01`, linhas 475/484) é:
`checkbox (28px) · Programa (150px) · Editar (36px) · Avisos (44px) · chips (1fr) · Modificado (116px) · Tamanho (76px) · Excluir (36px)`
— resultado das etapas B2 (avisos em coluna própria), B3 (Editar/Excluir reposicionados) e B4 (overflow de chips), commits `3be7b7f`, `8d301e1`, `89b7eeb`.

## Ponto a fechar com o Mestre ANTES de codar
"Comportamento anterior" precisa de referência exata. Opções:
- **(a)** reverter a grade para o estado pré-bloco B (commit anterior a `3e64f7c`, ~03/07);
- **(b)** manter a estrutura B2/B3 e corrigir só medidas/estética (combinar com PEND-01).
Recomendação: o Mestre aponta um print/commit de referência do layout desejado; a reversão é feita **no contrato primeiro** (regra MOCKUP PRIMEIRO), depois no app.

## Arquivos
`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (CSS ~470-500 + render `renderFiles` ~3324-3361) · DS `03/04` (anatomia da linha catalogada em A1a — atualizar junto).

## Critério de conclusão
Lista idêntica à referência aprovada pelo Mestre, DS e contrato re-sincronizados, protocolo de revisão visual aprovado.
