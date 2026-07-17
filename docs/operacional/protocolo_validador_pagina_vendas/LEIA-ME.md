# LEIA-ME — Validador de Página de Vendas

Esta pasta é **autocontida**: tudo que o validador precisa mora aqui. Comece por este
arquivo, depois vá para o `PROTOCOLO.md`.

---

## Índice da pasta

| Arquivo | O que é | Quando abrir |
|---|---|---|
| `LEIA-ME.md` | Este guia — índice + passo a passo | Sempre, para se situar |
| `PROTOCOLO.md` | O validador: checklist pontuável (0–100), pesos, régua, relatório | Ao rodar uma validação |
| `REFERENCIAS-PAGINAS-VALIDADAS.md` | Lista viva de páginas de alta conversão (o balizador) | Ao calibrar os indicadores |
| `historico/` | Um relatório por rodada de validação (controle de regressão) | Ao comparar notas entre versões |

---

## O que este validador faz (em 1 frase)

Dá uma **nota de controle (0–100)** para a página de vendas do FlowNC, seguindo um
checklist de critérios de conversão validados — para saber, com número, se a página
está no padrão das páginas vencedoras e o que falta corrigir.

---

## Passo a passo — rodar uma validação

1. **Abrir a página-alvo** (padrão: `docs/site/index.html`; ou a URL/arquivo que o Mestre indicar).
2. **Abrir o `PROTOCOLO.md`** e percorrer o checklist da seção 3, item por item (A1…H3),
   marcando a pontuação de cada um (binário / parcial / qualitativo 🔎). Avaliar **desktop e mobile**.
3. **Calcular o score** (seção 4 do protocolo): bruto, por categoria e o final ponderado.
4. **Escrever o relatório** no template da seção 5: nota + só o que falhou, em linguagem simples.
5. **Salvar o relatório** em `historico/` com nome `AAAA-MM-DD-validacao.md`.
6. **Reportar ao Mestre** a nota e os itens reprovados. **Não corrigir a página** —
   validar e corrigir são etapas separadas, com aprovação do Mestre entre elas.

## Passo a passo — alimentar a lista de referências (contínuo)

1. Sempre que encontrar uma página de vendas comprovadamente boa, adicionar uma linha
   em `REFERENCIAS-PAGINAS-VALIDADAS.md` (link + tráfego + conversão + fonte).
2. Não incluir página sem evidência de conversão — cortar em vez de especular.

## Passo a passo — calibrar / revisar os indicadores (periódico)

Disparar quando a lista ganhar **+10 links** desde a última calibração **ou** a cada
**90 dias** (o que vier primeiro — ver seção 7 do protocolo). Ao revisar:
1. Recalcular as faixas (mediana + percentil 10–90) com a lista atual.
2. Substituir os limiares fixos do checklist pelas faixas reais; ajustar pontos/pesos se um padrão mudou.
3. **Subir a versão** do checklist no topo do `PROTOCOLO.md` e registrar abaixo (log de calibrações).

---

## Log de calibrações

| Data | Versão | Nº de páginas na amostra | O que mudou |
|---|---|---|---|
| 2026-07-17 | v1 | 0 (heurístico) | Criação do validador com limiares por boa prática. Aguarda a 1ª lista. |

---

## Primeira rodada (checklist de preparação)

- [x] Pasta criada e protocolo movido para dentro
- [x] `LEIA-ME.md`, `PROTOCOLO.md`, `REFERENCIAS-PAGINAS-VALIDADAS.md` no lugar
- [ ] Lista de referências preenchida com a saída da pesquisa Deep Research (≥ 30 páginas)
- [ ] 1ª calibração → checklist v2
- [ ] 1ª validação da LP v4 do FlowNC → relatório em `historico/`
