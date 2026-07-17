# LEIA-ME — Validador de Página de Vendas

Esta pasta é **autocontida**: tudo que o validador precisa mora aqui. Comece por este
arquivo, depois vá para o `PROTOCOLO.md`.

---

## Índice da pasta

| Arquivo | O que é | Quando abrir |
|---|---|---|
| `LEIA-ME.md` | Este guia — índice + passo a passo | Sempre, para se situar |
| `PROTOCOLO.md` | O validador: estrutura de coleta (4 categorias fixas) + checklist pontuável (0–100), pesos, régua, documento da rodada | Ao rodar uma validação |
| `REFERENCIAS-PAGINAS-VALIDADAS.md` | Lista viva de páginas de alta conversão (o balizador) | Ao calibrar os indicadores |
| `DASHBOARD.html` | Painel visual: score, indicadores com evidência, evolução e comparação entre rodadas | O Mestre abre no navegador; o agente atualiza a cada rodada (§5.1 do protocolo) |
| `historico/` | Um documento por rodada (dados brutos + score + comparação) | Ao comparar rodadas |

---

## O que este validador faz (em 1 frase)

Dá uma **nota de controle (0–100)** para a página de vendas do FlowNC e registra,
a cada rodada, os **dados brutos** por trás da nota — para saber, com número, se a
página está no padrão das vencedoras, o que falta corrigir e se alguma alteração
**regrediu** algo em relação à rodada anterior.

---

## Passo a passo — rodar uma validação

1. **Levantar o contexto** (§2.3 do protocolo): o que mudou desde a última rodada
   (`git diff`), por quê, e qual a hipótese (quais critérios deveriam melhorar).
2. **Abrir a página-alvo** (padrão: `docs/site/index.html`; ou a URL/arquivo que o
   Mestre indicar) — **desktop e mobile**.
3. **Coletar as métricas objetivas** (§2.1): valores brutos com unidade e fonte
   (Lighthouse, contagens do HTML, presença/ausência).
4. **Aplicar as avaliações qualificadas** (§2.2): nota pela rubrica da §3.1 +
   justificativa de 1 linha com evidência.
5. **Pontuar o checklist** (seção 3, A1…H3) com o que foi coletado e **calcular o
   score** (seção 4): bruto, por categoria e final ponderado.
6. **Comparar com a rodada anterior** (§2.4): Δ por critério, regressões (mesmo com
   score maior), veredito da hipótese, crônicos.
7. **Gerar o documento da rodada** (template da seção 5) em `historico/` com nome
   `AAAA-MM-DD-validacao.md`, **atualizar o painel** `DASHBOARD.html` (§5.1: só
   adicionar os dados brutos ao array `RODADAS` — o painel calcula o resto) e
   **reportar ao Mestre** o resumo (nota, reprovados, regressões) + o caminho do
   painel em bloco de código. **Não corrigir a página** — validar e corrigir são
   etapas separadas, com aprovação do Mestre entre elas.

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
| 2026-07-17 | v1 (revisão estrutural) | 0 | Estrutura de coleta em 4 categorias fixas (seção 2): dados brutos obrigatórios, rubricas escritas (§3.1), contexto da alteração e regras de regressão/ganho. Pontos e pesos inalterados — notas continuam comparáveis. |

---

## Primeira rodada (checklist de preparação)

- [x] Pasta criada e protocolo movido para dentro
- [x] `LEIA-ME.md`, `PROTOCOLO.md`, `REFERENCIAS-PAGINAS-VALIDADAS.md` no lugar
- [x] `DASHBOARD.html` criado com dados de exemplo (demo some na 1ª rodada real)
- [ ] Lista de referências preenchida com a saída da pesquisa Deep Research (≥ 30 páginas)
- [ ] 1ª calibração → checklist v2
- [ ] 1ª validação da LP v4 do FlowNC → relatório em `historico/`
