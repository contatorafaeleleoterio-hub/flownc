# ITEM 08 — Seletor de comando (controle/linguagem da máquina)

**Status:** pendente · **Tipo:** backend + UI · **Prioridade:** 8 · **Depende de:** ITEM 07

## Objetivo
Um lugar no painel para **selecionar e alterar o comando** (controle/linguagem) ativo: **Fanuc, Siemens, Haas, Mazak**… O comando define **quais códigos existem, as regras de inserção e o significado de cada código** — o mesmo código pode ter função diferente entre comandos. Trocar o comando troca toda a identificação dos códigos.

## Entendimento (Mestre, 2026-06-29)
Cada máquina roda um comando; o painel oferece os códigos/regras **daquele** comando. Hoje pode haver ambiguidade (um código com duas funções) sem como especificar. Solução: **selecionar o comando** → cada código passa a ter a identificação daquele comando. Amarrar ao **perfil de máquina** (ITEM 07): cada máquina guarda seu comando + sua biblioteca/regras.

## Onde olhar
- Contrato `01`: já existe um menu visual (~linha 2994) — "Fanuc" ativo, "Haas/Siemens/Mazak — Em breve". Tornar **real**.
- Backend: estender `machine_store`/perfil com o campo "comando"; biblioteca/regras por comando.
- Decidir o modelo de dados de regras por comando (escopo pode ser grande — só Fanuc real no início, demais "Em breve" mas estrutura pronta).

## Escopo / tarefas
- [ ] DS: seletor de comando (estados ativo/em breve).
- [ ] Modelo de dados: comando por máquina + biblioteca/regras associadas.
- [ ] Contrato + bridge: trocar comando recarrega biblioteca/regras.
- [ ] Teste.

## Atenção
Escopo potencialmente grande (regras por dialeto). **Faseamento:** primeiro o seletor + Fanuc real ligado ao perfil; demais comandos entram depois. Confirmar recorte com o Mestre.
