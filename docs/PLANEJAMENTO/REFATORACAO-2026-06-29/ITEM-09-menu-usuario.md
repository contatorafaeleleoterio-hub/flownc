# ITEM 09 — Menu do usuário (estado neutro)

**Status:** pendente · **Tipo:** UI · **Prioridade:** 9 (independente, rápido) · **Depende de:** —

## Objetivo
Remover o nome fixo **"Rafael"** do menu (lateral/superior) e colocar um **estado neutro** de usuário não autenticado, preparando para login futuro com a conta do operador.

## Decisão de UX (melhor prática)
Estado pré-login: avatar genérico + rótulo neutro (ex.: "Entrar" ou "Convidado"/"Usuário"). Definir no DS. Não inventar dados; só placeholder claro de "ainda não autenticado".

## Onde olhar
- Contrato `01`: rodapé/cabeçalho do menu lateral (`.sbnav`) onde aparece "Rafael" e a linha de direitos. Localizar a string e o bloco do usuário.
- DS: componente "usuário" (estado deslogado).

## Escopo / tarefas
- [ ] DS: estado de usuário deslogado.
- [ ] Contrato: substituir "Rafael" pelo estado neutro.
- [ ] Conferir fidelidade.

## Critério de conclusão
Menu não mostra "Rafael"; mostra estado neutro coerente com o DS; pronto para futuro login.
