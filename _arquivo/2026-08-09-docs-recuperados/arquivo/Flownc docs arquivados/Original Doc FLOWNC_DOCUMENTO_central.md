# FlowNC — Documento Canônico (Fonte Única da Verdade)

| Campo | Valor |
|-------|-------|
| **ID do Documento** | FLOWNC-CANON-001 |
| **Título** | Documento Canônico Principal — FlowNC |
| **Versão** | 2.0.0 |
| **Status** | 🟢 Vigente — base para desenvolvimento |
| **Tipo** | Especificação executável (Spec-Driven Development) |
| **Autor** | Mestre |
| **Última atualização** | 22/06/2026 |
| **Idioma** | Português (BR) |
| **Escopo de versão** | Prioridades 1 e 2 (Preparação + Verificação) |

> **🔴 Regra mestre deste documento.** Este é o único artefato canônico do FlowNC. Toda decisão de produto, requisito, regra e contrato técnico mora aqui. Código, testes e planos de execução são **derivados** deste documento — quando algo conflita, a verdade está aqui, e o documento é corrigido **antes** do código. Nenhuma feature é implementada sem requisito correspondente abaixo.

> **💡 Como usar com Claude Code.** Este documento é a *spec* mestre. No início de cada sessão de implementação, alimente a seção relevante (não o documento inteiro) como contexto. Critérios de aceitação `Dado/Quando/Então` viram casos de teste. A seção 8 (Constituição) funciona como regra permanente do agente. Veja o Apêndice A.

---

## Sumário

1. [Visão e Propósito](#1-visão-e-propósito)
2. [Não-Objetivos (Escopo Negativo)](#2-não-objetivos-escopo-negativo)
3. [Glossário e Linguagem Ubíqua](#3-glossário-e-linguagem-ubíqua)
4. [Personas](#4-personas)
5. [Modelo de Domínio](#5-modelo-de-domínio)
6. [Modelo Mental e Fluxo Operacional](#6-modelo-mental-e-fluxo-operacional)
7. [Prioridades e Roadmap de Release](#7-prioridades-e-roadmap-de-release)
8. [Constituição do Produto (Princípios Invioláveis)](#8-constituição-do-produto-princípios-invioláveis)
9. [Requisitos Funcionais](#9-requisitos-funcionais)
10. [Requisitos Não-Funcionais](#10-requisitos-não-funcionais)
11. [Regras de Negócio](#11-regras-de-negócio)
12. [Considerações de Domínio CNC (Contrato Técnico)](#12-considerações-de-domínio-cnc-contrato-técnico)
13. [Casos de Uso e Máquinas de Estado](#13-casos-de-uso-e-máquinas-de-estado)
14. [Edge Cases e Tratamento de Erros](#14-edge-cases-e-tratamento-de-erros)
15. [Arquitetura de Referência](#15-arquitetura-de-referência)
16. [Métricas de Sucesso](#16-métricas-de-sucesso)
17. [Riscos e Mitigações](#17-riscos-e-mitigações)
18. [Premissas e Restrições](#18-premissas-e-restrições)
19. [Questões em Aberto](#19-questões-em-aberto)
20. [Rastreabilidade](#20-rastreabilidade)
21. [Apêndices](#21-apêndices)
22. [Changelog](#22-changelog)

---

## 1. Visão e Propósito

### 1.1 O que é o FlowNC

O FlowNC é uma plataforma desktop para Windows voltada à **preparação, verificação, estabilização e edição de programas CNC**.

Sua primeira missão é eliminar atividades repetitivas executadas manualmente em programas CNC, permitindo que alterações sejam aplicadas **simultaneamente em grandes volumes de arquivos**, com conferência obrigatória e gravação segura.

O sistema substitui o processo onde operadores e programadores precisam abrir programa por programa para localizar, editar, conferir e salvar alterações.

### 1.2 Problema central (pitch)

> Preparar e auditar programas CNC arquivo por arquivo é lento e propenso a erro humano. Cada erro vira retrabalho, quebra de ferramenta, colisão ou parada de máquina. O FlowNC transforma uma tarefa manual e repetida em uma operação em lote — **configurada uma vez, conferida antes de gravar, aplicada com segurança a centenas de arquivos**.

### 1.3 Visão de longo prazo

O FlowNC não pretende ser apenas um editor de programas CNC. A visão é tornar-se uma **plataforma centralizada de produtividade** para operadores, preparadores e programadores CNC, reunindo em um único ambiente: edição, verificação, simulação, conversão, ferramentas técnicas, cálculos de usinagem, consultas rápidas, bibliotecas técnicas e informações de apoio à preparação.

### 1.4 Público-alvo

**Usuários diretos:** operadores, preparadores e programadores CNC.
**Decisores / influenciadores:** compradores, proprietários de usinagem, gestores industriais, gerentes de produção, responsáveis pela operação.

### 1.5 Perfil de uso

O FlowNC é projetado para profissionais CNC cujo conhecimento técnico está concentrado no **processo de usinagem**, não necessariamente em informática. A interface prioriza clareza, previsibilidade, compreensão imediata e baixa necessidade de treinamento.

---

## 2. Não-Objetivos (Escopo Negativo)

> **💡 Por que isso existe.** Um documento canônico precisa dizer o que o produto **não** faz tanto quanto o que faz. Escopo negativo evita que o agente de IA (ou o time) "preencha lacunas" com features não desejadas.

No escopo atual (v1.x), o FlowNC **NÃO**:

- **NO-01** — Não transmite, envia ou executa programas na máquina-ferramenta (sem função DNC/transferência serial/ethernet).
- **NO-02** — Não calcula parâmetros de corte (RPM, Vc, fz, Vf) — isso é domínio de outro produto/módulo futuro.
- **NO-03** — Não simula graficamente a trajetória da ferramenta (backplot 2D/3D) — registrado como funcionalidade futura.
- **NO-04** — Não converte programas entre dialetos/controladores — registrado como futuro.
- **NO-05** — Não valida semântica/geometria do programa (ex: não detecta colisão real, gouge, limites de curso). A verificação é **textual e estrutural**, não cinemática.
- **NO-06** — Não opera em nuvem nem é multiusuário simultâneo. É aplicação local, monousuário, desktop Windows.
- **NO-07** — Não interpreta macros/variáveis (ex: `#100`, `R1`) como lógica executável; trata-as como texto.

---

## 3. Glossário e Linguagem Ubíqua

> Estes termos são **canônicos**. UI, código, comentários, commits e documentação devem usá-los com o mesmo significado. (Princípio de *Ubiquitous Language*.)

| Termo | Definição canônica |
|-------|--------------------|
| **Programa** | Arquivo CNC individual em texto plano. Unidade atômica de trabalho. |
| **Bloco** | Uma linha do programa. Pode conter número de bloco `N`, palavras e/ou comentário. |
| **Palavra (word)** | Unidade léxica do CNC: endereço (letra A–Z) + valor numérico. Ex: `G01`, `M09`, `T10`, `S2000`. |
| **Endereço** | A letra de uma palavra (`G`, `M`, `T`, `S`, `F`, `H`, `D`, `X`, `Y`, `Z`, etc.). |
| **Código** | Palavra completa usada como alvo de busca/edição (ex: `M09`). |
| **Alteração** | Objeto reutilizável (configuração + escopo + estado) que descreve **uma** transformação a aplicar. Tipos: substituição, inserção, remoção, renomeação. |
| **Receita** | Conjunto **ordenado** de Alterações. Representa tudo o que será executado em uma operação em lote. |
| **Escopo** | Conjunto de Programas afetados por uma Alteração. |
| **Alteração Órfã** | Alteração sem Programas associados. Bloqueia a publicação. |
| **Conferência** | Simulação prévia (dry-run) do resultado, sem gravar nada em disco. |
| **Publicação** | Gravação efetiva e atômica das alterações conferidas. |
| **Borda CNC** | Regra de correspondência por palavra completa: `M09 ≠ M091`. Ver RN-004. |
| **Biblioteca Operacional** | Base de dados usada pelas funções automáticas (códigos, blocos). Participa de edições. |
| **Biblioteca ISO** | Base de consulta técnica. **Não** participa de edições/verificações/automações. |
| **Dialeto / Controlador** | Família de sintaxe CNC (Fanuc/ISO, Siemens, Heidenhain, Mazak, Haas, etc.). Define formato de comentário, marcadores e particularidades. |
| **EOL** | Fim de linha (`CRLF`, `LF` ou `CR`). Atributo do arquivo a ser preservado. |
| **Marcador de programa** | Caractere `%` que delimita início/fim em programas Fanuc/ISO. |

---

## 4. Personas

> Derivadas do público-alvo, formalizadas para orientar decisões de UX e prioridade.

### P1 — Operador / Preparador (usuário primário)
- **Contexto:** chão de fábrica, próximo à máquina. 10–25 anos de usinagem, pouca afinidade com software.
- **Objetivo:** preparar e padronizar lotes de programas rápido, sem errar.
- **Dores:** abrir arquivo por arquivo; medo de gravar algo errado e quebrar ferramenta/colidir.
- **Necessidade do produto:** clareza absoluta sobre "o que vai acontecer antes de acontecer"; confirmação proporcional ao risco; feedback visível.

### P2 — Programador CNC (usuário avançado)
- **Contexto:** prepara dezenas de programas por job; padroniza saída de CAM.
- **Objetivo:** aplicar padrões repetíveis (trocas, blocos de cabeçalho, remoções) e **reusar** configurações entre jobs.
- **Necessidade do produto:** Receitas e Configurações reutilizáveis; verificação em lote para auditar saída.

### P3 — Gestor / Proprietário (decisor)
- **Contexto:** mede produtividade e refugo.
- **Objetivo:** reduzir tempo de setup, retrabalho e parada de máquina.
- **Necessidade do produto:** histórico/rastreabilidade e ganho mensurável (ver seção 16).

---

## 5. Modelo de Domínio

### 5.1 Entidades e relacionamentos

```
Receita (1) ──── contém, ordenado ────► (N) Alteração
Alteração (1) ──── possui ────► (1) Escopo ──── seleciona ────► (N) Programa
Alteração (0..1) ──── derivada de ────► (0..1) Configuração reutilizável
Verificação (1) ──── audita ────► (N) Programa  [usa o mesmo Escopo compartilhado]
Publicação (1) ──── registra em ────► (1) Histórico
```

### 5.2 Atributos por entidade

**Programa:** caminho, nome, extensão, conteúdo (texto), encoding detectado, EOL detectado, dialeto presumido, hash de integridade, mtime.

**Alteração:** id, tipo (`SUBSTITUIR` | `INSERIR` | `REMOVER` | `RENOMEAR`), parâmetros (dependem do tipo), escopo (lista de programas), estado (`RASCUNHO` | `VÁLIDA` | `ÓRFÃ` | `CONFLITO`), origem (manual | configuração reutilizável).

**Receita:** id, lista ordenada de Alterações, estado agregado (`CONFIGURANDO` | `CONFERIDA` | `PUBLICADA`).

**Histórico (registro):** timestamp, operação, alterações aplicadas, arquivos afetados, resultado, caminho de backup.

### 5.3 Estados da Alteração

| Estado | Significado | Pode publicar? |
|--------|-------------|----------------|
| `RASCUNHO` | Em configuração, parâmetros incompletos | ❌ |
| `VÁLIDA` | Parâmetros completos + escopo associado | ✅ |
| `ÓRFÃ` | Sem programas no escopo | ❌ (bloqueia receita) |
| `CONFLITO` | Mesmo código com destinos divergentes no mesmo programa | ❌ (bloqueia receita) |

---

## 6. Modelo Mental e Fluxo Operacional

### 6.1 Fluxo conceitual obrigatório

```
Selecionar → Configurar → Associar → Conferir → Revisar → Publicar
```

1. **Selecionar** os programas (define o Escopo compartilhado).
2. **Configurar** alterações.
3. **Associar** alterações aos programas.
4. **Conferir** o resultado (dry-run, sem gravar).
5. **Revisar** o impacto.
6. **Publicar** as alterações (gravação atômica).

> **🔴 Invariante.** Nenhuma alteração é gravada diretamente. Conferência sempre precede publicação. Ver RN-001 e RN-003.

---

## 7. Prioridades e Roadmap de Release

| Prioridade | Área | Release-alvo |
|-----------:|------|--------------|
| 1 | Preparação de Programas | **MVP / v1.0** |
| 2 | Verificação | **MVP / v1.0** |
| 3 | Apoio Técnico | v2.x |
| 4 | Central Técnica | v3.x |

### 7.1 Fatiamento de entrega (incremental, por responsabilidade)

- **v0.1 — Núcleo de domínio:** engine de parsing/tokenização CNC + leitura/gravação com preservação de fidelidade. Sem UI rica. (Cobre seção 12.)
- **v0.2 — Edição em lote básica:** Substituição + Remoção + conferência (dry-run) + publicação atômica.
- **v0.3 — Edição em lote completa:** Inserção de blocos + Renomeação + Receita ordenada + detecção de conflitos/órfãs.
- **v0.4 — Verificação em lote:** auditoria de presença/ausência/contagem (escopo compartilhado).
- **v0.5 — Editor de arquivo único + Histórico + Configurações reutilizáveis + Bibliotecas.**
- **v1.0 — Estabilização:** RNFs, empacotamento Windows, testes de aceitação.
- **v2.x+** — Calculadoras, conversão, simulação, referência técnica (funcionalidades futuras, seção 9.13).

---

## 8. Constituição do Produto (Princípios Invioláveis)

> Estes princípios são regras permanentes para humanos **e** para o agente de IA. Funcionam como "constitution file" do projeto. Violar um princípio é um defeito, não uma escolha de design.

- **PR-01 — Uma verdade por número.** Nenhuma contagem ou resultado pode ser estimado. Toda métrica vem de varredura real. (Ver RN-002.)
- **PR-02 — Um caminho, uma lista.** Evitar fluxos paralelos. A Receita é a única representação da execução.
- **PR-03 — Nome do botão = resultado.** A ação prometida na UI é exatamente a executada.
- **PR-04 — Lugares, não modos.** Funcionalidades vivem em áreas claras e previsíveis, não em modos ocultos.
- **PR-05 — Gravação segura.** Toda gravação é atômica, verificável e reversível por backup. (Ver RNF-CONF.)
- **PR-06 — Conferência == publicação.** A lógica que confere é exatamente a que publica. O resultado conferido é o resultado publicado. (Ver RN-003.)
- **PR-07 — Fidelidade do arquivo.** O FlowNC altera apenas o que foi explicitamente pedido. Encoding, EOL, espaçamento e conteúdo não-alvo são preservados byte a byte. (Ver RNF-FID.)
- **PR-08 — Visibilidade de estado.** O sistema sempre comunica se está ocioso, processando, concluído ou em erro.
- **PR-09 — Confirmação proporcional.** Ação reversível não pede confirmação desnecessária; ação irreversível exige confirmação explícita.
- **PR-10 — Borda CNC é lei.** Correspondência sempre por palavra completa. Nunca por substring. (Ver RN-004.)
- **PR-11 — Compatibilidade retroativa.** Configurações salvas em versões anteriores continuam funcionando.

---

## 9. Requisitos Funcionais

> **💡 Notação EARS** (padrão de requisitos não-ambíguos, ideal para gerar testes):
> `DEVE` = obrigatório · `QUANDO <gatilho>` = evento · `ENQUANTO <estado>` = estado · `SE <condição>, ENTÃO` = comportamento indesejado/exceção · `ONDE <opção>` = funcionalidade condicional.
> Cada requisito é rastreável por ID e tem critério de aceitação verificável (`Dado/Quando/Então` quando relevante).

### 9.1 Núcleo — Receita, Conferência e Publicação

- **RF-001** — O sistema DEVE permitir montar uma Receita como lista ordenada de Alterações.
- **RF-002** — O sistema DEVE executar as Alterações exatamente na ordem definida na Receita. (RN-005)
- **RF-003** — QUANDO o usuário solicitar conferência, o sistema DEVE produzir o resultado completo (dry-run) sem gravar em disco. (RN-003)
- **RF-004** — SE a Receita contiver Alteração Órfã ou em Conflito, ENTÃO o sistema DEVE bloquear a publicação e indicar o item problemático. (RN-008, RN-010)
- **RF-005** — QUANDO o usuário confirmar a publicação, o sistema DEVE gravar atomicamente apenas os programas com mudança efetiva. (PR-05)
- **RF-006** — O sistema DEVE garantir que o resultado publicado seja idêntico ao conferido. (PR-06)
  - *Aceitação:* Dado um conjunto conferido X; Quando publicado; Então o conteúdo gravado é byte-idêntico ao preview de X.

### 9.2 Seleção de Programas (Escopo compartilhado)

- **RF-010** — O sistema DEVE permitir selecionar múltiplos programas (arquivos e pastas).
- **RF-011** — O sistema DEVE compartilhar a mesma seleção entre Edição em Lote e Verificação em Lote. (RN-012)
- **RF-012** — O sistema DEVE exibir claramente quais arquivos serão afetados antes de qualquer operação. (PR-08)
- **RF-013** — ONDE houver filtro por extensão/padrão de nome, o sistema DEVE permitir incluir/excluir arquivos da seleção.

### 9.3 Substituição de Códigos

- **RF-020** — O sistema DEVE substituir um código por outro em lote, respeitando a Borda CNC. (RN-004)
- **RF-021** — O sistema DEVE permitir trocar, corrigir e padronizar códigos.
- **RF-022** — QUANDO uma substituição for conferida, o sistema DEVE informar quantidade real de ocorrências por programa.
  - *Aceitação:* Dado `M09` presente 3×; Quando substituir por `M08`; Então conferência reporta 3 ocorrências e nunca toca `M091`.

### 9.4 Inserção de Blocos

- **RF-030** — O sistema DEVE inserir uma linha, múltiplas linhas ou uma sequência completa.
- **RF-031** — O sistema DEVE permitir definir a posição de inserção (início, fim, antes/depois de uma âncora).
- **RF-032** — O sistema DEVE preservar o EOL do arquivo ao inserir blocos. (PR-07)

### 9.5 Remoção de Códigos

- **RF-040** — O sistema DEVE remover códigos por correspondência **exata** (ex: `M09`, `G28`). (RN-004)
- **RF-041** — O sistema DEVE remover por **endereço** (ex: todos os `S`, `F`, `T`, `H`, `D`).
- **RF-042** — Remover DEVE significar substituir por vazio; linhas que ficarem totalmente vazias DEVEM ser eliminadas. (RN-006)
  - *Aceitação:* Dado um bloco contendo só `M09`; Quando removido; Então a linha é eliminada (não fica linha em branco residual).

### 9.6 Renomeação de Programas

- **RF-050** — O sistema DEVE renomear programas alterando **apenas o nome**.
- **RF-051** — O sistema DEVE permitir aplicar prefixos e gerar sequências automáticas.
- **RF-052** — A renomeação DEVE preservar conteúdo e extensão. (RN-007)
- **RF-053** — SE a renomeação gerar nome duplicado ou colisão, ENTÃO o sistema DEVE bloquear e exigir resolução. (RN-009)

### 9.7 Verificador em Lote

- **RF-060** — O sistema DEVE verificar múltiplos programas contra múltiplos códigos.
- **RF-061** — O sistema DEVE confirmar **presença** e **ausência** de códigos.
- **RF-062** — O sistema DEVE contabilizar ocorrências reais por código e por programa. (PR-01)
- **RF-063** — O sistema DEVE apresentar resultado com: código, programa, quantidade encontrada, status.
- **RF-064** — A verificação DEVE usar a mesma engine de varredura da conferência de edição. (PR-06)

### 9.8 Editor de Arquivos (arquivo único)

- **RF-070** — O sistema DEVE permitir buscar, navegar entre ocorrências, substituir a atual e substituir todas.
- **RF-071** — O sistema DEVE permitir inserir blocos, salvar, salvar como, desfazer e refazer.
- **RF-072** — O sistema DEVE detectar alterações externas no arquivo aberto. (RN-013)
- **RF-073** — QUANDO detectar alteração externa, o sistema DEVE avisar o usuário e oferecer recarregamento seguro.

### 9.9 Biblioteca Operacional

- **RF-080** — O sistema DEVE manter uma Biblioteca Operacional usada pelas funções automáticas.
- **RF-081** — O sistema DEVE suportar bases especializadas por finalidade (base de códigos, base de blocos, bases por função).

### 9.10 Biblioteca ISO

- **RF-090** — O sistema DEVE manter uma Biblioteca ISO **independente**, somente para consulta.
- **RF-091** — A Biblioteca ISO NÃO DEVE participar de edições, verificações ou automações. (NO / isolamento)

### 9.11 Configurações Reutilizáveis

- **RF-100** — O sistema DEVE permitir salvar trocas, inserções, remoções e renomeações para reuso futuro.
- **RF-101** — O sistema DEVE permitir editar, duplicar e excluir configurações salvas.
- **RF-102** — Configurações antigas DEVEM continuar funcionando após atualização do app. (PR-11)

### 9.12 Histórico

- **RF-110** — O sistema DEVE registrar data, hora, operação e arquivos afetados de cada publicação.
- **RF-111** — O histórico DEVE persistir entre sessões.
- **RF-112** — ONDE houver backup associado, o histórico DEVE referenciar o caminho do backup. (RNF-CONF)

### 9.13 Funcionalidades Futuras (registradas, fora do MVP)

Mantidas como registro canônico de visão; **não** implementadas em v1.x.

- **Cálculo:** calculadora de parâmetros de corte; trigonometria visual; auxiliares de programação.
- **Operacional:** apoio à preparação de máquina; conversão de arquivos.
- **Simulação:** simulador lógico de execução (validação de fluxo antes da publicação).
- **Conversão:** conversor de códigos entre padrões/controladores.
- **Referência técnica:** bibliotecas de tolerâncias, roscas, alargadores, dureza, pastilhas; consulta de máquinas, alarmes, manuais.

---

## 10. Requisitos Não-Funcionais

> Os RNFs abaixo são tão obrigatórios quanto os funcionais. Para um editor que grava centenas de arquivos de produção, **confiabilidade e fidelidade são o produto**.

### 10.1 Confiabilidade e Integridade (`RNF-CONF`)
- **RNF-CONF-01** — Toda gravação DEVE ser atômica: gravar em arquivo temporário e renomear sobre o destino (write-temp-then-rename). Falha no meio do processo NÃO pode deixar arquivo corrompido/parcial.
- **RNF-CONF-02** — ANTES de uma publicação em lote, o sistema DEVE criar backup dos arquivos que serão modificados, com caminho registrado no histórico.
- **RNF-CONF-03** — SE qualquer arquivo do lote falhar ao gravar, ENTÃO o sistema DEVE reportar exatamente quais tiveram sucesso e quais falharam (operação não "silencia" falhas parciais).

### 10.2 Fidelidade do Arquivo (`RNF-FID`)
- **RNF-FID-01** — O sistema DEVE preservar o encoding original do arquivo ao salvar, salvo normalização explicitamente solicitada.
- **RNF-FID-02** — O sistema DEVE preservar o EOL original (`CRLF`/`LF`/`CR`).
- **RNF-FID-03** — O sistema DEVE preservar conteúdo, espaçamento e blocos **não-alvo** sem modificação. Edição é cirúrgica, não reescrita do arquivo. (PR-07)

### 10.3 Desempenho (`RNF-PERF`)
- **RNF-PERF-01** — O sistema DEVE processar lotes grandes (referência de projeto: ≥ 1.000 programas) sem travar a interface; o processamento pesado roda fora da thread de UI.
- **RNF-PERF-02** — Operações longas DEVEM exibir progresso, estado atual e resultado final. (PR-08)
- **RNF-PERF-03** — O sistema DEVE processar arquivos de forma que não dependa de carregar todo o lote em memória simultaneamente (processamento por arquivo/stream quando viável).

### 10.4 Usabilidade (`RNF-UX`)
- **RNF-UX-01** — A interface DEVE ser compreensível por profissional CNC sem treinamento formal de software.
- **RNF-UX-02** — Elementos equivalentes DEVEM ter mesmo comportamento, significado e terminologia (seção 3). (Consistência)
- **RNF-UX-03** — O sistema DEVE minimizar cliques, repetição e navegação desnecessária.

### 10.5 Portabilidade e Empacotamento (`RNF-PORT`)
- **RNF-PORT-01** — O sistema DEVE rodar como aplicativo desktop Windows, instalável, sem dependência de servidor externo.
- **RNF-PORT-02** — O núcleo de domínio (engine CNC) DEVE ser independente de UI e testável isoladamente. (Ver seção 15.)

### 10.6 Testabilidade (`RNF-TEST`)
- **RNF-TEST-01** — Cada Regra de Negócio (seção 11) e cada critério de aceitação DEVE ter teste automatizado correspondente na engine de domínio.
- **RNF-TEST-02** — A engine DEVE ser determinística: mesma entrada + mesma Receita ⇒ mesma saída.

### 10.7 Segurança de Dados (`RNF-SEG`)
- **RNF-SEG-01** — O sistema NÃO DEVE enviar conteúdo de programas para fora da máquina local. (NO-06)

---

## 11. Regras de Negócio

> Regras invioláveis do domínio. Cada uma é testável e rastreável.

- **RN-001 — Conferência antes da publicação.** Fluxo: `Configurar → Conferir → Revisar → Confirmar → Publicar`. Nada é gravado diretamente.
- **RN-002 — Contagens reais.** Nenhuma contagem é estimada; toda contagem vem de varredura real do conteúdo.
- **RN-003 — Equivalência conferência/publicação.** Resultado conferido = resultado publicado. Mesma lógica nos dois.
- **RN-004 — Borda CNC.** Correspondência parcial é inválida: `M09 ≠ M091`, `M8 ≠ M80`, `T1 ≠ T10`. Match sempre por palavra completa.
- **RN-005 — Ordem de execução.** Alterações executam exatamente na ordem da Receita.
- **RN-006 — Remoção = vazio + colapso.** Remover substitui por vazio; linha que fica totalmente vazia é eliminada.
- **RN-007 — Renomeação isolada.** Renomear muda só o nome; conteúdo e extensão permanecem.
- **RN-008 — Conflito.** Existe conflito quando o mesmo código recebe destinos diferentes dentro do mesmo programa. Conflito bloqueia publicação.
- **RN-009 — Nomes duplicados proibidos.** Não é permitido sobrescrever arquivos, criar colisões ou gerar nomes repetidos.
- **RN-010 — Alterações órfãs.** Alteração sem programa bloqueia a publicação; deve ser corrigida ou removida.
- **RN-011 — Compatibilidade.** Configurações antigas continuam funcionando. (PR-11)
- **RN-012 — Escopo compartilhado.** A seleção de programas é compartilhada entre edição e verificação em lote.
- **RN-013 — Detecção de alteração externa.** O editor detecta mudança feita por outro programa no arquivo aberto e oferece recarregamento seguro.

---

## 12. Considerações de Domínio CNC (Contrato Técnico)

> **🔴 Seção crítica.** Esta é a camada que faltava no documento original e onde mora a maior parte do risco de bug. É o **contrato de parsing e I/O** que a engine deve honrar. Tudo aqui vira teste.

### 12.1 Modelo do arquivo CNC

- Um Programa é **texto plano**, organizado em **blocos** (linhas).
- Um bloco contém, em qualquer combinação: número de bloco opcional (`N…`), zero ou mais **palavras**, e/ou um **comentário**.
- Uma **palavra** = endereço (letra A–Z) + valor (numérico, com sinal e ponto decimal opcionais). Ex: `G01`, `X-12.5`, `S2000`, `M09`.

### 12.2 Tokenização e Borda CNC (a regra que mais causa bug)

- O match de código DEVE ser por **palavra completa**, considerando o endereço + valor como uma unidade. (RN-004)
- Cuidados obrigatórios na tokenização:
  - **Zeros à esquerda:** decidir e documentar se `M9`, `M09` e `M009` são equivalentes. **Padrão canônico:** tratar como distintos por padrão (match literal), com opção futura de normalização. → registrar em QA se mudar.
  - **Decimais:** `G1` ≠ `G1.0` em texto literal; documentar comportamento.
  - **Limites de palavra:** o caractere seguinte/anterior ao código alvo não pode ser dígito nem fazer parte da mesma palavra. `M09` não casa dentro de `M091`.
  - **Múltiplas palavras por linha:** um bloco pode ter `G01 X10 Y20 M09` — a edição atinge só a palavra alvo.
- **🔴 Comentários:** por padrão, busca/edição **não** deve alterar texto dentro de comentários, salvo opção explícita. Decisão registrada em QA-02.

### 12.3 Dialetos / Controladores

| Dialeto | Comentário | Marcador | Notas |
|---------|-----------|----------|-------|
| **Fanuc / ISO** | `( … )` | `%` início/fim | Foco do MVP (predominante em moldes no Brasil). |
| **Siemens (Sinumerik)** | `;` até fim da linha | — | EOL e comentário diferentes. |
| **Heidenhain** | bloco/sintaxe próprios | — | Conversacional; suporte futuro. |
| **Mazak / Haas / Mitsubishi / Fagor / Okuma** | variações | variações | Suporte futuro; engine deve ser parametrizável por dialeto. |

- **MVP:** suportar **Fanuc/ISO** plenamente. A engine DEVE ser parametrizável por dialeto (regra de comentário, marcador) para evolução, sem reescrita do núcleo.

### 12.4 Encoding e EOL

- Detectar encoding na leitura (ASCII/ISO-8859-1/UTF-8). Tratar **BOM** explicitamente — BOM indevido pode quebrar o leitor do controlador; documentar política de preservação/remoção.
- Detectar EOL na leitura e **preservar** na gravação. (RNF-FID-02)
- Qualquer normalização (encoding/EOL) é **opcional e explícita**, nunca silenciosa.

### 12.5 Extensões reconhecidas

Reconhecer (lista não exaustiva, configurável): `.nc`, `.tap`, `.cnc`, `.eia`, `.iso`, `.min`, `.mpf`, `.spf`, `.h`, `.gcode`, `.txt`, **e arquivos sem extensão**. A ausência de extensão NÃO impede o processamento.

### 12.6 Marcadores de programa (`%`)

Em Fanuc/ISO, `%` delimita início/fim. A engine DEVE preservá-los e não confundi-los com conteúdo editável.

### 12.7 Gravação atômica (resumo operacional)

`ler → editar em memória → escrever em arquivo .tmp → fsync → renomear sobre o original`. Com backup prévio do lote. (RNF-CONF-01/02)

---

## 13. Casos de Uso e Máquinas de Estado

### 13.1 UC-01 — Padronizar lote (caso central)

```
Ator: Programador (P2)
1. Seleciona pasta com 200 programas         [Escopo]
2. Cria Alteração: substituir M30 → M99      [Alteração 1]
3. Cria Alteração: inserir cabeçalho no topo [Alteração 2]
4. Ordena a Receita (1 depois 2)
5. Confere (dry-run) → revisa contagens reais
6. Publica → backup + gravação atômica + histórico
Resultado: 200 arquivos padronizados, conferidos, reversíveis.
```

### 13.2 Máquina de estado da Receita

```
[CONFIGURANDO] --(toda alteração VÁLIDA)--> [CONFERÍVEL]
[CONFERÍVEL]   --(usuário confere)-------->  [CONFERIDA]
[CONFERIDA]    --(usuário edita algo)----->  [CONFIGURANDO]   (invalida conferência)
[CONFERIDA]    --(usuário confirma)------->  [PUBLICANDO]
[PUBLICANDO]   --(sucesso)---------------->  [PUBLICADA]
[PUBLICANDO]   --(falha parcial)---------->  [ERRO] (relatório por arquivo)
qualquer estado --(órfã/conflito)--------->  publicação BLOQUEADA
```

> **🔴 Invariante de segurança.** Sair de `CONFERIDA` por edição **sempre** invalida a conferência: não se publica algo que não foi conferido naquele exato estado. (PR-06)

---

## 14. Edge Cases e Tratamento de Erros

| ID | Situação | Comportamento esperado |
|----|----------|------------------------|
| EC-01 | Arquivo somente-leitura / sem permissão | Pular, reportar no relatório por arquivo, não abortar o lote inteiro. (RNF-CONF-03) |
| EC-02 | Arquivo aberto/bloqueado por outro processo | Reportar como falha de gravação; manter original intacto. |
| EC-03 | Arquivo vazio (0 byte) | Tratar como válido; nenhuma ocorrência; sem erro. |
| EC-04 | Programa enorme (vários MB) | Processar sem travar UI; sem estourar memória. (RNF-PERF) |
| EC-05 | Encoding desconhecido / bytes inválidos | Avisar, oferecer leitura por fallback, nunca corromper na gravação. |
| EC-06 | Código alvo inexistente em um arquivo | Conferência reporta 0 ocorrências; arquivo não é tocado na publicação. |
| EC-07 | Substituição resulta em nenhuma mudança real | Não gravar o arquivo (sem mudança = sem escrita). (RF-005) |
| EC-08 | Renomeação gera colisão | Bloquear, listar colisões, exigir resolução. (RN-009) |
| EC-09 | Conflito de destinos na Receita | Bloquear publicação, apontar alteração/código. (RN-008) |
| EC-10 | Falta de espaço em disco / falha no rename | Abortar gravação daquele arquivo, manter original e .tmp removível; reportar. |
| EC-11 | Alteração externa durante edição de arquivo único | Avisar e oferecer recarregar. (RN-013) |

---

## 15. Arquitetura de Referência

> Recomendação técnica. Decisões marcadas com ⚙️ ficam em aberto até confirmação (seção 19).

### 15.1 Camadas (separação obrigatória)

```
┌─────────────────────────────────────────────┐
│ Apresentação (UI)                            │  React + componentes
│  - telas, formulários, feedback de estado    │
├─────────────────────────────────────────────┤
│ Aplicação (orquestração)                     │  casos de uso, Receita,
│  - monta Receita, dispara conferir/publicar  │  máquina de estado
├─────────────────────────────────────────────┤
│ 🔴 Domínio (Engine CNC) — o coração          │  TypeScript puro,
│  - tokenização, borda CNC, substituir/       │  SEM dependência de UI,
│    inserir/remover/renomear, conferência     │  100% testável
├─────────────────────────────────────────────┤
│ Infraestrutura (I/O)                         │  leitura/gravação atômica,
│  - arquivos, encoding/EOL, backup, histórico │  persistência local
└─────────────────────────────────────────────┘
```

- **🔴 Princípio arquitetural central:** a **Engine CNC** (camada de domínio) é uma biblioteca pura, sem `import` de Electron/React/Node-fs. Ela recebe **texto** e devolve **texto + relatório**. Isso permite testar todas as RNs (seção 11) e o contrato de domínio (seção 12) isoladamente, e é o que torna o documento "executável" no sentido SDD.

### 15.2 Stack sugerido ⚙️
- **Desktop:** Electron (alinhado ao seu histórico). Processamento pesado no **processo principal** ou **worker**, nunca no renderer (RNF-PERF-01).
- **UI:** React + TypeScript estrito.
- **Engine de domínio:** TypeScript puro, pacote separado/módulo isolado.
- **Persistência local:** arquivo/SQLite local para histórico e configurações ⚙️.

---

## 16. Métricas de Sucesso

> Tornadas mensuráveis (SMART) sempre que possível.

| ID | Métrica | Alvo |
|----|---------|------|
| M-01 | Redução do tempo de preparação de um lote vs. manual | ≥ 80% (medir baseline manual em ≥ 3 jobs reais) |
| M-02 | Edições manuais arquivo-a-arquivo eliminadas | 0 para tarefas em lote suportadas |
| M-03 | Erros de programação por publicação em lote | 0 corrupções; falhas isoladas 100% reportadas |
| M-04 | Retrabalho pós-publicação | Redução medida por job (registrar no histórico) |
| M-05 | Padronização | 100% dos arquivos do escopo passam na verificação após preparação |
| M-06 | Confiança operacional | Toda publicação tem backup recuperável |

Direcionadores qualitativos: redução de quebra de ferramenta, colisão e parada de máquina (indiretos, observar via M-03/M-04).

---

## 17. Riscos e Mitigações

| ID | Risco | Impacto | Mitigação |
|----|-------|---------|-----------|
| R-01 | Corrupção de arquivo de produção na gravação | 🔴 Crítico | Gravação atômica + backup obrigatório (RNF-CONF). |
| R-02 | Match incorreto por borda CNC (`M09`/`M091`) | 🔴 Crítico | RN-004 com bateria de testes dedicada (seção 12.2). |
| R-03 | Perda de fidelidade (encoding/EOL trocados) | Alto | RNF-FID + testes de round-trip byte a byte. |
| R-04 | UI trava em lote grande | Médio | Processamento fora da UI + progresso (RNF-PERF). |
| R-05 | Diversidade de dialetos subestimada | Médio | MVP só Fanuc/ISO; engine parametrizável por dialeto. |
| R-06 | Publicar sem conferir (erro humano) | Alto | Máquina de estado invalida conferência ao editar (13.2). |
| R-07 | Escopo do produto inflar (visão ampla) | Médio | Não-Objetivos (seção 2) + roadmap faseado (seção 7). |

---

## 18. Premissas e Restrições

**Premissas**
- **PREM-01** — Usuário-alvo conhece usinagem, não necessariamente software.
- **PREM-02** — Programas-alvo são texto plano (não Mazatrol binário, não formatos proprietários binários no MVP).
- **PREM-03** — Ambiente é Windows local, monousuário.

**Restrições**
- **REST-01** — Sem dependência de servidor/nuvem (RNF-PORT-01).
- **REST-02** — Sem transmissão de programa à máquina (NO-01).
- **REST-03** — MVP cobre apenas prioridades 1 e 2.

---

## 19. Questões em Aberto

> Decisões pendentes que **devem** ser resolvidas e refletidas aqui antes de virarem código.

- **QA-01** — Normalização de zeros à esquerda (`M9` ≡ `M09`?): manter literal por padrão. Confirmar se haverá opção de equivalência. *(Status: proposto literal.)*
- **QA-02** — Busca/edição dentro de comentários: padrão = ignorar comentários. Confirmar opção de incluir. *(Status: proposto ignorar.)*
- **QA-03** — Política de BOM: preservar ou remover por padrão? *(Status: a decidir.)*
- **QA-04** — Persistência (arquivo JSON vs. SQLite) para histórico/configurações. *(Status: a decidir — ⚙️.)*
- **QA-05** — FlowNC é produto novo ou evolução do ToolOptimizer/Fênix? Definir relação e reúso de código. *(Status: a confirmar.)*
- **QA-06** — Estratégia de retenção/limite de backups (espaço em disco). *(Status: a decidir.)*

---

## 20. Rastreabilidade

> Liga requisitos ↔ regras ↔ princípios. Permite verificar cobertura e impacto de mudanças.

| Funcional | Regra(s) | Princípio(s) | Não-funcional |
|-----------|----------|--------------|---------------|
| RF-003/006 (conferir/publicar) | RN-001, RN-003 | PR-05, PR-06 | RNF-CONF, RNF-TEST |
| RF-020/040/041 (substituir/remover) | RN-004, RN-006 | PR-10 | RNF-FID |
| RF-050–053 (renomear) | RN-007, RN-009 | PR-03 | RNF-CONF |
| RF-004 (bloqueios) | RN-008, RN-010 | PR-02 | — |
| RF-011/012 (escopo) | RN-012 | PR-08 | RNF-UX |
| RF-060–064 (verificação) | RN-002 | PR-01, PR-06 | RNF-PERF |
| RF-070–073 (editor) | RN-013 | PR-04 | RNF-FID |
| Seção 12 (domínio CNC) | RN-004, RN-006 | PR-07, PR-10 | RNF-FID, RNF-TEST |

---

## 21. Apêndices

### Apêndice A — Como usar este documento com Claude Code (workflow SDD)

1. **Constituição primeiro.** Cole a seção 8 + seção 3 (glossário) como contexto permanente do agente (ex: em `CLAUDE.md` do projeto).
2. **Spec por feature.** Para implementar um módulo, alimente só a seção de RFs correspondente + as RNs/EC ligadas (use a tabela de rastreabilidade, seção 20). Não cole o documento inteiro — economia de contexto.
3. **Critérios viram testes.** Cada `Dado/Quando/Então` e cada RN vira teste automatizado na Engine de Domínio (RNF-TEST-01) **antes** de implementar.
4. **Documento vivo.** Mudou requisito? Edite **aqui** primeiro, suba a versão (seção 22), depois gere código. O documento é a verdade; o código é o "last mile".
5. **Ordem de construção.** Siga o fatiamento da seção 7.1 (v0.1 engine → … → v1.0).

### Apêndice B — Convenções de ID
`RF-` requisito funcional · `RNF-` não-funcional · `RN-` regra de negócio · `PR-` princípio · `NO-` não-objetivo · `EC-` edge case · `UC-` caso de uso · `M-` métrica · `R-` risco · `PREM-/REST-` premissa/restrição · `QA-` questão em aberto.

### Apêndice C — Resumo canônico (uma frase)
> O FlowNC é uma plataforma de produtividade CNC que substitui edição e auditoria manuais por **operações em lote configuráveis, conferidas antes de gravar e publicadas com gravação atômica**, sobre um núcleo de domínio que respeita a borda CNC e a fidelidade do arquivo — evoluindo no futuro para edição, verificação, simulação, conversão e consulta técnica unificadas.

---

## 22. Changelog

| Data | Versão | Mudança | Autor |
|------|--------|---------|-------|
| 22/06/2026 | 2.0.0 | Reestruturação SDD: metadados, não-objetivos, glossário, personas, modelo de domínio, constituição, RFs em EARS com IDs e critérios, RNFs, contrato de domínio CNC (encoding/dialetos/tokenização/gravação atômica), casos de uso + máquina de estado, edge cases, arquitetura de referência, métricas SMART, riscos, premissas, questões em aberto, rastreabilidade, apêndices. | Mestre |
| — | 1.0.0 | Documento canônico consolidado original. | Mestre |
