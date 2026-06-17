# I6 — Salvar histórico ao fechar o app

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** D — Funcionalidades Novas
**Referência no PLAN.md:** C6 · `persistir-historico`
**Change OpenSpec:** não criada ainda

---

## O que é

Hoje a tela de Histórico mostra as operações feitas na sessão atual, mas tudo some quando o app é fechado. Vai passar a salvar o histórico em um arquivo no computador para que fique disponível na próxima vez que abrir o app.

## Observação importante

Esta é a **única implementação que não precisa de mockup** — não muda nada visual, só o comportamento de salvar/carregar os dados.

## O que vai mudar no app

- Histórico salvo em arquivo JSON no computador ao fechar
- Histórico carregado automaticamente ao abrir o app
- Tela Histórico mostra registros de sessões anteriores

## O que NÃO muda aqui

O visual da tela Histórico permanece igual.

## Quando está pronto

Fazer uma operação no Lote, fechar o app, abrir de novo e a operação ainda aparecer no Histórico.

## Referências

- PLAN.md: seção C.2, linha C6
- Código atual: `flownc/ui/main_window.py` (linha ~53, `_historico_entries`)
