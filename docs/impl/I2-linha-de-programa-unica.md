# I2 — Linha de programa mais completa

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** B — Tela de Lote
**Referência no PLAN.md:** C4 · `linha-de-programa-unica`
**Change OpenSpec:** não criada ainda

---

## O que é

Hoje cada arquivo na lista mostra só o nome. Vai passar a mostrar nome + data de modificação + tamanho + botão de remover, tudo padronizado. Esse componente vai ser o mesmo em todos os lugares onde uma lista de arquivos aparece (tela de Lote, acordeão dentro de edições, futura tela Verificar).

## O que vai mudar no app

- Linha de arquivo: nome + data modificado + tamanho do arquivo + botão lixeira
- Divisória fina entre linhas
- Mesmo visual em todos os lugares que listam arquivos

## O que NÃO muda aqui

A lógica de como os arquivos são abertos ou processados.

## Quando está pronto

Abrir a tela de Lote e ver as 3 informações (data, tamanho, lixeira) em todas as listas de arquivo do app.

## Referências

- PLAN.md: seção C.2, linha C4
- Código atual: `flownc/ui/components/program_list_v4.py`
