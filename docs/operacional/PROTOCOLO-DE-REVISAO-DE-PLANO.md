# PROTOCOLO DE REVISÃO E REFINAMENTO DE PLANO

> **Gatilho:** "revisar/refinar o plano do item N" · "rodar o protocolo de revisão no item N".
> **Entrada:** o número do item (ex.: `ITEM-02`). **Saída:** o próprio arquivo `ITEM-0N-*.md` reescrito, completo e pronto para execução. **Sem relatório, sem auditoria separada, sem pedir feedback** — o Mestre abre o arquivo e confere.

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

## 4. Regras de descarte (o que NÃO fazer — economia)
- **Não** gerar relatório, resumo executivo nem arquivo de auditoria separado.
- **Não** narrar o processo ao Mestre nem pedir aprovação no meio (ele lê o arquivo).
- **Não** reescrever seções do plano que já estão corretas — editar só o que muda.
- **Não** criar tasks, não usar subagentes, não entrar em plan mode, não rodar o app/testes (isto é refinamento de plano, não execução).
- **Não** reler arquivos já vistos no mesmo turno; confiar no estado em contexto.
- **Não** inventar item a partir do git/mockups antigos (regra anti-histórico do projeto).

---

## 5. Checklist de saída (antes de considerar pronto)
- [ ] Todas as causas marcadas ✔/✖/✎ com `arquivo:linha`.
- [ ] 4 lentes presentes, cada item acionável e ancorado.
- [ ] Passos reordenados (barato→caro); alternativa pesada é condicional com gate.
- [ ] Meta com número verificável + como provar sem regressão.
- [ ] `ITEM-0N` salvo no template; linha do índice atualizada.
- [ ] Coleta ficou em ≤ 6 leituras (se passou, registrar como lacuna de escopo).

## 6. Encerramento
Após salvar, seguir o **fim de sessão** padrão do projeto (atualizar `HANDOFF.md`, consolidar em `02-CONTEXTO` o que for duradouro, `git add`+`commit` sem push) **somente se o Mestre pedir "encerrar sessão"**. O protocolo em si termina quando o `ITEM-0N` está salvo e completo — uma linha de confirmação ("ITEM-0N refinado e salvo: <caminho>") basta.
