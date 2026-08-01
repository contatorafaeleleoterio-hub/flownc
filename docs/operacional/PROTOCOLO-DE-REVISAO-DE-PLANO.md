# PROTOCOLO DE REVISÃO E REFINAMENTO DE PLANO

> **Gatilho:** "revisar/refinar o plano do item N" · "rodar o protocolo de revisão no item N" · "criticar/refinar o plano X".
> **Entrada:** o plano alvo. **Saída:** o próprio arquivo do plano reescrito, completo e pronto para execução. **Sem relatório, sem auditoria separada** — o Mestre abre o arquivo e confere.

## Modos (escolher antes de começar)
| Modo | Quando | Âncora de toda afirmação | Saída |
|---|---|---|---|
| **A — plano de código** | o plano ataca código que já existe (`ITEM-0N-*.md`) | `arquivo:linha` | template §3 |
| **B — plano de construção** | o plano constrói algo que ainda não existe (mockup, HTML, documento) e nasce de um doc de decisões | `doc §seção` (ex.: `03 §11.5`) | template §3-B |

No Modo B não existe "causa raiz no código" — a ação 1 da §2 é substituída pela **checagem de fidelidade às decisões** (§2-B). Todo o resto do protocolo vale igual nos dois modos.

**Modo híbrido A+B (aprendido em 01/08/2026):** plano de **código** escrito como **lista de etapas numeradas** usa os dois ao mesmo tempo — âncora `arquivo:linha` do Modo A + leis de edição do template 3-B (numeração 1..N intocada, item novo só como `N.1` ou no fim, verificação numerada igual à etapa). Não escolher um só.

**Revisão pós-auditoria:** quando já existe uma auditoria concluída do plano, a coleta é **fixa em 3 leituras** — plano alvo · auditoria · este protocolo. As âncoras `arquivo:linha` vêm **da auditoria**, não de releitura do código; refazer a leitura do código é retrabalho proibido.

**Gate de crítica (quando o Mestre pedir em 2 fases):** reportar os achados no chat por gravidade (alto/médio/baixo), **esperar aprovação**, e só então editar o plano. Sem pedido explícito, segue direto para a edição (§4). Regra de honestidade: revisar não é inventar defeito — "ok" é resposta válida; em dúvida, sinalizar, nunca fabricar.

---

## 0. Princípios (lei do protocolo)
1. **Token mínimo, retorno máximo.** Meta dura: gastar **≤ metade** do que uma revisão exploratória "às cegas" gastaria. Conseguir isso lendo **só o necessário**, guiado pela seção *Arquivos-chave* do próprio item.
2. **Toda afirmação técnica é ancorada em `arquivo:linha`.** Proibido "achismo". Se não dá para citar o código, não entra no plano.
3. **A auditoria mora DENTRO do plano.** Não criar relatório nem arquivo de auditoria à parte. As 4 lentes viram uma seção do `ITEM-0N`.
4. **Pronto para executar sem ida-e-volta.** Resolver ambiguidade por boa prática e escrever a decisão no plano. Só parar se houver um *blocker real* que impeça escrever o plano (raríssimo).
5. **Descartar o improdutivo.** Nada que não mude o plano entra. Sem prosa, sem repetição, sem listar arquivos "por garantia".

---

## 1. O que LER (e o que NÃO ler)
**Ler (nesta ordem, parando assim que tiver evidência suficiente):**
- O arquivo alvo `ITEM-0N-*.md` **inteiro** (1 Read).
- A **linha do item na tabela B** + qualquer decisão fechada dele na seção C do `00-INDICE-E-ANALISE.md` (Grep direcionado, não Read inteiro).
- Para cada afirmação técnica do plano: **só os trechos citados** em *Arquivos-chave* do item. Use **Grep com `output_mode:content` e contexto** (`-C`) ou `Read` com `offset/limit` mirando a função — **nunca** `Read` de arquivo inteiro quando um range resolve.

**No Modo B, a coleta é fixa em 3 leituras:** o plano alvo · o doc de **intenção/origem** (o que o plano deveria entregar) · o doc de **decisões** (as regras vinculantes que ele deve obedecer). Não abrir o mockup/HTML gigante para revisar o plano — o plano se revisa contra os documentos, não contra o artefato ainda não construído.

**NÃO ler:** `CLAUDE.md`/`02-CONTEXTO`/`HANDOFF` inteiros (já vêm no contexto da sessão); arquivos fora dos *Arquivos-chave* do item; histórico do git; mockups/`_descarte/`. Não varrer o repo.

**Teto de coleta:** **≤ 6 operações de leitura** (Read+Grep somados) para um item típico. Se precisar de mais, é sinal de que o item está mal escopado — registrar isso como lacuna em vez de continuar lendo.

**Eficiência:** disparar leituras independentes **em paralelo num só turno**. Preferir `Grep -C` a `Read`; preferir `Read(offset,limit)` a `Read` cheio.

---

## 2. O que FAZER (as 5 ações que geram impacto)
Execute em sequência; cada uma alimenta a próxima.

1. **Confirmar/corrigir a causa raiz.** Para cada causa que o plano afirma, abrir o trecho citado e marcar: ✔ confirmada, ✖ falsa, ou ✎ parcial (com a correção). Causa sem código que a sustente é removida ou rebaixada a suposição.
2. **Auditar nas 4 lentes** — só o que muda o plano, **máx. 5–7 itens por lente**, ordenados por impacto:
   - **Lacunas** — passos/decisões/critérios/testes que faltam.
   - **Suposições** — o que o plano presume sem validar contra o código.
   - **Riscos** — o que pode quebrar (regressão, ponte JS↔Python, dados, visual), com prob.×impacto.
   - **Pontos cegos** — o não considerado (threading, encoding, cache stale, memória, I/O na GUI, etc.).
3. **Reordenar por risco/custo.** Correções baratas e de baixo risco **antes** das caras/arriscadas. Toda alternativa pesada vira **passo condicional** atrás de um *gate de medição/validação*, não premissa.
4. **Definir critério de aceite mensurável** e **como provar sem regressão** (qual teste, qual fixture, qual medição). Sem número verificável, o passo não está pronto.
5. **Reescrever o `ITEM-0N` no template da seção 3** e **salvar**; depois **atualizar a linha do item na tabela B** do índice (1 Edit). Fim.

**Triagem de achados extras (auditoria trouxe mais do que o plano pede):** classificar cada achado por ganho÷esforço em **3 baldes**, nunca despejar tudo como etapa: (a) vira **etapa nova** (`N.1` ou fim) — só o que tem fix claro e ganho relevante; (b) vira **nota em Custos honestos/Riscos** — risco real fora do caminho quente ou pendente de medição (com gate: "se o número X for ruim, vira etapa"); (c) **1 linha "medido, não prioritário"** — o resto, sem inflar o plano.

**Ordem nova do Mestre chegando durante a revisão:** entra como **etapa nova no fim** (nunca renumera), com registro previsto em `08-DECISOES.md`; se remover funcionalidade, a etapa manda o executor mapear as ocorrências por grep antes de apagar (regra "varra os irmãos") — a revisão não abre leitura extra para isso.

---

## 2-B. Lentes do Modo B (plano de etapas numeradas)

Substituem a ação 1 da §2 e **somam-se** às 4 lentes. Cada uma pega uma classe de defeito que as 4 lentes clássicas não enxergam. Rodar nesta ordem:

1. **Regra irmã não propagada** *(a mais valiosa)* — quando o doc de decisões aplica uma cautela a um caso, procurar os **casos irmãos** e conferir se o plano a propaga. Ex.: a regra "nunca trocar ponto zero às cegas" tem irmã explícita para ferramenta (`03 §11.5`); o plano aplicava só ao ponto zero. Defeito de segurança, não de redação.
2. **Resíduo de poda** — se alguma etapa **remove** algo, varrer o plano inteiro atrás de regras, etapas e verificações que ainda falam do removido; e atrás de etapas que **dependem** do removido sem substituto declarado (ex.: "abrir na última pasta" depois de remover o seletor de pasta).
3. **Cobertura etapa ↔ verificação (1-a-1)** — montar a tabela mentalmente: toda etapa precisa de exatamente um item de verificação, **numerado igual à etapa**. Etapa sem verificação = etapa sem critério de conclusão. As mais esquecidas: a etapa de poda/limpeza e a de higiene de estado.
4. **Verificação só do caminho feliz** — quando a etapa cita uma família de regras ("aplicando as N regras de X"), a verificação precisa listar **os casos de exceção**, um a um. Testar só o que dá certo não prova nada.
5. **Dependência explícita em toda etapa** — `(depende de N)` em todas, não só nas últimas do índice. Sem isso, quem executa descobre a ordem por tentativa e erro.
6. **Ambiguidade de tamanho e critério subjetivo** — caçar "integrar a camada X" (quantos itens?), "extras baratos", "se der", "conforme necessário": tudo que dois executores dimensionariam diferente. Fechar com número ou com regra binária ("manter só o que já existe; não construir nada novo").
7. **Alvo indefinido** — caminho de arquivo escrito como "ex.:", destino de persistência não declarado, rótulo de tela não fixado. Se a verificação exige algo (ex.: "recarregar e continuar lá"), a etapa correspondente tem de **mandar implementar** isso.
8. **Ordem de fechamento** — etapas de encerramento (teste de tela/responsividade, "fora de escopo documentado", limpeza) rodam **depois** das que ainda adicionam interface, senão o teste nasce vencido. Quando a numeração não pode mudar, marcar na própria linha: "executar por último, depois da etapa N".

---

## 3. Template de saída (o `ITEM-0N` reescrito)
```
# ITEM 0N — <título>
**Status:** pendente (plano revisado e completo) · **Tipo:** … · **Prioridade:** … · **Depende de:** …
**Revisado em <data>** após auditoria de código (<arquivos lidos>).

## Objetivo
<1–3 frases>

## Meta (critério de conclusão)
<números verificáveis; "testes verdes, sem regressão">

## Causa raiz (validada no código)
<lista; cada item com arquivo:linha e marca ✔/✖/✎>

## Plano de execução (ordem: barato/seguro → caro/condicional)
Passo 1 — <…>   (o que faz · como verifica)
…
Passo K — (Condicional) <…> só se o gate do passo anterior não bater a meta.

## Auditoria (dentro do plano)
### Lacunas   ### Suposições   ### Riscos (prob×impacto)   ### Pontos cegos
<máx 5–7 cada, ancorados em arquivo:linha>

## Mudança central desta revisão
<1 parágrafo: o que mudou e por quê>

## Processo
<DS → contrato 01 → app, se for UI; ou a cadeia do item>

## Arquivos-chave
<caminhos com funções:linha — vira o mapa de leitura da PRÓXIMA revisão>
```

---

## 3-B. Template de saída (Modo B — plano de etapas numeradas)

O plano **não é reescrito do zero**: edita-se só o que muda, dentro do arquivo existente.

```
## <seção de regras vinculantes>   ← corrigir aqui o que contradiz o doc de decisões

## Plano de execução (índice)
> Toda etapa declara de quem depende. Sem "(depende de …)" = pode começar a qualquer momento.
> Nada é renumerado: item novo entra como sub-item N.1 ou no fim da lista.

N. **Título** — o que faz, com os alvos e números fechados (depende de X e Y) — **modelo**
   - N.1 **Sub-item novo** — … (depende de N) — **modelo**

## Verificação
Um item por etapa, numerado igual à etapa (a etapa N se conclui quando o item N passa).
N. <como provar, incluindo os casos de exceção quando a etapa cita uma família de regras>
```

**Leis de edição do Modo B:** numeração 1..N **intocada** · etapa nova só como `N.1` ou no fim · cada linha do índice **autossuficiente** (não depende de ler a linha anterior para ser executada) · caminhos de arquivo fixos, nunca "ex.:".

---

## 4. Regras de descarte (o que NÃO fazer — economia)
- **Não** gerar relatório, resumo executivo nem arquivo de auditoria separado.
- **Não** narrar o processo ao Mestre nem pedir aprovação no meio (ele lê o arquivo).
- **Não** reescrever seções do plano que já estão corretas — editar só o que muda.
- **Não** criar tasks, não usar subagentes, não entrar em plan mode, não rodar o app/testes (isto é refinamento de plano, não execução).
- **Não** reler arquivos já vistos no mesmo turno; confiar no estado em contexto.
- **Não** inventar item a partir do git/mockups antigos (regra anti-histórico do projeto).
- **Não** renumerar etapas nem reordenar a lista para "consertar" a ordem — a numeração é o acompanhamento do Mestre. Ordem errada se resolve com a marca "executar por último, depois da etapa N" na própria linha.
- **Não** criar plano novo nem arquivo paralelo quando já existe um plano vivo da frente: o refinamento acontece **dentro** dele.
- **Não** recontestar decisão já fechada pelo Mestre no doc de decisões — ela é vinculante; o trabalho é conferir se o plano a obedece.

---

## 5. Checklist de saída (antes de considerar pronto)
- [ ] Todas as causas marcadas ✔/✖/✎ com `arquivo:linha`.
- [ ] 4 lentes presentes, cada item acionável e ancorado.
- [ ] Passos reordenados (barato→caro); alternativa pesada é condicional com gate.
- [ ] Meta com número verificável + como provar sem regressão.
- [ ] `ITEM-0N` salvo no template; linha do índice atualizada.
- [ ] Coleta ficou em ≤ 6 leituras (se passou, registrar como lacuna de escopo).

**Extra do Modo B:**
- [ ] Toda etapa tem `(depende de …)` ou é declaradamente livre.
- [ ] Toda etapa tem um item de verificação com o **mesmo número** — inclusive as de poda, higiene de estado e cópia de arquivo.
- [ ] Onde a etapa cita uma família de regras, a verificação lista os **casos de exceção**.
- [ ] Cada regra de segurança do doc de decisões foi procurada nos **casos irmãos** (lente 1).
- [ ] Nenhuma regra/verificação sobrou falando de algo que uma etapa remove (lente 2).
- [ ] Zero "ex.:", "extras baratos", "se der" — todo alvo e todo tamanho fechados.
- [ ] Numeração original preservada; itens novos só como `N.1` ou no fim.

## 6. Encerramento
Após salvar, seguir o **fim de sessão** padrão do projeto (atualizar `HANDOFF.md`, consolidar em `02-CONTEXTO` o que for duradouro, `git add`+`commit` sem push) **somente se o Mestre pedir "encerrar sessão"**. O protocolo em si termina quando o plano está salvo e completo — uma linha de confirmação ("plano refinado e salvo: <caminho>") basta. No Modo B, se a sessão rodou com gate de crítica, o resumo final diz **o que mudou no plano**, não repete a lista de achados já reportada.
