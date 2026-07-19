# MANUAL DE PROGRAMAÇÃO — Heidenhain CNC (ISO/DIN)

> **CONTROLE NUMÉRICO COMPUTADORIZADO**
> Dr. Johannes Heidenhain GmbH · Centros de Usinagem
>
> **Referência Técnica Completa (Linguagem ISO/DIN 66025)**
>
> **Compatível com:** iTNC 530 · TNC 620 · TNC 640
> Fresadoras CNC · Centros de Usinagem de 3 a 5 Eixos
>
> *Versão 1.0 · Português Brasileiro*

---

## Sumário

1. [Introdução ao Controle Heidenhain (Modo ISO)](#1-introdução-ao-controle-heidenhain)
2. [Estrutura do Programa e Regras de Sintaxe](#2-estrutura-do-programa-e-regras-de-sintaxe)
3. [Códigos G — Referência Completa (Movimentação)](#3-códigos-g--referência-completa)
4. [Códigos M — Funções Auxiliares](#4-códigos-m--funções-auxiliares)
5. [Sistemas de Coordenadas e Presets](#5-sistemas-de-coordenadas-e-presets)
6. [Compensações de Ferramentas](#6-compensações-de-ferramentas)
7. [Ciclos Fixos de Usinagem (G200+)](#7-ciclos-fixos-de-usinagem-g200)
8. [Subprogramas (G98 / L)](#8-subprogramas)
9. [Exemplos de Programas Completos](#9-exemplos-de-programas-completos)

---

# 1. Introdução ao Controle Heidenhain

A Heidenhain é famosa por sua linguagem conversacional proprietária extremamente eficiente chamada **Klartext (texto claro)**. Programas Klartext possuem extensão `.H`. No entanto, todos os comandos TNC/iTNC possuem a capacidade robusta de ler e executar código ISO padrão (DIN 66025). Programas ISO para Heidenhain possuem a extensão **`.I`**.
Este manual documenta o uso dos comandos ISO padrão no ambiente Heidenhain, sendo o caminho mais seguro para transição de programas G-Code padrão (como Fanuc/Haas) para máquinas Heidenhain.

## 1.1 Características Únicas no Modo ISO

- **Extensão de Arquivo:** Sempre utilize `.I` para arquivos ISO (ex: `PECA1.I`). O controle não reconhecerá o código G caso o arquivo seja criado como `.H`.
- **Formatação Automática:** O comando da máquina formata o bloco ISO em colunas para facilitar a leitura.
- **Ciclos Numerados:** Em vez de G81, G83, o Heidenhain moderno ISO chama os ciclos nativos através de chamadas G com numerações mais altas (G200 para furação, etc.), correspondentes aos ciclos Klartext (Cycle 200, Cycle 203, etc.).
- **Tabela de Presets:** Substitui o clássico G54/G55.

---

# 2. Estrutura do Programa e Regras de Sintaxe

O início e o fim de um programa Heidenhain no padrão ISO devem possuir blocos de declaração de programa.

**Exemplo de Estrutura de Programa (ISO `.I`)**

```gcode
%PECA1 G71 (INICIO DO PROGRAMA EM MILIMETROS - G71)
N10 G30 G17 X+0 Y+0 Z-50 (DEFINICAO DO BLOCO BRUTO MINIMO)
N20 G31 G90 X+100 Y+100 Z+0 (DEFINICAO DO BLOCO BRUTO MAXIMO)
N30 T1 G17 S3000 (CHAMADA DE FERRAMENTA T1, EIXO Z / G17)
N40 G00 G40 G90 Z+100 (RECUO DE SEGURANÇA)
N50 X+0 Y+0 M3
N60 Z+2 M8
N70 G01 Z-5 F200
  ...
N900 G00 Z+100 M9
N910 M30
N99999999 %PECA1 G71 (FIM DO PROGRAMA)
```

## 2.1 Regras Específicas

- A primeira e a última linha levam o caractere `%`, seguido do nome do programa e a unidade de medida (G71=mm, G70=pol).
- **G30/G31:** Definem o *BLK FORM* (Bloco Bruto), utilizado apenas para a simulação gráfica na máquina, sem impacto na usinagem real.
- Sinais `+` e `-` são explícitos em Heidenhain. Não é estritamente obrigatório escrever X+10, mas o controle exibe assim nativamente.
- Omitir o ponto decimal: No Heidenhain `X10` é lido como `X10.0mm`. Não há leitura em mícrons como falha padrão Fanuc.

---

# 3. Códigos G — Referência Completa

Os códigos de movimento são os clássicos ISO 66025.

| Código G | Função |
|---|---|
| G00 | Posicionamento rápido (Avanço FMAX) |
| G01 | Interpolação linear |
| G02 | Interpolação circular CW (horário) |
| G03 | Interpolação circular CCW (anti-horário) |
| G04 | Pausa (Dwell). Ex: `G04 F2.0` (Pausa de 2 segundos) |
| G17 | Eixo da ferramenta Z (Plano XY) |
| G18 | Eixo da ferramenta Y (Plano ZX) |
| G19 | Eixo da ferramenta X (Plano YZ) |
| G40 | Cancelamento de Compensação de Raio |
| G41 / G42 | Compensação de Raio Esquerda / Direita |
| G54 | Chamada de Preset (Zero Peça) / Origem |
| G70 / G71 | Sistema de polegadas / Milímetros (Usado no `%` do programa) |
| G90 | Coordenadas Absolutas |
| G91 | Coordenadas Incrementais |

*Heidenhain ISO não requer (e frequentemente não suporta de forma idêntica) códigos como G43 para comprimento. O comprimento e raio da ferramenta são chamados automaticamente pela instrução **T**.*

---

# 4. Códigos M — Funções Auxiliares

Os códigos M são os clássicos do mercado, com algumas adições Heidenhain:

| Código M | Função |
|---|---|
| M00 / M01 | Parada Programada / Opcional |
| M02 / M30 | Fim do programa |
| M03 / M04 | Rotação do spindle CW / CCW |
| M05 | Parada do spindle |
| M06 | Troca de ferramenta (Normalmente embutido na chamada T, mas necessário fisicamente para o PLC em algumas máquinas) |
| M08 / M09 | Liga / Desliga refrigeração |
| M91 | Movimento relativo ao zero da máquina (Usado para recuo) |
| M92 | Movimento relativo a um ponto de referência definido no PLC |
| M128 | Função especial: Manutenção da ponta da ferramenta em usinagem 5-eixos (TCPM) |

---

# 5. Sistemas de Coordenadas e Presets

O conceito de G54, G55 na Heidenhain é ligeiramente diferente devido à moderna Tabela de Presets.

## 5.1 Chamada de Preset (Origem)
A maneira atual em Heidenhain ISO de definir a origem (Work Offset) não é enviando o comando isolado `G54` em um bloco e esperar que mude (como no Fanuc). A ativação deve buscar o número da linha da Tabela de Preset.

Dependendo da idade do comando, usa-se o Ciclo 247:
```gcode
G247 P01 1 (Onde P01 é a linha do número do Preset desejado, ex: 1 seria equivalente à origem principal)
```
Em TNCs antigos usando o G54:
```gcode
G54 X0 Y0 Z0 (Ativa o offset armazenado, comportando-se diferente do Fanuc)
```

## 5.2 Recuo para o Zero de Máquina
O G28 G91 não é usado na Heidenhain. Para mandar um eixo ao home (referência da máquina, sem bater na peça):
```gcode
G00 G90 Z+250 M91
```
(O `M91` instrui o controle a tratar aquela coordenada Z250 a partir da coordenada bruta do encoder de máquina, ignorando o Preset da peça).

---

# 6. Compensações de Ferramentas

Na Heidenhain (mesmo em modo ISO), não programamos G43 ou H1. A tabela de ferramentas centraliza TUDO.

## 6.1 Chamada da Ferramenta e Comprimento
```gcode
N10 T1 G17 S3000
```
Isso ativa a Ferramenta 1, diz que ela usina pelo plano G17 (fresará perpendicular em Z) e aplica seu Rotação (3000). A compensação de **comprimento (Altura) é ativada AUTOMATICAMENTE** nesse exato momento, sem necessidade de G43 H1.

## 6.2 Compensação de Raio de Corte
Feito com G41 e G42 da mesma maneira universal:
```gcode
N50 G41 G01 X+10 Y+10 F500 (Liga a compensação baseada no Raio Lançado na Tool Table para T1)
...
N80 G40 G01 X-10 Y-10 (Cancela)
```

---

# 7. Ciclos Fixos de Usinagem (G200+)

Na Heidenhain moderna, programar os antigos G81/G83 ISO foi superado pela transcrição dos ciclos Def nativos para o modo ISO.

Eles começam com a numeração correspondente:
- **G200:** Furação Simples (Furação Universal)
- **G203:** Furação Profunda Pica-Pau Universal
- **G206:** Roscamento Rígido
- **G251 a G254:** Bolsões e Ilhas circulares e retangulares.

### 7.1 Exemplo: Ciclo 200 de Furação em ISO

A definição do ciclo é programada primeiro, depois ele é chamado sobre os pontos (usando M99 ou G79).

```gcode
N40 G200 P01 2 (Set up clearance = 2mm seguranca)
         P02 -20 (Depth = -20mm)
         P03 150 (Feed rate para furar)
         P04 0   (Dwell no fundo)
         P05 0   (Z da superfície da peça)
         P06 50  (Z de recuo / clearance height)
N50 G00 X+20 Y+20
N60 M99 (M99 chama o ciclo na posição atual!)
N70 X+50 Y+20
N80 M99 (Chama novamente)
```
*(No Heidenhain, a chamada de ciclo ativo ocorre com M99 no bloco da coordenada, ou com CYCL CALL)*.

---

# 8. Subprogramas

## 8.1 Labels (Rótulos de Repetição)
Heidenhain ISO utiliza o conceito de Labels (L) no lugar de números de arquivo independentes quando se trata do mesmo arquivo.
- **G98 L1:** Define o Início de um Label 1.
- **G98 L0:** Define o Fim do Label.
- **L1,0:** Chama o Label 1, repete 0 vezes adicionais (roda 1 vez).
- **L1,3:** Chama o Label 1 e o repete 3 vezes.

**Exemplo Subprograma Local:**
```gcode
N10 G00 Z+50
N20 L1,0 (Chama Subprograma L1)
N30 G00 Z+100
N40 M30 (Fim do programa principal)

N50 G98 L1 (Inicio do Sub L1)
N60 G01 Z-5 F200
N70 G01 X+50
N80 G98 L0 (Fim do Sub L1, retorna)
```

---

# 9. Exemplos de Programas Completos

## Exemplo: Furação Básica Heidenhain ISO

```gcode
%FURACAO_ISO G71
N10 G30 G17 X+0 Y+0 Z-20
N20 G31 G90 X+100 Y+100 Z+0
N30 T1 G17 S2500 (BROCA DE CENTRO)
N40 G00 G40 G90 Z+100
N50 X+25 Y+25 M3
N60 G200 P01 2 P02 -5 P03 150 P04 0 P05 0 P06 50 (DEFINE CICLO DE FURACAO)
N70 M99 (EXECUTA CICLO EM X25 Y25)
N80 G00 X+75 Y+25
N90 M99 (EXECUTA CICLO EM X75 Y25)
N100 G00 Z+100 M9
N110 M30
N99999 %FURACAO_ISO G71
```
