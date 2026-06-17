# I1 — Limpar botão desnecessário do Lote

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** B — Tela de Lote
**Referência no PLAN.md:** C1 · `limpeza-rodape-lote`
**Change OpenSpec:** não criada ainda

---

## O que é

Remover um botão que existe hoje na tela de Lote mas que não deveria existir: "Aplicar aos marcados". Além disso, quando uma edição foi criada mas não tem nenhum programa atribuído a ela (situação de erro), o app vai mostrar um aviso claro com 2 botões de ação direto na tela — hoje esse aviso não existe.

## O que vai mudar no app

- Botão "Aplicar aos marcados" removido da tela de Lote
- Quando uma edição estiver sem programas: aparece aviso em amarelo com 2 opções — "Atribuir marcados" ou "Remover alteração"
- O botão "Executar" fica bloqueado enquanto houver edição sem programa

## O que NÃO muda aqui

Nenhuma outra tela. Só a tela de Lote.

## Quando está pronto

O botão sumiu. O aviso amarelo aparece na situação certa. O botão Executar fica bloqueado quando deve.

## Referências

- PLAN.md: seção C.2, linha C1
- Código atual: `flownc/ui/screens/lote_screen.py` (linha ~426)
