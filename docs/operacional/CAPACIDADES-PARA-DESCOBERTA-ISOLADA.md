# Capacidades para descoberta isolada — método e documento pronto

> **Para que serve:** quando um agente projeta o painel em ambiente isolado (pasta fora do repo, sem contato com o painel atual), em algum momento ele precisa saber **o que o sistema é capaz de fazer** — senão desenha para um mundo onde só existe Bloco de Notas. Este documento define **quando** e **como** entregar essa informação sem contaminar a descoberta, e traz o texto pronto para copiar.
>
> **Criado em:** 03/08/2026, durante o redesenho do painel em `C:\Users\USUARIO\Desktop\Refatoração_flowNC`.
> **Fonte das capacidades:** `docs/_canonico/12-FUNCOES-DO-SISTEMA.md` (catálogo canônico), traduzido para linguagem agnóstica.

---

## 1. O problema que este método resolve

O redesenho roda em pasta isolada justamente para o agente **não** ver a estrutura atual e sair repintando o que já existe (viés de ancoragem). Mas existe um segundo risco, oposto e igualmente caro:

- **Contar cedo demais** → o agente para de mapear a tarefa e começa a desenhar em volta da solução que você entregou. Ancoragem de novo, só que agora você mesmo plantou.
- **Não contar nunca** → o agente projeta para uma capacidade que não sabe que existe. Desenha um editor de texto melhorado, não um sistema que abstrai intenção.

O ponto de equilíbrio não é *quanto* contar. É **em que formato** e **em que momento**.

---

## 2. A regra: capacidade ≠ solução

Esta é a distinção que faz o método funcionar.

**Capacidade** = o que é tecnicamente possível o sistema fazer. É **insumo** de design.
**Solução** = como isso aparece na tela. É **resultado** de design.

Se você entrega solução, o agente copia. Se entrega capacidade, o agente projeta.

| ❌ Solução (proibido entregar) | ✅ Capacidade (é isso que se entrega) |
|---|---|
| "o painel tem uma zona de regras à esquerda onde o operador monta a substituição" | "é possível o sistema interpretar a intenção do operador e aplicar a alteração correta em todos os programas de uma vez" |
| "uma gaveta lateral importa a pasta" | "o sistema pode trabalhar sobre um conjunto de programas escolhido pelo usuário, não sobre um arquivo por vez" |
| "botão Conferir antes do botão Publicar" | "é possível mostrar exatamente o que será alterado antes de qualquer coisa ser gravada" |
| "colunas T/H e origem na lista" | "o conteúdo técnico de dentro de cada programa pode ser lido e exibido sem abrir o arquivo" |

**Teste rápido antes de escrever qualquer linha:** se a frase menciona posição na tela, nome de componente, número de cliques, cor ou ordem de botões — é solução. Reescreve.

**Também não entra:** nome do produto, nome de tela, nome de função interna, nada que revele que já existe um painel pronto.

---

## 3. Quando entregar

**No portão entre a Fase 1 e a Fase 2** do documento de regras de painel industrial:

1. O agente faz a descoberta (análise de tarefa) perguntando uma coisa de cada vez.
2. O agente declara **"Cobertura suficiente"** e resume o que entendeu.
3. Você confere o resumo. Se ele entendeu a tarefa errado, corrige **antes** de seguir.
4. **← Aqui.** Entrega o documento de capacidades.
5. Só então ele começa a arquitetura da informação (Fase 2).

**Por que exatamente aqui:** antes disso, a capacidade contamina o mapa da tarefa. Depois disso, é tarde — a arquitetura já teria sido decidida assumindo que só dá pra editar arquivo por arquivo.

**Frase para acompanhar a entrega:**

> Você fechou a análise de tarefa. Agora, e só agora, vou te dizer do que o sistema é capaz. Isso é insumo, não solução — nenhuma dessas capacidades vem com tela, posição ou componente definido. Como elas se organizam na interface é exatamente o que você tem que projetar. Leia e me diga se alguma delas muda alguma conclusão da Fase 1.

---

## 4. Documento pronto para copiar

> Salvar como `CAPACIDADES-DISPONIVEIS.md` na pasta isolada, **no momento do passo 4 acima** — não antes.

```markdown
# CAPACIDADES DISPONÍVEIS DO SISTEMA

> Documento agnóstico de interface. Descreve o que o sistema é **capaz de fazer**,
> não como isso aparece na tela. Nenhuma decisão de layout, componente, posição ou
> fluxo está tomada aqui — isso é o que você deve projetar.

## A capacidade central: intenção vira código

O sistema entende a linguagem CNC. Isso significa que ele pode receber a **intenção**
do usuário — o que ele quer que aconteça com os programas — e produzir sozinho a
alteração correta no código, em todos os programas escolhidos, de uma vez.

O usuário não precisa localizar a ocorrência, não precisa digitar a alteração e não
precisa repetir isso arquivo por arquivo. Ele declara o que quer; o sistema executa
onde for necessário.

Essa é a diferença estrutural em relação a um editor de texto: um editor de texto
opera sobre caracteres e não sabe o que eles significam. Este sistema opera sobre
significado — sabe que `T` é ferramenta, que `G54` é origem, que `M8` é refrigeração,
e sabe onde cada um pode e não pode aparecer.

Consequência prática: `M8` não é confundido com `M80`, e `T1` não é confundido com
`T1.0`. A alteração acerta o alvo certo sem o usuário precisar conferir se acertou.

## Capacidades derivadas

**Sobre um conjunto, não sobre um arquivo.** O sistema trabalha sobre um grupo de
programas escolhido pelo usuário. Toda operação abaixo vale para o grupo inteiro na
mesma ação, não uma vez por arquivo.

**Substituir um código por outro.** Trocar um código isolado por outro em todos os
programas do grupo (por exemplo, uma ferramenta por outra, uma origem por outra).

**Inserir um trecho em posição específica.** Adicionar uma ou mais linhas em um ponto
determinado do programa. Trechos montados podem ser guardados e reutilizados depois,
sem remontar.

**Remover comandos, inclusive com valor variável.** Apagar um código fixo ou apagar
uma palavra seguida de qualquer número (por exemplo, toda ocorrência de `S` com
qualquer valor). Sempre por escolha explícita do usuário, nunca automático.

**Renomear programas.** Alterar o nome do arquivo no disco sem tocar no conteúdo, com
numeração que avança sozinha. Nome repetido é detectável e pode bloquear a gravação.

**Ler o conteúdo técnico sem abrir o arquivo.** O sistema consegue extrair de dentro
de cada programa as informações que hoje só aparecem abrindo: origem usada,
ferramentas chamadas, rotação, número do programa, comentário de cabeçalho, presença
de código de risco.

**Verificar presença ou ausência de um código conhecido.** O usuário informa o código que
já sabe que precisa checar — porque uma operação exige que ele exista, ou exige que ele
não exista de forma alguma. O sistema informa, programa por programa, se está lá ou não,
inclusive por prefixo com valor variável. O resultado é um cruzamento código × programa.

Isto não é auditoria exploratória: ele não está descobrindo o que há dentro dos arquivos.
Ele já sabe o alvo. O custo dele está em **localizar** essa ocorrência dentro de um
programa com muitas linhas, repetido em 2, 4, 6 ou mais arquivos.

**Mostrar antes de gravar.** É possível fazer a varredura real e apresentar exatamente
o que será alterado, com números fiéis ao que a gravação vai executar, **antes** de
qualquer arquivo ser tocado. Gravar é um segundo ato, separado e explícito.

**Gravar com segurança verificável.** A gravação é atômica e conferida por assinatura
do conteúdo — ou grava inteiro e correto, ou não grava.

**Guardar o que se repete.** Códigos usados com frequência, trechos montados e
configurações podem ser acumulados pelo usuário e reaproveitados. Quanto mais o
sistema é usado, menos trabalho cada lote novo dá.

**Editar um programa individualmente.** O sistema também permite edição manual direta de
um programa, com realce de sintaxe, busca, ir para linha, desfazer e aviso quando o
arquivo é alterado por fora.

**Gerar a sequência de chamada para a máquina.** O usuário escolhe os programas em uma
ordem — 1º, 2º, 3º… — e o sistema produz o texto do programa que chama um após o outro,
já formatado e preenchido, pronto para ir à máquina. Hoje esse texto é digitado à mão,
linha por linha, no painel da própria máquina, depois de todo o trabalho de edição já
ter sido feito no computador.

**Ajustar o formato dessa saída.** O formato gerado é editável pelo usuário. Isso não é
conveniência: um código e sua função não são os mesmos entre fabricantes de comando, e
um formato fixo tornaria a geração inútil para todo usuário de outro comando. Esse
princípio vale para qualquer coisa que o sistema gere ou interprete.

**Manter conjuntos separados por máquina.** Códigos, modelos, preferências e formato de
saída podem viver isolados por máquina, sem um contaminar o outro.

## O que NÃO está definido (é seu trabalho)

- Como essas capacidades se agrupam.
- O que aparece na tela ao mesmo tempo e o que fica escondido.
- Em que ordem o usuário encontra cada uma.
- Quais exigem confirmação e quais não.
- O que o usuário vê enquanto uma operação acontece.
- Qual capacidade ocupa o centro e quais são periféricas.
```

---

## 5. Depois da entrega

Peça ao agente, antes de ele desenhar qualquer coisa:

> Antes de projetar: reveja a lista de tarefas da Fase 1 contra essas capacidades e me
> diga (a) qual tarefa manual deixa de existir por completo, (b) qual continua
> existindo mas muda de natureza, e (c) qual capacidade não tem tarefa correspondente
> na Fase 1 — porque essa última pode ser função sem dono, ou lacuna na minha
> descoberta.

O item (c) é o mais valioso: é onde se descobre função que existe mas ninguém pediu, ou tarefa real que passou batido na descoberta.
