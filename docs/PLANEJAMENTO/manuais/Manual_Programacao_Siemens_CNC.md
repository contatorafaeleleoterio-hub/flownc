# MANUAL DE PROGRAMAÇÃO — Siemens CNC

> **CONTROLE NUMÉRICO COMPUTADORIZADO**
> Siemens Sinumerik · Centros de Usinagem
>
> **Referência Técnica Completa**
>
> **Compatível com:** Sinumerik 840D · Sinumerik 828D · Sinumerik ONE
> Fresadoras CNC · Centros de Usinagem Vertical e Horizontal
>
> *Versão 1.0 · Português Brasileiro*

---

## Sumário

1. [Introdução ao Controle Siemens](#1-introdução-ao-controle-siemens)
2. [Códigos G — Referência Completa](#2-códigos-g--referência-completa)
3. [Códigos M — Funções Auxiliares](#3-códigos-m--funções-auxiliares)
4. [Sistemas de Coordenadas e Frames](#4-sistemas-de-coordenadas-e-frames)
5. [Compensações de Ferramentas](#5-compensações-de-ferramentas)
6. [Ciclos Fixos de Usinagem (Standard Cycles)](#6-ciclos-fixos-de-usinagem)
7. [Subprogramas e Variáveis R](#7-subprogramas-e-variáveis-r)
8. [Estruturas de Controle Avançadas](#8-estruturas-de-controle-avançadas)
9. [Exemplos de Programas Completos](#9-exemplos-de-programas-completos)

---

# 1. Introdução ao Controle Siemens

A linha **Sinumerik** da Siemens (especialmente o 840D sl e o 828D) é reconhecida mundialmente pela sua extrema flexibilidade e capacidade de lidar com cinemáticas complexas (até 5 ou mais eixos). A linguagem de programação ISO base da Siemens possui semelhanças com o Fanuc (DIN 66025), mas se destaca pela sua própria linguagem de alto nível (Advanced Surface, comandos em inglês legíveis, controle de fluxo e frames programáveis).

## 1.1 Características Únicas

- **Nomes de Variáveis:** Uso extensivo de texto ao invés de números (ex: `CYCLE83` em vez de `G83`).
- **Frames Programáveis:** Comandos poderosos para rotação e translação de coordenadas em tempo real (`TRANS`, `ROT`).
- **Variáveis R:** Utilização de parâmetros do tipo `R1`, `R2`, em vez das variáveis `#100` do padrão Fanuc.
- **Linguagem de Alto Nível:** Suporte nativo a `IF/ELSE`, `WHILE`, `FOR`, sem a necessidade de sintaxe de Macro B pesada.

## 1.2 Estrutura Geral de um Programa

No Siemens, o programa não exige o caractere `O` seguido de 4 números. Ele pode ter um nome de arquivo textual livre, terminando na extensão `.MPF` (Main Program File) ou `.SPF` (Sub Program File).

**Exemplo de Estrutura de Programa**

```gcode
; Nome do Arquivo: FLANGE_DIANTEIRA.MPF
; --- CABEÇALHO ---
N10 G17 G54 G71 G90 G94 ; Inicialização (G71 = métrico em Siemens)
N20 T="FRESA_TOPO_12"   ; Ferramenta chamada pelo nome!
N30 M6                  ; Troca de ferramenta
N40 S3000 M3            ; Spindle 3000 RPM, giro CW
N50 D1                  ; Ativar corretor de ferramenta (offset)
N60 G0 X0 Y0            ; Posicionar rápido
N70 Z50                 ; Aproximação Z
N80 G1 Z-5 F300         ; Avanço de usinagem
  ...
N990 G0 Z100
N999 M30                ; Fim do programa
```

## 1.3 Regras de Sintaxe

- **Comentários:** O caractere `;` (ponto e vírgula) indica o início de um comentário em linha.
- **Nome de Ferramentas:** Ferramentas podem ser chamadas por número (ex: `T1`) ou nome (ex: `T="FRESA"`).
- **Blocos N:** Os números de linha (ex: `N10`) são totalmente opcionais.
- Omitir o ponto decimal de um número inteiro pode ou não gerar conversão, dependendo do parâmetro da máquina. É uma boa prática usá-lo (`X10.` ou `X10.0`).

---

# 2. Códigos G — Referência Completa

Muitos códigos G padrão (G0, G1, G2, G3) têm o mesmo comportamento que no padrão ISO genérico, mas há códigos específicos da Siemens para modos e unidades.

## 2.1 Códigos G de Movimento

| Código G | Função |
|---|---|
| G0 | Posicionamento rápido |
| G1 | Interpolação linear |
| G2 | Interpolação circular CW (horário) |
| G3 | Interpolação circular CCW (anti-horário) |
| CIP | Interpolação circular através de 3 pontos intermediários |
| G4 | Tempo de espera (Dwell). Ex: `G4 F2.0` (pausa 2 segundos) |
| G33 | Roscamento com passo constante |

## 2.2 Seleção de Planos e Unidades

| Código G | Função | Equivalente Fanuc |
|---|---|---|
| G17 | Plano XY | G17 |
| G18 | Plano ZX | G18 |
| G19 | Plano YZ | G19 |
| G70 | Sistema Imperial (Polegadas) | G20 |
| G71 | Sistema Métrico (Milímetros) | G21 |
| G90 | Coordenadas absolutas | G90 |
| G91 | Coordenadas incrementais | G91 |

## 2.3 Movimentos Específicos e Avançados

| Código G | Função |
|---|---|
| G153 | Supressão de todos os frames (movimento na coordenada de máquina básica) |
| SUPA | Movimento em coordenadas de máquina sem offsets, mas para num bloco final (semelhante ao G53) |
| G93 | Avanço inverso (1/t) |
| G94 | Avanço em mm/min (padrão fresamento) |
| G95 | Avanço em mm/rot |

---

# 3. Códigos M — Funções Auxiliares

| Código M | Função |
|---|---|
| M0 | Parada programada |
| M1 | Parada opcional |
| M2 | Fim de programa |
| M3 | Rotação do spindle sentido horário (CW) |
| M4 | Rotação do spindle sentido anti-horário (CCW) |
| M5 | Parada do spindle |
| M6 | Troca de ferramenta |
| M8 | Liga refrigeração |
| M9 | Desliga refrigeração |
| M19 | Posicionamento exato (orientação) do spindle |
| M30 | Fim de programa e retorno ao início |

*(Nota: Alguns códigos de refrigeração como M7 ou refrigeração interna variam conforme o fabricante da máquina, usualmente entre M7, M8, M50, etc.)*

---

# 4. Sistemas de Coordenadas e Frames

O diferencial da Siemens é o conceito de **Frames**. Ao invés de apenas alternar G54/G55, é possível deslocar e girar matematicamente as coordenadas livremente.

## 4.1 Coordenadas de Trabalho

- **G54 a G59:** Offsets padrão.
- **G505 a G599:** Offsets adicionais, caso disponíveis (semelhantes ao G54.1 Px).

## 4.2 Comandos de Frames (TRANS, ROT, SCALE)

Esses comandos podem criar origens e planos temporários de forma simples.

- **TRANS:** Translada a origem atual de forma absoluta em relação ao G54 ativo.
- **ATRANS:** Translada de forma aditiva/incremental sobre a origem atual.
- **ROT:** Rotação do sistema absoluto (em Z, Y ou X).
- **AROT:** Rotação aditiva.

**Exemplo de Frame:**

```gcode
G54               ; Ativa WCS básico
TRANS X50 Y50     ; Desloca origem para 50,50 absolutos (substitui anterior)
AROT Z45          ; Rotaciona o plano XY em 45 graus a partir da translação
... (usinagem)
TRANS             ; Um TRANS sem argumentos cancela todas as transformações (volta ao G54 puro)
```

---

# 5. Compensações de Ferramentas

No Siemens, as ferramentas costumam usar a chamada D (Data/Edge) para ativar simultaneamente os dados de comprimento e raio (Edge 1, Edge 2...). O número `H` não é usado nativamente como no Fanuc para o comprimento.

## 5.1 Compensação de Comprimento e Ativação

A instrução de ativação do corretor é **D**.
Para a maioria das ferramentas, usa-se `D1` (aresta principal).

```gcode
T="Fresa_Ø10"
M6
D1              ; Ativa imediatamente o comprimento e raio do corretor 1 da fresa chamada
G0 Z50
```

Se D for 0 (`D0`), a compensação é cancelada.

## 5.2 Compensação de Raio de Fresa (Corte)

Para fazer percursos compensados (G41/G42), utiliza-se o corretor D ativo.

- **G40:** Cancela compensação de raio.
- **G41:** Compensação à esquerda do perfil.
- **G42:** Compensação à direita do perfil.

```gcode
G41 G1 X10 Y10 F500 ; Início da compensação em avanço de usinagem
G1 X100 Y10
...
G40 G1 X0 Y0        ; Encerramento
```

---

# 6. Ciclos Fixos de Usinagem

Na Siemens, os ciclos fixos não utilizam G81, G83, etc. como códigos isolados. Em vez disso, utilizam-se chamadas a subprogramas nativos do sistema chamados `CYCLE`.

## 6.1 Sintaxe de Ciclos

Os ciclos da Siemens são passados com parâmetros exatos e separados por vírgula. Caso falte um parâmetro opcional, ele pode ser deixado vazio.

- **CYCLE81:** Furação simples / centragem.
- **CYCLE82:** Furação com tempo de espera (Dwell) no fundo.
- **CYCLE83:** Furação profunda com pica-pau (pecking).
- **CYCLE84:** Roscamento rígido.
- **CYCLE85:** Mandrilamento I.
- **CYCLE800:** Ciclo nativo avançado para inclinação de plano de usinagem (Swivel).

**Exemplo: CYCLE81 (Centragem)**

```gcode
; Parâmetros típicos (simplificado): CYCLE81(RTP, RFP, SDIS, DP, DPR)
; RTP = Return Plane (Plano de Retração Absoluto)
; RFP = Reference Plane (Plano de Referência/Superfície da Peça)
; SDIS = Safety Distance (Distância de segurança)
; DP = Final depth (Profundidade absoluta)

G0 X20 Y20 Z50
CYCLE81(50, 0, 2, -5, ) ; Z recolhe em 50, zero em 0, segurança em Z2, fura até Z-5
X50 Y20                 ; Chamada modal (MCALL) pode ser usada para repetir em outras posições.
```

## 6.2 Chamada Modal (MCALL)

Para que um ciclo Siemens seja executado em todas as coordenadas de um caminho, ele precisa ser chamado como Modal (similar ao comportamento padrão G81).

```gcode
MCALL CYCLE81(50, 0, 2, -10) ; Liga ciclo modal
X10 Y10
X20 Y20
X30 Y30
MCALL                       ; MCALL sem argumentos cancela o ciclo (equivalente ao G80)
```

---

# 7. Subprogramas e Variáveis R

## 7.1 Subprogramas

- Um subprograma na Siemens é geralmente um arquivo salvo no diretório de subprogramas com extensão `.SPF`.
- Ele é invocado pelo simples fato de chamar o nome do arquivo, sem usar `M98`.

```gcode
; Arquivo principal MPF
G0 X0 Y0
MEU_PERFIL_SPF ; Chama o subprograma cujo arquivo seja MEU_PERFIL_SPF.SPF
G0 Z100
M30
```

Se for dentro do mesmo arquivo, podem-se usar blocos ou lables e chamadas com repetição.

## 7.2 Variáveis (Parâmetros R)

A Siemens usa as variáveis "R" para parâmetros em cálculos matemáticos do usuário (equivalente ao `#` do ISO genérico). Elas vão normalmente de R0 até R299 (ou mais, dependendo da licença/configuração).

```gcode
R1 = 100        ; Atribui valor à variável R1
R2 = 50         ; Atribui valor à variável R2
R3 = R1 / R2    ; Cálculo: 100 / 50 = 2

G0 X=R1 Y=R2    ; Movimentação usa o = antes de puxar o valor da variável. (Vai para X100 Y50)
```

*(Lembrete: Na sintaxe Siemens ISO avançada, usar o sinal de igualdade ao lado da letra do eixo é obrigatório quando o destino é uma variável ou fórmula matemática).*

---

# 8. Estruturas de Controle Avançadas

A linguagem Sinumerik aceita condições sem necessitar do estilo clássico ISO MACRO B.

## 8.1 IF / ELSE

```gcode
IF R1 == 1
   G0 X10
ELSE
   G0 X20
ENDIF
```

## 8.2 FOR

```gcode
FOR R1 = 1 TO 10
   G1 Z=-R1 F100
ENDFOR
```

## 8.3 WHILE

```gcode
R1 = 0
WHILE R1 < 5
   G0 X=R1*10
   R1 = R1 + 1
ENDWHILE
```

---

# 9. Exemplos de Programas Completos

## Exemplo: Furação com Variáveis R

```gcode
; Nome: FURACAO_VAR.MPF
G17 G54 G71 G90 G94
T="BROCA_8"
M6
S2000 M3
D1
G0 X0 Y0
Z50

R10 = 0    ; Início em X0
R11 = 20   ; Distância (Passo em X)
R12 = 5    ; Número de furos

MCALL CYCLE81(50, 0, 2, -15) ; Furo a Z-15

FOR R1 = 1 TO R12
  X=R10 Y0
  R10 = R10 + R11 ; Incrementa o X para o próximo furo
ENDFOR

MCALL ; Cancela o ciclo modal
G0 Z200
M5
M30
```
