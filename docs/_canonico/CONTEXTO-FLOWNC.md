# CONTEXTO-FLOWNC — Fonte de verdade única (ler isto primeiro)
> **FONTE ÚNICA DA VERDADE — PAINEL.** O contrato visual é `mockups/FlowNC_painel_final_aprovado.html` (refinado aprovado 24/06/2026). Os tokens/componentes vêm de `docs/_canonico/design-system.html`, alinhado a esse mockup. Qualquer divergência (app, doc ou outro HTML) é dívida a quitar contra este par. Material anterior vive em `_descarte/` e **não deve ser consultado nem implementado**.

> **Para a IA/agente:** este é o **único documento de contexto** do projeto (fonte da verdade). Ao iniciar uma sessão, leia **apenas** este arquivo + `HANDOFF.md` (e o `CLAUDE.md`, que é automático). Não varra o projeto. Só abra outros arquivos quando a tarefa exigir — o §18 diz qual doc abrir para cada assunto. Este documento concentra **o problema, o produto, a experiência desejada e o estado do projeto** — sem detalhes técnicos de código, sem histórico e sem versionamento.
> - **Detalhes técnicos** (estrutura de pastas, caminhos, módulos): `docs/_canonico/ARQUITETURA.md`.
> - **Comandos de teste / como rodar:** `CONTRIBUTING.md` (raiz).
> - **Histórico de versões / changelog:** `docs/operacional/HISTORICO-VERSOES.md` (só abrir em tarefa de versionamento).
> - **Contrato visual:** o painel-contrato é **`mockups/FlowNC_painel_final_aprovado.html`** (refinado aprovado 24/06/2026); os tokens/componentes vêm do **design system** `docs/_canonico/design-system.html` (HTML = fonte dos tokens) e `docs/_canonico/DESIGN-SYSTEM.md`, já alinhado ao mockup. Material anterior em `_descarte/` não serve de base.
> - **Descoberta consolidada da Fase 1:** `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md` (usar como doc mestre quando a tarefa for executar/revisar a descoberta sem abrir os insumos separados).
> - **Organização da documentação:** contratos protegidos em `docs/_canonico/` (não mudar sem autorização do Mestre — ver `docs/_canonico/LEIA-ME.md`); vivos em `docs/operacional/` e na raiz (`PLAN.md`, `HANDOFF.md`, `CONTRIBUTING.md`); índice em `docs/README.md`.

---

## 1. O que é o FlowNC

O **FlowNC** é, **inicialmente**, um sistema de **verificação, estabilização e edição em lote de programas CNC**. Ele analisa **múltiplos programas ao mesmo tempo**, faz **alterações em massa**, executa **substituições pontuais** de códigos e garante que os programas fiquem **consistentes e prontos** para envio às máquinas CNC. É um aplicativo **desktop Windows**, **offline**, com gravação segura (atômica + conferência dupla SHA-256, sem backup no app — a fonte de verdade é o PC dos programadores). Substitui o processo manual de abrir arquivo por arquivo no Bloco de Notas.

**Essa é a primeira solução a ser entregue e o foco atual do desenvolvimento** — a base do sistema e o ponto de partida para validar o produto.

**Usuário no dia a dia:** operador/preparador/programador de CNC em oficinas e usinagens (chão de fábrica), geralmente **não-técnico em informática**. Idioma: **português do Brasil**.

---

## 2. Visão de longo prazo

O FlowNC **não se limita** à edição em lote. A visão é evoluir para uma **plataforma centralizadora de ferramentas** para operadores, preparadores e programadores CNC — reunindo, num único ambiente, os recursos mais usados no dia a dia da usinagem, para **reduzir perdas de tempo, aumentar a clareza operacional, acelerar decisões** e evitar que o usuário precise recorrer a vários softwares, planilhas, calculadoras ou consultas externas.

O operador deve conseguir **manter o sistema aberto durante o trabalho** e acessar as informações e ferramentas necessárias **com poucos cliques**.

> Em uma frase: *o FlowNC pretende se tornar uma plataforma de produtividade para preparação CNC, centralizando edição, validação, cálculos técnicos e consulta operacional.*

---

## 3. Escopo atual (primeira entrega)
Foco da primeira versão:
- Verificação de programas CNC.
- Edição em lote de múltiplos programas simultaneamente.
- Substituição automática de códigos e trechos de programação.
- Inserção e remoção de comandos padronizados.
- Estabilização e padronização dos programas antes do envio às máquinas.
- Redução de erros operacionais e de programação.
- Aumento da produtividade na preparação de programas.

---

## 4. Evolução do produto (funções futuras)

Depois de consolidar a solução inicial, o sistema deve incorporar **gradualmente** novas ferramentas de apoio. Elas ficam **registradas no contexto**, mas com **prioridade secundária** até a conclusão da primeira entrega. **Não devem ser detalhadas, especificadas nem implementadas agora.**

Funções futuras previstas:
- Calculadora de parâmetros de ferramentas.
- Calculadora visual de trigonometria (uso rápido no chão de fábrica).
- Biblioteca de tabelas ISO padronizadas, de fácil acesso.
- Ferramentas auxiliares para programação CNC.
- Ferramentas de apoio à preparação de máquinas.
- Recursos de consulta técnica rápida.
- Centralização de informações usadas no dia a dia da usinagem.
- Outras ferramentas que aumentem produtividade, velocidade e clareza operacional.

**Regra de UI acordada (só isto):** cada função futura **já aparece no menu** como item **visível porém desabilitado / opaco**; ao clicar, mostra **apenas a mensagem "disponível em breve"**. Sem tela, sem lógica, sem parâmetros, sem regra de implementação. No menu, ficam **organizadas por categorias temáticas** (ex.: *Ferramentas* para calculadoras/auxiliares; *Referência* para ISO/consulta técnica/central de informações). A forma final do menu é **decisão do design** — aqui só fica registrado que essas funções existirão e em que tema se encaixam.

> **Objetivo final:** transformar o FlowNC em uma solução completa de suporte ao operador, preparador e programador CNC.

---

## 5. Público-alvo

**Usuários diretos do sistema:** operadores CNC · preparadores de máquinas CNC · programadores CNC.

**Público-alvo principal de aquisição (quem compra):** donos de empresas de usinagem · gestores industriais · gerentes de produção · administradores de fábricas. São eles que sofrem o **impacto financeiro** de: perda de tempo operacional, erros de programação, quebra de ferramentas, colisões de máquina, retrabalho, baixa produtividade e falta de padronização.

> **Direcionamento comercial:** a comunicação de venda, a validação de dores e a estratégia comercial devem mirar principalmente os **responsáveis pela gestão da operação** (não só o operador que usa). Detalhe de marketing/venda em `docs/_canonico/MONETIZACAO.md` e `docs/_canonico/PAGINA-DE-VENDAS.md`.

---

## 6. Ambiente e problema operacional (contexto do chão de fábrica)

### 6.1 Contexto geral
O ambiente CNC exige **preparação, validação, consulta e decisão** constantes antes da execução. Os programas vêm do CAM, mas adequá-los às **condições reais de produção** ainda é trabalho manual; e as informações técnicas costumam estar **dispersas**, dificultando consultas rápidas e aumentando a dependência da experiência individual. Resultado: processos **repetitivos**, **retrabalho**, **perda de produtividade** e **risco de erro humano** — tudo consumindo tempo **antes** de a usinagem começar.

### 6.2 Fluxo real do operador (exemplo G54/G55)
Cenário típico: duas peças fixadas, uma em **G54** e outra em **G55**, incluindo um caso em que não basta substituir códigos — é preciso **inserir blocos** (ex.: rotação de programa).
1. **Pontos de referência.** Após centrar os zeros G54/G55, o operador vai ao PC; com as folhas de processo, identifica qual peça usa G54 e qual usa G55, marcando à mão.
2. **Localiza os programas.** Abre a pasta e, pela folha, identifica sequência e numeração (ex.: `O2583`, `O2584`, `O2585`…).
3. **Edita e confere cada programa.** Abre no editor, localiza os códigos, edita, confere visualmente, navega para checar trechos e o final. Às vezes precisa: adicionar linhas para ativar função; inserir blocos de **rotação**; verificar **prefixos específicos**; **remover** comandos com **valor variável** (ex.: a palavra `S`, qualquer número).
4. **Retomada de usinagem** *(contexto — não coberto hoje)*: se a usinagem parou no meio, montar um programa que reinicia só com os movimentos restantes, reorganizando o cabeçalho com segurança.
5. **Salva e repete** para todos os programas da peça G54.
6. **Prepara para G55:** repete a sequência; a diferença é que os programas de **G54 passam a usar G55** como origem.
7. **Finaliza:** com tudo conferido e salvo, os arquivos vão para a máquina.

### 6.3 Os quatro desafios
- **Desafio 1 — Preparação/adequação de programas** *(coberto)*: ajustar ferramentas (T/H), origem (G54/G55/G56), substituir códigos, inserir blocos, remover comandos, conferir padrões — hoje feito manualmente, arquivo por arquivo.
- **Desafio 2 — Validação/verificação** *(coberto)*: garantir que comandos existam ou não existam, inclusive por **prefixo com valor variável** (`S1000`, `S2500`…), repetido em todos os programas.
- **Desafio 3 — Parâmetros e apoio técnico** *(futuro)*: parâmetros de corte (material, ferramenta, raio, altura, refrigeração, tipo de operação, Vc) e trigonometria de usinagem.
- **Desafio 4 — Informações técnicas centralizadas** *(futuro)*: roscas, ISO, tolerâncias, dados de máquinas, manuais, alarmes — hoje dispersos.

### 6.4 Impacto operacional
Todos consomem tempo produtivo antes da usinagem: maior preparação, retrabalho, desgaste mental, dependência de pessoas específicas, erro, menor produtividade das máquinas, mais setup.

---

## 7. Prioridade dos problemas
Os desafios **não têm peso igual**. Esta ordem orienta qualquer decisão de produto:

| Prioridade | Problema |
|------------|----------|
| 1 | Preparação de programas |
| 2 | Verificação |
| 3 | Apoio técnico (parâmetros/cálculos) |
| 4 | Central técnica (consulta/ISO/manuais) |

A primeira entrega resolve **1 e 2**. **3 e 4** são evolução (§4).

---

## 8. Métricas de sucesso
Como saber que o produto está funcionando:
- **Reduzir o tempo de preparação** dos programas de forma expressiva (meta de referência: ~80%).
- **Eliminar a edição manual repetitiva** (arquivo por arquivo no Bloco de Notas).
- **Reduzir erros de programação** (e, por consequência, quebra de ferramenta e colisão).
- **Reduzir retrabalho**.
- **Aumentar a padronização** dos programas enviados às máquinas.

---

## 9. Bibliotecas de códigos (duas, distintas)

O sistema tem **duas bibliotecas separadas**, com propósitos diferentes:

**Biblioteca 1 — Consulta** (referência técnica): biblioteca **completa** de códigos CNC para consultar e conferir. Ajuda iniciantes, dá consulta rápida aos experientes e serve de material de referência. Características: grande quantidade de comandos, **organização por categorias**, voltada a consulta e aprendizado. **Não** é usada pelo sistema para edições automáticas.

**Biblioteca 2 — Operacional** (motor de edição): a que o **sistema usa** para as edições automáticas nos programas. Características gerais: estrutura **enxuta**, só o que é realmente usado nas operações (evita poluição visual), **expansão gradual** conforme a necessidade, e o operador pode **adicionar/editar** itens.

> **Regra importante:** a biblioteca Operacional **não é uma base única** — ela tem **bases de dados separadas por função**, porque cada função usa um tipo de item diferente. São, no mínimo:
> - **Base de códigos para substituir** — usada pela função *Substituir código*. Lista de códigos isolados (ex.: `T1`, `T2`, `H1`, `H2`, `G54`, `G55`, `M7`, `M8`, `M9`, `G68`). Pode receber atualizações/edições do operador.
> - **Base de blocos para inserir** — usada pela função *Inserir bloco*. Guarda **trechos de uma ou mais linhas** que vão numa posição específica do programa. Aqui o operador **salva uma configuração que usa direto** (um bloco montado) e a reacessa depois pela própria biblioteca, sem remontar.
>
> Cada função futura/edição que precise de itens próprios ganha sua **própria base** dentro da Operacional, no mesmo princípio (separadas por função, reutilizáveis, editáveis). A biblioteca de **Consulta** (Biblioteca 1) segue independente de todas elas.

---

## 10. Princípios de design (a "constituição" do produto)
1. **Uma verdade por número** — nenhum contador estimado; números só após varredura real (a conferência simula o mesmo encadeamento da publicação: número conferido = número gravado).
2. **Um caminho, uma lista** — a edição montada cai direto no lote; sem estágios intermediários nem botões duplicados.
3. **Nome do botão = efeito do botão** — "Conferir" só confere; "Publicar" grava.
4. **Lugares, não modos** — funcionalidades em áreas claras e previsíveis, em vez de modos/janelas que se sobrepõem. (A forma visual — telas, quantidade, layout — é decisão do design; ver §12.)
5. **Gravação segura, sem backup no app** — atômica + SHA-256; no editor, "Desfazer" imediato após salvar.

---

## 11. Diretrizes de experiência — 5 pilares
As necessidades de UX organizadas em 5 pilares (cada um agrupa diretrizes específicas). Toda decisão de interface deve ser validada contra eles.

**Pilar 1 — CLAREZA** *(descoberta, etapas, consequências)*
- Elementos comunicam sua finalidade no primeiro contato; o estado inicial orienta por onde começar; mudanças de estado são perceptíveis e previsíveis.
- Separar visualmente seleção, configuração, confirmação e execução — deixar claro o que foi só configurado e o que entrou numa execução futura.
- Evidenciar em que etapa o usuário está (estados vazios/incompletos identificáveis; ações refletem o estágio).
- Comunicar **o que será afetado** por uma ação antes de executar; informação crítica visível no momento certo.

**Pilar 2 — EFICIÊNCIA** *(seleção, navegação, proximidade)*
- Com muitas opções, facilitar achar o relevante; minimizar esforço para itens recorrentes (poucos itens são usados com frequência).
- Em grandes conjuntos (centenas/milhares de arquivos): busca imediata, filtragem, atalhos, menos cliques — a velocidade de acesso vale tanto quanto a função principal.
- Funções complementares perto do momento de uso; executar tarefas relacionadas sem quebrar o fluxo principal.
- Áreas de informação adaptam-se ao volume real; evitar espaço reservado a conteúdo inexistente.

**Pilar 3 — CONSISTÊNCIA** *(padrões e linguagem)*
- Elementos equivalentes têm aparência e comportamento iguais; ações importantes reconhecíveis; padrões mantidos em todo o app.
- Terminologia do chão de fábrica; nomes de funções comunicam o propósito; nomenclatura segue o modelo mental do usuário.

**Pilar 4 — SEGURANÇA / CONFIANÇA** *(feedback, transparência, reversibilidade)*
- Toda ação relevante dá retorno perceptível (aceito / armazenado / processado).
- Processos longos comunicam estado continuamente (iniciou / em andamento / concluiu) com progresso claro.
- Valorizar rastreabilidade, reversibilidade, preservação dos originais e previsibilidade. *(No FlowNC: conferência prévia, gravação atômica + SHA-256, "Desfazer" no editor, Histórico — sem backup por decisão de produto.)*

**Pilar 5 — PRODUTIVIDADE** *(volume, reúso, operações em massa)*
- O usuário entende quais arquivos/programas entram na execução; operações em massa minimizam participação involuntária.
- Suportar operações estruturais (inserir trechos, conjuntos reutilizáveis de instruções, múltiplas linhas, inserção por referência interna) — alto potencial de automação.
- Reaproveitar configurações frequentes; conhecimento acumulado gera ganho progressivo.
- Listas extensas legíveis e comparáveis; quantitativos associados ao contexto útil.
- **Objetivo geral:** menos interações, mais previsibilidade, melhor percepção de estado, e permitir que **experientes** façam operações complexas com máxima eficiência **sem** comprometer a compreensão dos **iniciantes**.

> **Síntese:** o desafio não é só **executar alterações**, mas fazer o usuário entender rápido **o que pode fazer**, **o que já configurou**, **o que será executado** e **qual o resultado esperado** — mantendo **alta velocidade** em grande volume e alta repetição.

---

## 12. Design System — o único contrato visual

O **único contrato visual** do produto é o **`docs/_canonico/design-system.html`** (o HTML é a **fonte da verdade**); sua referência escrita é **`docs/_canonico/DESIGN-SYSTEM.md`** (e o mapa de elementos `docs/_canonico/MAPA-ELEMENTOS.md`, derivado do HTML). Toda decisão de cor, tipografia, componente e estado sai daí.

> **Importante:** **não existe painel, tela ou protótipo anterior que sirva de base.** O desenho do(s) painel(is) será feito **do zero**, a partir do design system e das propostas em andamento (§18). O agente tem liberdade para escolher o caminho — sem herdar layout antigo.

- **Paleta:** par **azul = estrutura ↔ laranja = ação**. Ação = laranja da marca (`#E85D04` claro / `#F26511` escuro) com texto/ícone escuro `--on-accent #21130A` (≥4.9:1); branco sobre laranja descartado. Neutros = cinza-ardósia frio. Foco = anel azul. Semânticos distintos: verde, dourado (atenção), vermelho (erro), azul (info).
- **Refino do DS em 4 etapas (pausa em cada):** 1) paleta+bugs (FEITO) · 2) acessibilidade (FEITO — foco de teclado `:focus-visible` e tags WAI-ARIA consolidados em 23/06/2026) · 3) camada de feedback · 4) componentes do app.
- **Regra:** o HTML `design-system.html` é a fonte da verdade e **não muda sem ordem do Mestre** (atualizado para v1.2.2/v2.1.2); `DESIGN-SYSTEM.md` e `MAPA-ELEMENTOS.md` são derivados. Radio/checkbox marcados = laranja no DS (o app usa verde/slate → dívida de sincronia).
- **Dívida de sincronia:** a paleta do app ainda usa a cor antiga; portar só **depois** que o DS fechar.

**Nova proposta de interação do painel (em descoberta):** a arquitetura de interação do(s) painel(is) está sendo redefinida em `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md` (apoiada por `docs/_canonico/guia-design-painel-industrial.md`). O caminho é aberto. **Para executar a FASE 1, ler o doc mestre consolidado `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md`** (junta todos os insumos + tokens do DS num só arquivo). **`GUIA-INTERACOES.md` e qualquer painel/mockup antigo NÃO são base de design** (o desenho é do zero) — servem só como retrato a diagnosticar. As changes C1–C8 do `PLAN.md` assumem o painel atual e serão **re-derivadas do mockup novo** após o GATE 2.

O ciclo já foi formalizado em OpenSpec na change `openspec/changes/nova-proposta-painel/`, que agora está pronta para apply.

**Direção APROVADA do painel principal (WSD v2.0 — 23/06/2026):** o painel de Edições em Lote foi redefinido e aprovado pelo Mestre em sessão de refino. Princípio: **foco no programa, não na alteração** — edições viram **chips na linha de cada programa** (não há lista separada); editor de lote no **topo central** (abas Substituir/Inserir/Renomear/Remover); direita = **editor individual** do G-code; edições são **planejadas até "Executar"**; verificação = **tela própria**. Documento canônico descritivo (espelho do mockup, com guia de interações + design system): **`docs/_canonico/PAINEL-LOTE-WSD-v2.md`** (operacional: `docs/PAINEL-LOTE-WSD-v2-MOCKUP.md`). Sincronia do Design System: Adicionado o componente de expansão inline (`.exprow-expand`) e chips compactos de ação (`.chip-action`), atualizando a tabela Explorer para 6 colunas (incluindo a coluna Alterações). A imagem oficial (`logo_flownc.png`) é usada estritamente na gaveta lateral (`.sbnav`), proibindo texto puro ou marca customizada. **Próximo:** `/opsx:propose` + construir o mockup (gate MOCKUP PRIMEIRO). Esta direção concretiza/substitui a descoberta aberta acima para a tela de Lote.

**Refino aprovado (24/06/2026) + direção de implementação fiel:** o mockup foi refinado e aprovado — contrato visual final = **`docs/operacional/refino-painel/mockup-refinado.html`** (visual, pixel a pixel) + **`docs/operacional/refino-painel/HANDOFF-PAINEL-REFINADO.md`** (regras; prevalece sobre o mockup). A 1ª tentativa de portar ao app (change `portar-painel-refinado-app`) foi um **restyle dos widgets v4** e ficou **divergente** — reprovada pelo Mestre. **Regra firmada:** quando o contrato é um mockup pixel-a-pixel e a estrutura de componentes difere, **reconstruir componentes Qt dedicados espelhando o mockup 1:1** (transcrever o CSS dele para QSS via tokens), **aposentando os widgets v4**, e **verificar renderizando lado a lado com o mockup** a cada passo (testes verdes ≠ fidelidade). Plano da reconstrução: `docs/operacional/refino-painel/PLANO-REFAC-DESIGN-FIEL.md`. Lição: `LESSONS.md` (2026-06-24).

> **Fonte ÚNICA do desenho (decisão 2026-06-24/25):** para acabar com a disputa entre vários mockups e o "DS vence", ficou definido que **o contrato visual e comportamental é o mockup refinado/aprovado**, que será **promovido para o nome único `mockups/FlowNC_painel_final_aprovado.html`** (o `mockup-refinado.html` vira cópia de trabalho/histórico). O `design-system.html` passa a ser a **fonte dos tokens, alinhada a esse mockup** (não uma fonte concorrente), e o `PAINEL-LOTE-WSD-v2.md` é o **espelho descritivo** — onde divergir, o mockup vence. O realinhamento de TODA a documentação + DS a esse mockup está planejado em **`docs/operacional/refino-painel/PLANO-REALINHAR-DOC-PAINEL.md`** (ainda **não executado** — aguarda "pode seguir" do Mestre, começando pela Etapa 1: promover o mockup). Enquanto não executado, este §12 e os demais docs ainda contêm referências antigas a corrigir.

---

## 13. Decisões de produto (firmes — independem do desenho)
- **Renomear programa:** muda o **nome do arquivo no disco** (extensão preservada; conteúdo intocado); 1 por vez; prefixo + nº que **incrementa sozinho**; nomes repetidos **bloqueiam** a publicação.
- **Editor:** manter a vigia de alteração externa (avisar quando o arquivo muda fora do app + recarregar); implementar **realce de sintaxe (Syntax Highlighting)** de G-code por famílias de código baseadas nas cores semânticas do design system para facilitar a leitura operacional.
- **Verificação = capacidade dedicada:** varrer os programas marcados conferindo se códigos saíram/não existem (relatório código × programa); reusa o motor do core.
- **Salvar edição = reutilizável + multi-tipo:** blocos/renomear viram itens reutilizáveis e a configuração salva serializa troca + bloco + renomear.
- **Design-primeiro:** toda mudança de interface nasce **no design** (design system / proposta de design) **antes** de ir ao app.
- **Nova proposta de painel:** a change `nova-proposta-painel` fechou a direção principal como **cockpit híbrido com gate de verificação**; o lote segue no centro, a faixa contextual cuida de detalhe e revisão, e a verificação entra como gate antes da publicação.
- **Wireframe antes do hi-fi:** a fase seguinte do painel só começa depois de aprovar wireframes de baixa fidelidade; mockup final e app continuam separados por gate.

---

## 14. Marca e padrões gerais
- Paleta: **azul = marca**, **laranja `#E85D04` = ação**. Tipografia: **IBM Plex Sans** (interface) + **IBM Plex Mono** (códigos/nomes/números), embutidas, offline.
- Componentes, estados e padrões de interação (botões, campos, modais, toasts, estados vazios, dropdowns, etc.) **vêm do design system** (§12) — não duplicar nem prescrever layout aqui.
- **Logomarca = ativo oficial fiel (NUNCA recriar):** a logo aprovada é a arte `docs/logo/logo FlowNC.jpeg`, derivada **pixel-a-pixel** para `flownc/assets/brand/` (`logo_flownc.png` master transparente · `.svg` · `.b64.txt` · `flownc.ico` · `marca_velocidade.png` = **3 barras**). **Antes de exibir a logo em qualquer tela/doc/landing, copie o ativo de `flownc/assets/brand/`** (arquivo ou o `data:` de `logo_flownc.b64.txt`). **Proibido recriar/redesenhar/vetorizar/aproximar a marca** por IA ou em HTML/CSS — toda reprodução deriva desse ativo. Regerar só via `flownc/tools/gera_brand.py`. Detalhe, tokens e proibições: `flownc/assets/brand/README.md`.
- Cores **da logomarca** (medidas da arte, distintas da paleta de UI): "Flow" azul `#1B4DC0→#57B3FC`, "NC" laranja `#C15511→#FA943A`, barras `#194AB5→#56B4F9`.

---

## 15. Comportamentos a manter (não regredir)
- Gravação **atômica + dupla SHA-256, sem backup** no app.
- **Números honestos:** contagem real só no **Conferir** (varredura em cadeia, mesma ordem da publicação).
- **Borda CNC** no matcher (`M8` não casa em `M80`/`T1.0`).
- **Edições rodam em cadeia, na ordem do lote** — e a conferência conta nessa ordem.
- **Remover = trocar por vazio**, sempre por escolha explícita; linhas que ficarem vazias são apagadas.
- Vigia de alteração externa no Editor; "Desfazer" no toast logo após salvar.

---

## 16. O que NÃO fazer
- Não alterar o **conteúdo** do programa ao renomear (só o nome do arquivo).
- Não criar backup no app.
- Não sobrescrever arquivo existente ao renomear (bloquear/avisar).
- Não tocar `_descarte/` nem changes **arquivadas**; não mencionar versões antigas.
- Não criar UI no app sem que o desenho correspondente exista antes **no design system / proposta de design**.
- Não usar nenhum painel/tela/protótipo anterior como base — o desenho é feito do zero (§12).
- **Não detalhar, especificar nem implementar as funções futuras da §4** — só listá-las no menu (desabilitadas / "em breve").

---

## 17. Sincronia, aprendizados e distribuição

### 17.1 Design system ↔ app
O **design system (`design-system.html`)** é o contrato visual. Quando o app divergir dele (ex.: paleta antiga em `theme.py`), isso é **dívida de sincronia** a quitar — sempre no sentido **design system → app**.

### 17.2 Aprendizados (não repetir)
- Colunas com `auto` **amontoam** → usar larguras fixas.
- Renomear em lote deve ser **tudo-ou-nada** — validar o lote inteiro (nome inválido/repetido/colisão) ANTES de mover qualquer arquivo.
- Achados da auditoria já verificados (não re-verificar): a verificação tem motor pronto no core; a configuração salva hoje só guarda a troca (swap); **o histórico só vive em memória → some ao fechar**.

### 17.3 Estado atual de distribuição (provisório)
Hoje o projeto é distribuído e testado em **formato EXE**, rodando direto no PC e facilitando testes de campo (pen drive, instalação rápida). **Esse formato é provisório** para a fase atual de desenvolvimento/validação. Depois de estabilizar o produto e concluir as funções principais, será avaliada a **melhor forma de distribuição desktop**, priorizando desempenho, facilidade de instalação e atualização, estabilidade e melhor experiência do usuário final. O formato definitivo ainda **não está decidido** — o desenvolvimento segue em EXE até o sistema amadurecer.

---

## 18. Índice de docs — o que cada agente deve verificar (detalhe sob demanda)
Abra **só** o que a tarefa exigir:
- **Detalhes técnicos (pastas, módulos, caminhos):** `docs/_canonico/ARQUITETURA.md` — inclui o **contrato de domínio CNC** (tokenização/borda, encoding/EOL/BOM, estados do lote/alteração, edge cases).
- **Como rodar / comandos de teste:** `CONTRIBUTING.md` (raiz).
- **Plano de execução vivo:** `PLAN.md` (raiz).
- **Nova proposta de interação do painel (FASE 1):** ler o **doc mestre `docs/_canonico/PAINEL-DESCOBERTA-MESTRE.md`** (consolidado — basta este). Fontes: `docs/_canonico/PLANO-NOVA-PROPOSTA-PAINEL.md` + `docs/_canonico/guia-design-painel-industrial.md`.
- **Contrato visual (ÚNICO):** `docs/_canonico/design-system.html` (HTML = verdade) + `docs/_canonico/DESIGN-SYSTEM.md` (+ `docs/_canonico/MAPA-ELEMENTOS.md`, derivado).
- **Produto/negócio/venda:** `docs/_canonico/PRD.md` (inclui não-objetivos, personas, riscos e métricas), `docs/_canonico/DECISOES.md`, `docs/_canonico/MONETIZACAO.md`, `docs/_canonico/PAGINA-DE-VENDAS.md`.
- **Histórico de versões/changelog:** `docs/operacional/HISTORICO-VERSOES.md` (só em tarefa de versionamento).
- **Estado entre sessões:** `HANDOFF.md`.

> **Regra:** este `CONTEXTO-FLOWNC.md` é o **único documento de contexto / fonte da verdade**; o **design system** é o **único contrato visual**. Os demais são apoio (detalhe sob demanda). Se algum conflitar com este, **este prevalece** — e a divergência deve ser corrigida.
