# Plano — Gravar a hierarquia de propósito do FlowNC (documentação canônica)

> **Escopo travado pelo Mestre (20/07/2026):** este plano **não altera nenhuma copy existente** e **não cria regra nova**. Nada no site, na LP v4 ou nos textos já aprovados muda, e nada aqui obriga copy futura a nada. O objetivo é **registrar a hierarquia de propósito como uma abordagem relevante e disponível** — contexto que quem escrever a próxima página deve conhecer e pode escolher usar.

## Contexto

O Mestre corrigiu uma leitura errada minha: preparar a máquina — os programas rodando **em sequência**, com as **ferramentas na ordem certa**, sem conferir um a um de forma minuciosa e cansativa — não é detalhe periférico. É **o motivo pelo qual o FlowNC foi criado**.

Levantamento nos docs confirma que isso nunca foi registrado:

- `magazine` aparece só como termo de copy (glossário em `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md:368`);
- "sequência" no canônico é sempre sobre ordem de arquivos (`docs/_canonico/02-CONTEXTO-FLOWNC.md:87`);
- **"ordem das ferramentas" não existe em lugar nenhum de `docs/`.**

Ou seja: a finalidade nº 1 do produto está fora do canônico, e toda a copy até hoje foi ancorada num nível abaixo dela. Isso não invalida o que está no ar — invalida usar o material atual como referência para o que vier.

## O texto canônico

Este é o bloco a ser gravado (mesmo teor nos três lugares, extensão variando):

> **Propósito do FlowNC, em ordem de importância**
>
> **1º — Preparar a máquina para rodar.** Deixar um conjunto de programas pronto pra entrar em sequência, com as ferramentas na ordem certa, em poucos cliques, sem precisar conferir arquivo por arquivo. É a finalidade que originou o produto; todo o resto serve a ela.
>
> **2º — Substituir o bloco de notas no dia a dia.** Editor construído para chão de fábrica — fresador, operador, programador — com as funções essenciais de edição, gestão e padronização de programa. Não é editor de texto genérico adaptado.
>
> **3º — Centralizar o que hoje está espalhado.** Códigos, dados e referências que o operador procura em pasta, papel ou memória, reunidos numa interface simples: agilidade, segurança, clareza na decisão e automação do repetitivo.
>
> **Status:** não é regra nem decisão travada. É contexto de origem do produto e uma **abordagem disponível** para quem for escrever a próxima página, roteiro ou campanha — conhecer é obrigatório, usar é escolha. Não obriga nada e não reescreve nada do que está no ar.

## Etapas

1. **Bloco canônico em `docs/_canonico/02-CONTEXTO-FLOWNC.md`** — nova subseção `### 1.1 Propósito e hierarquia de uso` logo após L21 (depois do slogan, antes de "Usuário no dia a dia"), com os 3 níveis completos + o parágrafo "Status". **Não** mexer em §7 nem §8 — só acrescentar. **Modelo pequeno.**

2. **Ângulo novo em `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md:101-106`** — acrescentar à lista *"Ângulos diferenciados (ordem de força)"* um item novo: preparar a sequência / ordem das ferramentas, com a nota de que é a finalidade que originou o produto. **Acrescentar sem reordenar** os existentes — o ângulo ★ "máquina rodando sem parar" continua onde está. **Modelo pequeno.**

3. **Dor nova em `docs/marketing/05-BANCO-DE-COPY v2.md:174`** — acrescentar em *"Dores mapeadas (ordem de força)"* a dor de conferir ferramenta por ferramenta antes de rodar, marcada como 🟢 disponível (ainda não usada em copy). Sem reordenar as demais. **Modelo pequeno.**

4. **Memória** — criar `flownc-hierarquia-de-proposito.md` e a linha em `MEMORY.md`, para que a hierarquia entre em contexto em toda sessão futura. **Modelo pequeno.**

5. **Ponteiro quebrado (decisão óbvia, já decidida)** — `docs/marketing/00-LEIA-ME.md` aponta para `05-BANCO-DE-COPY.md`, que não existe (só `v1` e `v2`). Corrigir para `v2` na mesma passada. **Modelo pequeno.**

## Fora de escopo (não fazer agora)

- **Criar decisão vinculante.** Nada entra em `08-DECISOES.md` — aquele doc é para decisões travadas, e o Mestre definiu isto como abordagem disponível, não como regra.
- **Mexer nas *Regras de copy (invioláveis)*** de `01-COPY-PAGINA.md:16-30` — pelo mesmo motivo.
- Reordenar as listas de ângulos e dores; só acrescentar item novo.
- Qualquer alteração em `docs/site/`, na LP v4 ou nos contratos de copy já aprovados.
- A **seção "Operador × Gestor" na LP v4** — proposta original do Mestre, com copy já rascunhada nesta sessão. Fica **parada**; quando for a hora de mexer na LP, é retomada e reescrita a partir do nível 1.

## Guarda de honestidade (esta sim vale sempre)

O FlowNC **não tem hoje** função que ordene magazine ou monte sequência automaticamente. O que ele faz é deixar rápido e sem erro **preparar os programas dessa sequência** — que é exatamente a dor descrita. Copy futura pode dizer *"prepare a sequência inteira de uma vez"*; **não pode** dizer *"o FlowNC organiza seu magazine"*. Prometer o que a demo não entrega derruba a página. Se a função de ordenação vier a existir de verdade, isso é item de produto e libera a promessa maior.

## Restrições travadas

- Categoria = **"Editor CNC"** (`08-DECISOES` #16). Proibido "editor em lote" em qualquer variação, inclusive no texto da hierarquia.
- **Backup não é argumento de venda**; "antes de salvar", nunca "gravar".
- Zero número inventado (%, R$, "X horas economizadas").
- Nenhuma copy publicada é alterada por este plano.
- Nenhuma regra nova é criada; o texto gravado usa linguagem de contexto ("pode", "está disponível"), nunca de obrigação ("deve", "toda copy parte de").

## Verificação

- Abrir `02-CONTEXTO-FLOWNC.md` §1 e confirmar que a subseção 1.1 lê bem em sequência com o slogan e com a definição de categoria — sem contradição e sem soar como norma.
- Conferir que as listas de `04-PESQUISA` e `05-BANCO-DE-COPY v2` ganharam item novo e que a **ordem dos existentes não mudou**.
- `git diff --stat` deve tocar **apenas**: `02-CONTEXTO-FLOWNC.md`, `04-PESQUISA-PAGINA-VENDAS.md`, `05-BANCO-DE-COPY v2.md`, `00-LEIA-ME.md`. Qualquer arquivo de `docs/site/`, `08-DECISOES.md` ou `01-COPY-PAGINA.md` no diff = erro de escopo.
- Atualizar `_sessao/entrega.html` ao fim.

## Anotação de passagem (não corrigir sem ordem)

`08-DECISOES.md` tem colisão de ID: `#15` aparece duas vezes — L28 (design) e L50 (marketing).
