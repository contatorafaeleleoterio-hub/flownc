# ITEM 06 — Acesso rápido a modelos salvos + botão salvar acende

**Status:** pendente · **Tipo:** UI/UX · **Prioridade:** 6 · **Depende de:** —

## Objetivo
No conjunto de controles dos campos "código raiz" / "código a substituir" (onde já há a seta que abre a gaveta de códigos):
1. **Acesso rápido a modelos salvos (setups):** botão (ícone **marcador/estrela**) ao lado da seta → **popover** listando os setups salvos; clicar preenche os campos.
2. **Botão salvar acende:** quando houver texto digitado num campo, o botão de salvar **muda para a cor de ação (laranja)** sinalizando "dá pra salvar isto".
3. Manter os botões de salvar já existentes.

## Decisão de UX (fechada — ver `00 §C`)
Salvar e "abrir modelos" são **botões separados**: disquete = salvar (acende com conteúdo); marcador = abrir modelos (popover). Não juntar os dois no mesmo ícone.

## Onde olhar
- Contrato `01`: combos de código (`renderComboList` ~1883; `savedModels`/select de modelos ~1911). Hoje há um `<select> "Modelos salvos…"` — avaliar trocar por popover (melhor prática) ou manter ambos.
- DS: definir o botão "modelos" (marcador), o popover e o estado "acende" do salvar.

## Escopo / tarefas
- [ ] DS: botão modelos + popover + estado dirty do salvar.
- [ ] Contrato: botão ao lado da seta + popover + lógica "acende quando há texto".
- [ ] Persistência dos modelos (verificar `savedModels` x bridge/`library.json` por máquina).
- [ ] Fidelidade + teste.

## Critério de conclusão
Popover lista setups e preenche campos ao clicar; botão salvar acende laranja só com conteúdo; botões antigos preservados.
