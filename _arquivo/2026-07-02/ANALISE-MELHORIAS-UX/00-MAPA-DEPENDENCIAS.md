# Análise de Melhorias UX — FlowNC — Mapa de Dependências e Sequência

> **⚠️ ORDEM DE EXECUÇÃO: ler `00-ORDEM-DE-EXECUCAO.md` PRIMEIRO.** O número do `ITEM-NN` é só etiqueta, não a ordem de fazer. A ordem correta começa pela fundação (ITEM-13 → 11 → 10).


> **Protocolo:** `docs/operacional/PROTOCOLO-DE-MELHORIAS.md` — **Fase 1 (Diagnóstico, somente leitura)**.
> **Entrada:** 13 melhorias (Área de Trabalho + Editor), formato EARS onde aplicável.
> **Saída:** 1 documento de análise por item (`ITEM-01`…`ITEM-13`) + este mapa.
> **Status:** aguardando autorização do Mestre para a **Fase 2 (Implementação)**.

## ✅ Decisões do Mestre (02/07/2026) — travadas para a Fase 2
1. **Item 04 (seleção):** clique na linha passa a **marcar/desmarcar** o programa; **o checkbox continua funcionando** (os dois selecionam). Editor abre só pelo ✎.
2. **Item 08 (editor):** adotar **CodeMirror 6** (gratuito, licença MIT, offline no EXE). Gravação segura do core intacta. Entra por último (P3), com testes.
3. **Item 13 (modelo):** lista única de **5 situações** — `pendente`, `aplicada`, `nao_encontrada`, `conflito`, `orfa` (detalhe e sinais visuais em `ITEM-13`). "Rascunho" descartado.

> **Status:** documentos de planejamento prontos e aprovados. **Implementação (Fase 2) NÃO iniciada** — aguarda ordem explícita do Mestre para começar (fundação primeiro: item 13).

## Como cada item foi ancorado
UI real = HTML `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` no QWebEngine; lógica = `flownc/ui/web_bridge.py` (ponte) + `flownc/core/`. Toda afirmação sobre o código atual está com `arquivo:linha` e marcada **CONFIRMADA** ou **HIPÓTESE**.

## Achado transversal (bom para a fundação)
A regressão temida pelo item 10/13 — `selecionado` guardado dentro do objeto Programa — **já não existe** no app: a seleção vive separada em `selectedProgramIds` (`flownc/ui/web_bridge.py:78,228-237`) e as edições vivem em `self._edits` (`web_bridge.py:144`). **CONFIRMADA.** A fundação de dados está mais perto do alvo do que a spec assume; o trabalho de P0 é sobretudo **formalizar/testar/documentar** e alinhar o modelo de `Alteracao` (status/execução) do item 13.

## Mapa de dependências

```
FUNDAÇÃO (dados/estado) ─────────────► INTERFACE (sintomas) ────────► EDITOR
  10  acúmulo por programa                1  chips (componente)          8  editor livre
  11  4 dimensões de estado               3  chip × aviso                9  reverter
  13  modelo de dados                     5  execução concluída
        │                                 6  reset seleção + undo
        │                                     │
        └──────── habilita ───────────────────┤
                                          2  overflow +N
                                          4  seleção da lista
                                          7  reposicionar "Limpar"
                                          12 ordem dos indicadores na linha
```

- **10, 11, 13** são fundação: definem `Alteracao.status`, `ResultadoExecucao`, e a fronteira seleção↔domínio. Tudo abaixo lê esses estados.
- **1, 3, 5, 6** dependem do modelo (status do chip, execução parcial, undo em lote).
- **2, 4, 7, 12** são refino de layout/interação sobre os chips já definidos.
- **8, 9** são componente isolado (Editor 2D); dependem pouco do resto, mas 9 precisa do snapshot de abertura definido em 8.

## Sequência global de desenvolvimento (ordem de escrita)

| Fase | Ordem | Itens | Porquê |
|------|-------|-------|--------|
| P0 | 1–3 | **13 → 11 → 10** | Modelo de dados primeiro; depois formalizar as 4 dimensões; depois travar acúmulo com testes de regressão |
| P1 | 4–7 | **1 → 3 → 5 → 6** | Componente chip → estados de falha → estados de execução → reset+undo |
| P2 | 8–11 | **12 → 2 → 4 → 7** | Ordem na linha → overflow → seleção → reposicionar Limpar |
| P3 | 12–13 | **8 → 9** | Editor livre (maior esforço) → Reverter (depende do snapshot do 8) |

## Fluxo de implementação por item (Fase 2, quando autorizada)
Para cada item com componente visual: **Design System (`03`/`04`) → Contrato Visual (`01`) → Bridge (`web_bridge.py`) → Core (`flownc/core/`) → JS/HTML do app**. Regra inegociável: DS ↔ painel são espelhos; nada de "port aproximado".

## Índice dos documentos
- `ITEM-01-chips-alteracao.md`
- `ITEM-02-overflow-controlado.md`
- `ITEM-03-chip-vs-aviso.md`
- `ITEM-04-selecao-lista.md`
- `ITEM-05-execucao-concluida.md`
- `ITEM-06-reset-selecao-undo.md`
- `ITEM-07-reposicionar-limpar.md`
- `ITEM-08-editor-livre.md`
- `ITEM-09-reverter.md`
- `ITEM-10-acumulo-por-programa.md`
- `ITEM-11-separacao-estados.md`
- `ITEM-12-ordem-indicadores-linha.md`
- `ITEM-13-modelo-dados.md`
