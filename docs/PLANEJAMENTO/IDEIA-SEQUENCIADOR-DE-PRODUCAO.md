# IDEIA — Sequenciador de Produção (programa-mestre para rodar em sequência)

> Status: **ESBOÇO / IDEAÇÃO** — não é plano de execução. Registrado em 2026-07-02 a partir de ideia do Mestre.
> Trabalhar depois: quando for priorizado, vira proposta formal (OpenSpec) com mockup primeiro.
> Conexão estratégica: é a materialização em PRODUTO do ângulo de vendas ★ "máquina rodando sem parar" (`docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` §3 e Versão C) — hoje o FlowNC *prepara* os programas; com esta função, ele *monta o turno*.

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
7. **Na máquina:** o operador transfere o mestre (os programas chamados já estão na máquina, já editados) e roda UM programa. A máquina puxa os outros na sequência.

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
- **Dialeto por máquina:** a chamada varia — Fanuc `M98 Pxxxx` (memória) / `M198` (programa em cartão/DNC); Siemens `CALL`/`EXTCALL`; Haas `M98`; Mazak conforme modo. O Sequenciador usa o **perfil de máquina** já existente para gerar a sintaxe certa (e só oferece o recurso nos perfis mapeados).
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
2. Quais controladores entram na v1 (sugestão: Fanuc primeiro — `M98`).
3. De onde vem o "número do programa na máquina": do nome do arquivo (O1001.nc), de um campo novo por programa, ou perguntado na montagem da fila?
4. O painel de exceções da v1: só T/H + zero-peça + M01, ou mais?
5. O mestre gerado entra na área de trabalho do Lote como programa normal (editável) — provavelmente sim?
6. Como a página de vendas menciona (roadmap "em breve" ou só após implementar).

## Valor de marketing (registrar)

Quando existir, é headline pronta: **"Monte a fila do turno em minutos: um clique gera o programa-mestre e a máquina roda a noite inteira."** Nenhum concorrente analisado tem isso como recurso de edição (é território de DNC caro/CAM). Reforça a Versão C.
