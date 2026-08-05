# BRIEFING — Descoberta isolada do painel (continuidade entre sessões)

> **Gatilho:** o Mestre diz **"descoberta"**, **"refatoração do painel"** ou **"responder o agente"**.
> Fora desse gatilho, **não abrir** — este doc existe para não ocupar contexto no dia a dia.
>
> **Para que serve:** permitir que uma sessão nova entre no meio do trabalho de descoberta do
> painel **sem o Mestre precisar reexplicar nada**. Leia isto inteiro e você está a par.

---

## 1. O que está acontecendo

O painel do FlowNC está sendo **redesenhado do zero**, e o redesenho roda em **ambiente isolado**:

```
C:\Users\USUARIO\Desktop\Refatoração_flowNC
```

Pasta **fora do repositório**, de propósito. Se o agente que projeta enxergar o painel atual, ele
repinta o que existe em vez de repensar — viés de ancoragem. Por isso ele só recebe documentos
**agnósticos**: sem nome de produto, sem tela, sem componente.

Esse agente está fazendo uma **entrevista de descoberta** com o Mestre, uma pergunta por vez.
O papel desta sessão é **ajudar o Mestre a responder**, com material fiel ao que já foi apurado.

---

## 2. A divisão de papéis (importante não confundir)

| Quem | Onde | Enxerga o FlowNC? | Faz o quê |
|---|---|---|---|
| **Agente de descoberta** | `Desktop\Refatoração_flowNC` | **Não** | pergunta; depois projetará o painel |
| **Você (esta sessão)** | repositório FlowNC | Sim, tudo | ajuda o Mestre a responder; guarda o que foi apurado nos canônicos |
| **O Mestre** | os dois chats | — | é a **única fonte primária**; decide |

**Regra dura:** nada que você escrever para o agente de descoberta pode conter nome de produto,
nome de tela, componente, posição ou fluxo. Só **realidade de trabalho** e, no momento certo,
**capacidade** (o que é possível fazer) — nunca **solução** (como aparece na tela).
Método completo: `docs/operacional/CAPACIDADES-PARA-DESCOBERTA-ISOLADA.md`.

---

## 3. O que já foi apurado (não perguntar de novo)

A entrevista de 03–04/08/2026 derrubou 8 premissas do material canônico. Tudo está consolidado em
**`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md`** — leia esse doc antes de responder qualquer
pergunta nova. Resumo do que ele fixa:

1. **O trabalho não é linear.** Seis caminhos disparados por evento: **A** nada a fazer · **B** correção pontual (rara) · **C** conferência dirigida · **D** realinhamento de ferramentas · **E** mudança de máquina · **F** montar fila magazinada.
2. **O padrão não usa magazine.** Roda com a ferramenta na posição 1 e troca manual. O caminho F só acontece **por designação** — é a dor mais **cara**, não a mais **frequente**.
3. **Editor útil em 30–40% do tempo.** O resto já está padronizado. Varia por fábrica.
4. **Lote real: 6 a 10 programas**, dobrando para **12–20** quando a máquina usina duas peças (`G54` + `G55`).
5. **Substituir código é a ação central** — a mais usada e **irrevogável sem rastro**. A fronteira do risco é a **gravação**, não a execução na máquina.
6. **O Bloco de Notas não é vilão.** É costume; ninguém se importa de usá-lo. Familiaridade virou requisito do produto.
7. **A gestão quer máquina não parada, em qualquer horário** — nunca "produção fora do turno".
8. **Etapa nunca documentada:** depois de editar e conferir, o operador **digita à mão no painel da máquina** o programa de chamada de subprogramas (`M198 P2001;`…), linha por linha, e confere rodando em vazio. Virou a função #12 do catálogo.

**A conferência dirigida (Caminho C) merece atenção:** o operador **não** abre programas para
descobrir o que há dentro. Ele **já sabe** o código que procura — o custo é **localizar** dentro de
programa longo, repetido em 2/4/6+ arquivos.

---

## 4. Onde está cada coisa

**Na pasta isolada** (o agente de descoberta lê):
- **`00-COMO-TRABALHAR.md` — as regras da entrevista**, escritas na voz do Mestre. Define o relay, a **regra de eliminação** (manual documenta o que a máquina faz; só o Mestre sabe o que a pessoa faz e por quê), como formular e o que é proibido. O `HANDOFF.md` de lá aponta para ele logo no topo, então ele é lido no início de toda sessão.
- `CONTEXTO-PROBLEMA-FLOWNC.md` — o problema, versão agnóstica
- `REGRAS-PAINEL-INDUSTRIAL - completo.md` — metodologia ISA-101
- `RESPOSTA-02-PASSO-A-PASSO.md` — o passo a passo real, corrigido pelo Mestre etapa por etapa
- **`DESCOBERTA-RESPOSTAS.md` — a caixa de correio** (ver §5). É o registro literal da entrevista, pergunta por pergunta. **Arquivo único: não criar outro para o mesmo fim.**
- `HANDOFF.md` e `LESSONS.md` — estado e lições **daquele** agente, não deste projeto

**No repositório** (só você lê):
- `docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` — o processo, fonte que vence todas
- `docs/_canonico/13-PANORAMA-DA-DOR.md` — a dor, 5 níveis
- `docs/operacional/CAPACIDADES-PARA-DESCOBERTA-ISOLADA.md` — **quando e como** entregar as capacidades ao agente isolado (no portão Fase 1 → Fase 2, nunca antes)
- `docs/_canonico/12-FUNCOES-DO-SISTEMA.md` — catálogo, inclui a função #12

---

## 5. Como responder sem o Mestre digitar tudo

O relay funciona por **um arquivo compartilhado**, na pasta isolada:

```
C:\Users\USUARIO\Desktop\Refatoração_flowNC\DESCOBERTA-RESPOSTAS.md
```

Os dois agentes leem e escrevem nele; o Mestre só dá o gatilho de cada lado.

**Ciclo de uma rodada:**

1. No chat do agente de descoberta, o Mestre digita **`pergunta`** → ele escreve a próxima pergunta no fim do arquivo, com `**Status:** aguardando resposta`, e para.
2. No seu chat, o Mestre digita **`responder`** → você lê o arquivo, redige a resposta, escreve nela e troca o status para `respondida`.
3. De volta no outro chat, o Mestre digita **`leia`** → o agente lê a resposta e segue.

O Mestre digita 3 palavras por rodada em vez de copiar dois textos longos.

### ⚠ Sigilo do arranjo — regra dura

**O agente de descoberta não pode saber que existe outro agente escrevendo as respostas.**
Para ele, quem responde é o Mestre — ponto. Se ele descobrir que há um agente com acesso ao
produto do outro lado, passa a perguntar sobre o produto ou a desconfiar das respostas, e o
isolamento (que é o motivo de toda essa montagem) morre.

Portanto: **nunca** escrever naquele arquivo — nem em qualquer outro da pasta isolada — as
palavras "agente de apoio", "outro agente", "o repositório", "o projeto", nem citar caminho de
arquivo do FlowNC. A resposta chega em primeira pessoa, voz do Mestre.

### Suas obrigações ao escrever a resposta

- Responder **como o Mestre responderia** — realidade de chão de fábrica, não teoria.
- **Zero vazamento**: nenhum nome de produto, tela, componente, posição ou fluxo (§2).
- Marcar com 🔶 tudo que você **deduziu** e o Mestre ainda não confirmou. Ele corrige antes de valer.
- Se a resposta não estiver no `14`, **não invente** — devolva a pergunta ao Mestre no chat, em uma linha, e espere.
- **Mostrar a resposta no chat antes de gravar**, para o Mestre corrigir. Ele é a fonte; você é o redator.

### A regra de eliminação — vale para você também

**Manual documenta o que a máquina faz. Só o Mestre sabe o que a pessoa faz, e por quê.**

Está escrita para o agente de descoberta em `00-COMO-TRABALHAR.md` §2, mas é o mesmo filtro que
você aplica antes de redigir qualquer resposta:

- **É semântica de código?** (o que faz `M7`/`M9`, `G54`–`G59` e qual é o padrão, estrutura de
  cabeçalho, código modal e cancelamento, chamada de subprograma por fabricante) → **é manual**.
  Não gaste linha do Mestre com isso, e não escreva como se fosse relato dele.
- **É comportamento?** (frequência, quem faz, o que se decide e com base em quê, o que se evita,
  o que custa caro, o que dá errado e como se descobre) → **só o Mestre tem**.

**Precedente que ficou.** Ele reprovou a Pergunta 3 — *"equivalente a perguntar por que alguém
mudaria o volume da TV"* — e depois reprovou uma resposta minha por outro motivo, pior: eu
deduzi um comportamento a partir do canônico e **escrevi a dedução na primeira pessoa dele**,
como se fosse experiência vivida.

**Duas regras que saíram daí:**
1. **Não escreva na voz do Mestre.** Redija em voz neutra e descritiva. As partes em primeira
   pessoa são dele — ele manda a transcrição e você organiza sem mexer na lógica.
2. **Dedução nunca vira relato.** Se você deduziu, marque 🔶 e diga que deduziu.

---

## 6. Onde a entrevista parou (04/08/2026)

| # | Pergunta | Status |
|---|---|---|
| 1 | Quem executa a adequação dos programas na maioria das vezes | ✅ respondida — operador em 1º, programador CAM em 2º; **não muda a dinâmica de edição** |
| 2 | Passo a passo real, do CAM até rodar na máquina | ✅ respondida — virou o `RESPOSTA-02-PASSO-A-PASSO.md` e depois o canônico `14` |
| 3 | Motivo mais comum de mexer num programa | ✅ respondida — **substituição de código**; pergunta criticada por baixo valor |
| 4 | No momento de disparar uma substituição num lote, **o que precisa estar diante dos olhos** para ter certeza de que aquela substituição é a certa | ⏳ **aberta — é a próxima a responder** |

A Fase 1 (análise de tarefa) está quase fechada; a **Fase 2** (arquitetura da informação —
agrupar por proximidade de uso real) está em aberto, e a pergunta 4 é a porta de entrada dela.

## 7. O que ainda está em aberto

- A distribuição dos 30–40% entre os caminhos B a F (sabe-se que A é o mais comum e F o mais caro).
- Pesquisa técnica: a forma de chamada de subprograma por fabricante (Fanuc, Siemens, Haas, Mazak, Heidenhain). Dentro do Fanuc, `M198` e `M98` diferem em **onde o programa chamado reside**.
- O portão Fase 1 → Fase 2 ainda não foi cruzado: as **capacidades** do sistema ainda não foram entregues ao agente de descoberta. Só entregar quando ele declarar "cobertura suficiente" e o Mestre conferir o resumo.
