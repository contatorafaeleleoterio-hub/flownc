# IDEIA — Sequenciador de Produção (programa-mestre para rodar em sequência)

> **Status: FUNÇÃO APROVADA, NÃO IMPLEMENTADA** *(promovido de "esboço/ideação" em 04/08/2026)*. Registrado em 2026-07-02 a partir de ideia do Mestre; **validado como etapa real da rotina** na sessão de descoberta de 03–04/08/2026.
> Quando for priorizado, vira proposta formal (OpenSpec) com mockup primeiro.
>
> **★ O que mudou em 04/08/2026 — leia antes de usar este documento.** Isto deixou de ser especulação. O relato primário do Mestre confirmou que **existe hoje uma etapa manual, nunca documentada, que esta função elimina**: depois de editar e conferir os programas no computador, o operador **digita à mão, linha por linha, no painel da máquina**, o programa que chama um subprograma após o outro — e depois confere rodando em vazio, um por vez. São **dois trabalhos manuais em série** sobre a mesma informação, em dois lugares diferentes.
>
> Canônicos que mandam neste documento: **`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` §7** (a etapa real), **`13-PANORAMA-DA-DOR.md` §4** (é a **Dor 3** da hierarquia), **`12-FUNCOES-DO-SISTEMA.md` #12** (catálogo), **`08-DECISOES.md` `#19` e `#20`**.
>
> **É a única função do catálogo que elimina uma tarefa inteira** em vez de acelerá-la. As outras fazem mais rápido o que já se faz; esta apaga uma etapa.

## Nome (a decidir)

Candidatos: **Sequenciador** · **Fila de Produção** · **Maestro** · **Turno Contínuo** · **Rodar em Sequência**.
Recomendação inicial: **"Sequenciador"** (autoexplicativo pro chão de fábrica) com o subtítulo "monte a fila, gere o programa-mestre".

## A ideia em uma frase

O usuário escolhe programas já existentes na área de trabalho do Lote, arrasta para uma fila na ordem desejada, ajusta por programa só as **exceções** (ferramenta/corretor, zero-peça etc.) e clica em **Gerar** — o FlowNC cria **um único programa-mestre** (um "subprograma chamador") que, carregado na máquina, **chama um programa atrás do outro** na sequência montada. O operador roda UM programa e a máquina emenda a produção inteira.

## Por que isso vale ouro

- O programa-mestre em si é SIMPLES (cabeçalho de segurança + chamadas de subprograma + trocas de ferramenta/offset entre elas). O que dá trabalho — e trava a produção contínua hoje — é montar isso NA MÃO no bloco de notas: ordem certa, T certo, H certo, G54/G55 certo, M01 nos lugares certos. Um erro = colisão.
- O FlowNC já tem as peças em volta: os programas conferidos no Lote, os perfis por máquina, a biblioteca de snippets (cabeçalhos), a publicação segura no disco e o relatório.
- Resultado: menos cansaço mental pro operador, mais horas de fuso girando pro dono — exatamente a promessa da Versão C da página.

## Fluxo de uso (como imaginado)

1. **Abrir o Sequenciador** (nova área/tela acessada a partir do Lote).
2. **Puxar programas:** painel mostra os programas da área de trabalho do Lote; o usuário clica/arrasta os que vão rodar. (Pré-requisito natural: já editados/conferidos no Lote.)
3. **Ordenar a fila:** lista vertical numerada (1, 2, 3…), arrastar para reordenar, remover com ✕.
4. **Configurar por item — em formato de EXCEÇÃO, não de substituição:** o padrão vem do perfil da máquina/do próprio programa; o usuário só ajusta o que difere, por exemplo:
   - **Ferramenta (T) e corretor (H/D)** — escolhe a ferramenta e o sistema já monta o código certo com o H correspondente;
   - **Zero-peça (G54–G59/offsets)**;
   - **Parada opcional (M01) entre programas** (conferir peça/cavaco) — liga/desliga por item;
   - (futuro) refrigeração, rotação de aproximação, comentário identificador.
5. **Pré-visualizar:** o programa-mestre gerado aparece no Editor 2D (cores, conferência visual) ANTES de gravar.
6. **Gerar:** o FlowNC grava o programa-mestre na pasta do projeto (com nome/numero de programa escolhido). Relatório do que foi montado.
7. **Na máquina:** o operador leva o mestre para o comando (**por rede interna na maioria dos casos**; pendrive só em máquina antiga ou com defeito) e roda UM programa. A máquina puxa os outros na sequência.

> **⚠ Premissa corrigida em 04/08/2026.** A versão anterior deste passo assumia que o operador **transfere um arquivo** hoje. **Ele não transfere: ele digita.** Hoje o programa de chamada é escrito à mão, linha por linha, direto no menu de programas do painel da máquina — e é justamente isso que a função elimina. Essa distinção não é detalhe: define o valor da função (**apagar uma tarefa**, não acelerar uma transferência) e define o formato de entrega (o texto pronto, editável, que ele pode conferir antes de mandar). Ver `14` §7.2 e §7.5.

## Como o programa-mestre funciona (lógica técnica)

Um programa que só **posiciona com segurança e chama subprogramas existentes na memória da máquina** — nada complexo, e é assim que o chão de fábrica já faz manualmente:

```gcode
O9000 (MESTRE - FILA 02/07 TARDE)         ← número/comentário definidos pelo usuário
G90 G17 G40 G49 G80                        ← cabeçalho de segurança (da biblioteca/perfil)
(=== 1/3: TAMPA-MOLDE-01 ===)
T01 M06                                    ← exceções do item 1 (ferramenta)
G54                                        ← zero-peça do item 1
M98 P1001                                  ← chama o programa O1001 JÁ EXISTENTE na máquina
M01                                        ← parada opcional (se ligada)
(=== 2/3: BASE-FIXACAO ===)
T05 M06
G55
M98 P1002
(=== 3/3: ELETRODO-17 ===)
M98 P1003                                  ← sem exceções: roda como está
G28 G91 Z0                                 ← recolhimento seguro
M30
```

Pontos técnicos a estudar na fase de proposta (não resolver agora):
- **Dialeto por máquina:** a chamada varia — Fanuc `M98 Pxxxx` (memória) / **`M198 Pxxxx`** (programa em cartão/DNC); Siemens `CALL`/`EXTCALL`; Haas `M98`; Mazak conforme modo. O Sequenciador usa o **perfil de máquina** já existente para gerar a sintaxe certa.
  - **`M198` é o caso primário observado**, não secundário: é a forma que o Mestre usa e relatou (`14` §7.2). Confirmar nos manuais **onde o programa chamado reside** em cada cenário — é o que separa `M98` de `M198`.
  - ⚠ **Proibido "só oferece o recurso nos perfis mapeados"** (decisão `08-DECISOES.md` `#19`): formato fixo — ou lista fechada de perfis — é **impeditivo total** para quem tem outro comando. O produto entrega **formatos prontos** para os comandos conhecidos **e** deixa o formato final **editável pelo usuário**. Quem tem uma máquina fora da lista precisa conseguir usar assim mesmo, ajustando a saída. Ver `14` §7.7.
- **Vínculo nome↔número:** o mestre chama pelo NÚMERO do programa na máquina (P1001) — o FlowNC precisa saber/perguntar o número de cada programa (já temos renomear/nome no disco; talvez guardar o "número na máquina" como dado do programa).
- **Segurança entre programas:** garantir estado neutro entre chamadas (cancelamentos, recolhimento de eixo, troca segura) via snippet de "junta" configurável no perfil.
- **Validação leve na geração:** avisos (não bloqueio) — ex.: dois itens seguidos com a mesma T (dispensa M06), item sem número de máquina definido, fila vazia.

## Encaixe no produto existente

- **Origem dos dados:** área de trabalho do Lote (programas já importados/conferidos).
- **Perfis de máquina:** fornecem dialeto de chamada, cabeçalho e snippet de junta.
- **Biblioteca de snippets:** cabeçalho de segurança e recolhimento vêm de lá (editáveis).
- **Editor 2D:** pré-visualização do mestre gerado.
- **Publicação:** mesma engrenagem de gravação segura + relatório do Lote.
- **UI:** nasce primeiro no mockup/contrato (regra MOCKUP PRIMEIRO) — provável gaveta/tela irmã do Lote com a metáfora de "fila" (lista numerada arrastável).

## O que NÃO é (limites do escopo)

- NÃO é simulador nem verificador de trajetória — o mestre não interpreta o conteúdo dos programas chamados.
- NÃO substitui códigos dentro dos programas (isso é o Lote); ele só monta o chamador com as exceções ENTRE programas.
- NÃO transfere para a máquina (DNC fica fora por ora) — gera o arquivo na pasta, como todo o resto do FlowNC.

## Perguntas em aberto (para a fase de proposta)

1. Nome final da função.
2. ~~Quais controladores entram na v1 (sugestão: Fanuc primeiro — `M98`).~~ **Resolvido em 04/08/2026:** a pergunta estava mal posta. Não é "qual controlador primeiro" — é **quais formatos já vêm prontos**, sendo o formato **sempre editável**. Fanuc (`M198`/`M98`) vem pronto por ser o caso observado; os demais entram conforme a pesquisa nos manuais. Nenhum usuário fica de fora por não estar na lista (`08-DECISOES.md` `#19`).
3. De onde vem o "número do programa na máquina": do nome do arquivo (O1001.nc), de um campo novo por programa, ou perguntado na montagem da fila?
4. O painel de exceções da v1: só T/H + zero-peça + M01, ou mais?
5. O mestre gerado entra na área de trabalho do Lote como programa normal (editável) — provavelmente sim?
6. Como a página de vendas menciona (roadmap "em breve" ou só após implementar).

## Valor de marketing (registrar)

Nenhum concorrente analisado tem isso como recurso de edição (é território de DNC caro/CAM).

> ⚠ **Headline anterior descartada em 04/08/2026:** *"Monte a fila do turno em minutos: um clique gera o programa-mestre e a máquina roda a noite inteira."* Dois erros: "turno" e "a noite inteira". O objetivo de quem compra é **máquina não parada, em qualquer horário** — não produção noturna (`13` §3.1, `08-DECISOES.md` `#22`).

**Matéria-prima corrigida** (não é texto final; a copy será refeita a partir dos canônicos):

- *"Terminou de editar. Agora digita tudo de novo, no painel."*
- *"A sequência sai pronta. Você só manda pra máquina."*
- *"O trabalho não acaba no computador. Com o FlowNC, acaba."*

**O argumento mais forte** é que esta função **elimina** uma tarefa, em vez de acelerá-la — e que ninguém no mercado sequer mapeou essa tarefa. Vale mais que qualquer promessa de tempo.
