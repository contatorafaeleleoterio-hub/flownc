# 12 — FUNÇÕES DO SISTEMA (catálogo canônico)

> **Fonte:** derivado de `14-ROTINA-REAL-DO-OPERADOR.md` (o processo real), `13-PANORAMA-DA-DOR.md` (a hierarquia de dor) e `02-CONTEXTO-FLOWNC.md` (fonte de verdade). Este documento **lista** as funções do FlowNC em ordem de importância; ele **não** substitui o contrato visual (`01-PAINEL-CONTRATO-VISUAL.html`) nem o design system (`03`/`04`). Divergência entre este catálogo e a fonte de verdade → o `02` vence; divergência sobre **como o trabalho acontece** → o `14` vence.
>
> **Categoria oficial:** "Editor CNC". "Edição em lote" é **diferencial/feature**, nunca a categoria (ver `08-DECISOES.md` `#16`).
>
> **★ Regra de leitura (04/08/2026):** o trabalho do operador **não é linear** — são seis caminhos disparados por evento (`14` §2.2). Cada função abaixo traz **o caminho que ela atende**. Nenhuma função sozinha resolve o trabalho; o que resolve é o conjunto delas coexistindo, acionado conforme o dia (`14` §2.6).
>
> **★ Requisito transversal:** toda função que **gere ou interprete** código é **agnóstica de fabricante** — onde a sintaxe variar entre comandos, a saída precisa ser **ajustável pelo usuário**. Presumir padrão único é impeditivo total para outros comandos (`14` §7.7).

---

## A. Funções ativas (primeira entrega — foco atual)

Ordenadas por importância para o produto. As funções 1–7 resolvem as prioridades 1 (Preparação) e 2 (Verificação) do §7.

| # | Função | Caminhos | O que faz |
|---|--------|----------|-----------|
| 1 | **Substituir código** | **todos** | **A ação central do produto.** Troca automática de códigos isolados nos programas (ex.: `T1→T2`, `G54→G55`, `M8→M9`). É a operação mais usada de longe e a que efetivamente transforma o programa — as demais existem ao redor dela (`14` §3.4). Usa a base "códigos para substituir" da biblioteca operacional. Borda CNC no matcher: `M8` não casa em `M80`/`T1.0`. ⚠ **Irrevogável e sem rastro:** depois de gravada, não há registro do que havia antes; o erro só se descobre reabrindo e reconhecendo pelo conhecimento técnico. Ver `13` §8.1. |
| 2 | **Edição em lote** | D, E, F | Aplica a mesma alteração a vários programas de uma só vez. É o **mecanismo** que faz a função 1 valer sobre o lote inteiro, não uma função paralela a ela. Diferencial central do produto. *(Um lote real tem 6–10 programas, dobrando para 12–20 com duas peças `G54`+`G55` — `14` §4.3.)* |
| 3 | **Inserir bloco** | E, F | Adiciona trechos de uma ou mais linhas numa posição específica do programa (ex.: rotação de programa `G68`). O operador salva blocos montados e os reutiliza depois pela própria biblioteca, sem remontar. |
| 4 | **Remover código** | E, F | Retira comandos, inclusive por **prefixo com valor variável** (ex.: apagar a palavra `S` seguida de qualquer número). Funciona trocando o código por vazio; linha que fica vazia é apagada. Sempre por escolha explícita. |
| 5 | **Renomear programa** | — | Muda o nome do arquivo no disco (extensão preservada, conteúdo intocado). 1 por vez; prefixo + número que incrementa sozinho; nomes repetidos **bloqueiam** a publicação. |
| 6 | **Verificação (conferência dirigida)** | **C**, F | Tela própria e dedicada: varre os programas marcados e confere se códigos existem ou não existem, inclusive por prefixo variável (relatório código × programa). Reusa o motor do core. É a 2ª prioridade do produto. ⚠ **Lacuna conhecida:** o operador **já sabe** qual código procura — o custo real dele é **localizar** dentro de programa longo, repetido em 2/4/6+ arquivos. Presença/ausência **sem posição** resolve metade do problema (`14` §3.7, `13` §5). |
| 7 | **Conferir → Publicar (gravação segura)** | D, E, F | "Conferir" faz a varredura real e mostra números honestos (mesma ordem da publicação); "Publicar" grava. Gravação **atômica + dupla verificação SHA-256, sem backup no app** (a fonte de verdade é o PC do programador). ⚠ É neste ponto que a irrevogabilidade da função 1 se materializa — o dano se forma **na gravação**, não na execução (`14` Consolidação B). |
| 8 | **Editor individual de G-code (Editor 2D)** | B, C | Edição manual de um programa à direita do painel. Inclui **realce de sintaxe** por famílias de código, **pesquisa rápida** de arquivos na lista, **Ir para Linha** (`Ctrl+G`) com brilho temporário, **Desfazer** logo após salvar e **vigia de alteração externa** (avisa e recarrega quando o arquivo muda fora do app). Precisa ser **familiar como o Bloco de Notas, porém do setor** — a familiaridade é requisito, não detalhe (`14` §2.5). |
| 9 | **Bibliotecas de códigos (duas)** | — | **Consulta** — referência técnica completa, organizada por categorias (não é usada nas edições automáticas). **Operacional** — enxuta, é o motor das edições; tem bases separadas por função (códigos para substituir, blocos para inserir); o operador adiciona/edita itens ("Meus snippets"). |
| 10 | **Seletor de máquina / perfil isolado** | E | Seletor de máquina ativa no topo do painel. Cada máquina é um perfil fisicamente isolado (biblioteca, modelos/presets e preferências próprios). Troca bloqueada se houver lote/programas em edição pendente. É o gancho natural para o **formato de saída por fabricante** exigido pela função 12. |
| 11 | **Importar / gerenciar programas** | todos | Importa a pasta de programas pela gaveta lateral (com seleção) e permite excluir um programa da área de trabalho **sem apagá-lo do disco**. *(A pasta pode ter milhares de arquivos; o lote de trabalho são 6–10 — escalas diferentes.)* |

---

## A.1 Função aprovada e não implementada

| # | Função | Caminhos | O que fará |
|---|--------|----------|-----------|
| 12 | **Montagem de sequência** | **F** | O operador seleciona os programas **em ordem** (1º, 2º, 3º…) e o FlowNC gera o **programa de chamada** — aquele que chama um subprograma após o outro — já formatado, organizado e com os códigos preenchidos. Restaria apenas enviar à máquina e executar. |

**Por que esta função entra no catálogo agora** (descoberta de 04/08/2026, `14` §7):

Depois de editar e conferir os programas no computador, o trabalho **não acabou**. O operador ainda **digita manualmente no painel da máquina**, linha por linha, a chamada de cada programa da fila:

```
M198 P2001;
M198 P2002;
M198 P2003;
```

Depois ainda repassa tudo — visualmente ou **rodando em vazio**, chamando um programa por vez. São **dois trabalhos manuais em série sobre a mesma informação**, em dois lugares diferentes.

**É a única função do catálogo que elimina uma tarefa inteira em vez de acelerá-la.** As outras fazem mais rápido o que já se faz; esta apaga uma etapa. Nenhuma ferramenta do mercado faz isso.

> **Requisito inegociável:** o formato final precisa ser **editável pelo usuário**. `M198 P____` é sintaxe **Fanuc**; cada fabricante chama subprograma à sua maneira, e um código não tem a mesma função entre comandos. **Formato fixo torna a função inútil** para todo usuário de outro comando — não é limitação menor, é impeditivo total.
>
> **Pesquisa técnica pendente:** levantar nos manuais a forma de chamada por comando (Fanuc, Siemens, Haas, Mazak, Heidenhain) para os formatos prontos. Dentro do Fanuc, `M198` e `M98` não são a mesma chamada — a diferença é **onde o programa chamado reside** (memória do comando ou dispositivo externo/DNC).

Ideação e detalhamento em `docs/PLANEJAMENTO/IDEIA-SEQUENCIADOR-DE-PRODUCAO.md`. Posição na hierarquia de dor: **Dor 3** (`13` §4).

---

## B. Funções futuras (registradas, não implementadas)

Prioridade secundária (§4 e §7 — prioridades 3 e 4). **Não devem ser detalhadas, especificadas nem implementadas agora.** Regra de UI acordada: cada uma **já aparece no menu** como item visível porém desabilitado/opaco; ao clicar, mostra apenas a mensagem **"disponível em breve"** — sem tela, sem lógica. Ficam organizadas por categorias temáticas (ex.: *Ferramentas*, *Referência*).

| Função | Tema | O que fará |
|--------|------|-----------|
| **Calculadora de parâmetros de ferramentas** | Ferramentas | Parâmetros de corte (material, ferramenta, raio, altura, refrigeração, tipo de operação, Vc). |
| **Calculadora visual de trigonometria** | Ferramentas | Cálculos de trigonometria de usinagem para uso rápido no chão de fábrica. |
| **Biblioteca de tabelas ISO padronizadas** | Referência | Tabelas ISO de fácil acesso e consulta rápida. |
| **Ferramentas auxiliares para programação CNC** | Ferramentas | Recursos de apoio à escrita/ajuste de programas. |
| **Ferramentas de apoio à preparação de máquinas** | Ferramentas | Recursos de apoio ao setup e preparação física da máquina. |
| **Recursos de consulta técnica rápida** | Referência | Roscas, tolerâncias, dados de máquinas, manuais, alarmes — hoje dispersos. |
| **Centralização de informações do dia a dia da usinagem** | Referência | Reúne num só ambiente as informações mais usadas na preparação CNC. |

> **Objetivo final:** transformar o FlowNC em uma plataforma de produtividade para preparação CNC, centralizando edição, validação, **geração de saída para a máquina**, cálculos técnicos e consulta operacional.

> **Contrapeso obrigatório à visão de plataforma** (`14` §6.3): a intenção original do produto é deliberadamente contida — **um Bloco de Notas do setor**, capaz de substituir em múltiplos programas de uma vez. Tudo o mais veio depois, como apoio. Ao priorizar qualquer função nova, pesar contra esse núcleo: se ela não serve à Dor 1 (fila magazinada), não deriva dela nem a complementa, precisa de justificativa própria aprovada pelo Mestre.
