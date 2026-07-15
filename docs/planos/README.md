# Planos — organizador da fila de execução

Esta pasta é o **organizador único dos planos de execução** do FlowNC. Serve pra resolver o problema de "criei vários planos e acumularam sem ordem".

## As três peças

| Peça | O que é |
|---|---|
| **`FILA.md`** | O índice. Lista **numerada** = ordem de prioridade. É a **fonte da verdade** da ordem. Só isso decide o que vem primeiro. |
| **`fila/`** | Um arquivo por plano **aprovado e aguardando** execução. Só entra aqui plano aprovado pelo Mestre. |
| **`executados/`** | Planos **já implementados**. O plano é movido pra cá quando termina (nunca apagado). |

## Regras (como a pasta funciona)

1. **Prioridade mora no `FILA.md`, e é permanente.** A posição na lista numerada = a prioridade. O número 1 é o próximo a executar. Não se repriorizando toda sessão — a ordem fica gravada e vale até o Mestre mandar mudar.

2. **Cada item da fila tem um status:**
   - 🟢 **pronto** — pode começar já.
   - ⏸️ **bloqueado** — esperando uma decisão do Mestre (o motivo vem escrito na linha).
   - ▶️ **em execução** — já começou (etapas parciais feitas).

3. **Início de sessão:** o agente lê **só o `FILA.md`**, pega o item 1 que esteja 🟢 e continua dele. Não varre a pasta inteira, não pergunta a ordem de novo.

4. **Quando entra um plano NOVO na fila:** o agente mostra a lista atual ao Mestre e pergunta **onde o novo encaixa** (só nessa hora se pergunta prioridade). Grava a nova posição no `FILA.md`.

5. **Repriorizar a pedido:** se o Mestre disser "quero reordenar", o agente mostra os itens numerados e pergunta a nova ordem dos que o Mestre quiser mexer. Grava.

6. **Ao concluir um plano:** riscar no `FILA.md` (~~riscado~~, nunca remover), mover o arquivo de `fila/` para `executados/`, e renumerar a fila subindo os que ficaram.

## O que NÃO entra aqui

- Plano ainda em rascunho/refino (fica em `docs/PLANEJAMENTO/` até ser aprovado).
- Protocolos reutilizáveis (moram em `central_rafael/protocolos/`).
- Contratos canônicos (`docs/_canonico/`).

## Relação com o `PLAN.md` da raiz

O `PLAN.md` continua sendo o "onde estamos" macro do projeto. A **fila detalhada de planos** passa a viver aqui (`FILA.md`), e o `PLAN.md` só aponta pra cá. Assim o `PLAN.md` para de inchar.
