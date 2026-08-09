# I5 — Nova tela: Verificar

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** D — Funcionalidades Novas
**Referência no PLAN.md:** C5 · `tela-verificacao`
**Change OpenSpec:** não criada ainda

---

## O que é

Uma nova 5ª tela no menu lateral do app chamada "Verificar". O operador seleciona quais códigos quer checar (ex: M09, G28) e o app varre os arquivos marcados no Lote e mostra um relatório: quais arquivos têm o código, quais não têm, e quantas vezes aparece em cada um.

## O que vai mudar no app

- 5ª opção "Verificar" aparece no menu lateral
- Tela com campo para escolher os códigos a checar (chips/etiquetas)
- Relatório em tabela: código × arquivo (presente / ausente / quantidade)
- A lógica de varredura já existe no app — só falta a tela que a usa

## O que NÃO muda aqui

A spec do menu (`rail-navegacao-4-telas`) vai ser atualizada para refletir as 5 telas.

## Quando está pronto

Abrir a tela Verificar, digitar "M09", clicar em verificar e ver o relatório aparecer com os arquivos que têm e não têm esse código.

## Referências

- PLAN.md: seção C.2, linha C5
- Lógica já pronta: `flownc/core/verifier.py`, `flownc/core/scan.py`
