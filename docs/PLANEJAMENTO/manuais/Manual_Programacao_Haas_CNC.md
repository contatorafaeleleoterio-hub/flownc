# MANUAL DE PROGRAMAÇÃO — Haas CNC

> **CONTROLE NUMÉRICO COMPUTADORIZADO**
> Haas Automation · Centros de Usinagem
>
> **Referência Técnica Completa**
>
> **Compatível com:** Haas Classic Control · Haas Next Generation Control (NGC)
> Fresadoras CNC · Centros de Usinagem Vertical (VF) e Horizontal (EC)
>
> *Versão 1.0 · Português Brasileiro*

---

## Sumário

1. [Introdução ao Controle Haas](#1-introdução-ao-controle-haas)
2. [Códigos G — Referência Completa](#2-códigos-g--referência-completa)
3. [Códigos M — Funções Auxiliares](#3-códigos-m--funções-auxiliares)
4. [Sistemas de Coordenadas](#4-sistemas-de-coordenadas)
5. [Compensações de Ferramentas](#5-compensações-de-ferramentas)
6. [Ciclos Fixos de Usinagem](#6-ciclos-fixos-de-usinagem)
7. [Subprogramas Locais (M97) e Externos (M98)](#7-subprogramas-locais-m97-e-externos-m98)
8. [Ciclos Específicos Haas (G12/G13)](#8-ciclos-específicos-haas-g12g13)
9. [Exemplos de Programas Completos](#9-exemplos-de-programas-completos)

---

# 1. Introdução ao Controle Haas

O controle Haas é um dos sistemas CNC mais amigáveis e intuitivos do mercado. A linguagem de programação ISO da Haas é quase 100% compatível com a linguagem Fanuc, facilitando a migração de programas. No entanto, a Haas possui extensões exclusivas ("Haasisms") que tornam a programação manual mais rápida e eficiente, como subprogramas locais (M97) e ciclos de fresamento de bolsões (G12/G13).

## 1.1 Características Únicas

- **Compatibilidade Fanuc:** A maioria dos programas Fanuc roda no controle Haas com pouca ou nenhuma alteração.
- **Subprogramas Locais (M97):** Permite chamar uma linha de bloco dentro do próprio arquivo do programa principal como um subprograma, evitando a necessidade de gerenciar múltiplos arquivos.
- **Ciclos de Fresamento Circulares (G12 e G13):** Para usinagem de furos/bolsões circulares de forma rápida, sem depender do CAM ou de muitas linhas de código G02/G03.

## 1.2 Estrutura Geral de um Programa

**Exemplo de Estrutura de Programa**

```gcode
%
O01001 (NOME DO PROGRAMA HAAS)
(MATERIAL: ALUMINIO 6061)
N10 G17 G54 G90 G21
N20 G53 G0 Z0. (MANDAR O EIXO Z PARA O ZERO DE MAQUINA PARA SEGURANÇA)
N30 T1 M6
N40 S4000 M3
N50 G43 Z50. H1
N60 M8
N70 G0 X0. Y0.
N80 G1 Z-5. F250.
  ...
N900 G53 G0 Z0. M9
N910 G53 G0 Y0. (TRAZ A MESA PARA FRENTE)
N920 M30
%
```

## 1.3 Regras de Sintaxe

- **Símbolo de Porcentagem (%):** O primeiro e o último caractere do arquivo no controle Haas deve ser `%`. Geralmente o editor da máquina e a comunicação DNC utilizam esse caractere.
- **Ponto Decimal:** É recomendado (embora a Haas possua o "Setting 162" para ler números sem ponto corretamente, o padrão seguro é sempre colocar ponto).

---

# 2. Códigos G — Referência Completa

Muitos códigos são idênticos ao Fanuc. Destacam-se as particularidades do controle Haas.

## 2.1 Tabela Resumo — Principais Códigos G

| Código G | Função |
|---|---|
| G00 | Posicionamento rápido |
| G01 | Interpolação linear |
| G02 | Interpolação circular CW |
| G03 | Interpolação circular CCW |
| G04 | Pausa (Dwell) |
| G12 | Fresamento circular de cavidade CW (Exclusivo Haas) |
| G13 | Fresamento circular de cavidade CCW (Exclusivo Haas) |
| G17/18/19 | Seleção de plano (XY, ZX, YZ) |
| G20/G21 | Polegadas / Milímetros |
| G28 | Retorno ao zero de máquina (Via ponto intermediário) |
| G40/41/42 | Cancelamento / Compensação de Raio Esquerda / Direita |
| G43 | Compensação de Comprimento de Ferramenta (+) |
| G53 | Posicionamento no Sistema de Coordenada da Máquina (Não Modal) |
| G54-G59 | Offsets de Sistema de Trabalho |
| G70 | Ciclo de furação em arco (Círculo de furos) |
| G71 | Ciclo de furação em arco (Arco de furos) |
| G72 | Furos ao longo de um ângulo |
| G81/G83 | Furação Simples / Pica-Pau |
| G84 | Roscamento Rígido (Rigid Tapping) |
| G90/G91 | Modo Absoluto / Incremental |
| G98/G99 | Retorno ao Nível Inicial / Plano R nos ciclos fixos |
| G110-G129 | Sistemas de Coordenadas de Trabalho Adicionais (Extra Offsets) |
| G150 | Ciclo de usinagem de cavidades de propósitos gerais |

---

# 3. Códigos M — Funções Auxiliares

| Código M | Função |
|---|---|
| M00 | Parada programada do programa |
| M01 | Parada opcional (Requer botão OPT STOP ativo no painel) |
| M02 | Fim do programa |
| M03 / M04 | Spindle horário (CW) / Spindle anti-horário (CCW) |
| M05 | Parada do Spindle |
| M06 | Troca de ferramenta |
| M08 / M09 | Liga / Desliga refrigeração (Coolant) |
| M19 | Orientação do Spindle (Trava o eixo numa posição específica) |
| M30 | Fim do programa e volta para a primeira linha |
| M97 | Chamada de Subprograma Local (Vai para a linha "N" dentro do mesmo arquivo) |
| M98 | Chamada de Subprograma Externo (Vai para arquivo "O") |
| M99 | Fim do Subprograma (Retorno para a chamada) |

---

# 4. Sistemas de Coordenadas

## 4.1 Coordenadas de Máquina (G53)

No controle Haas, o **G53** é muito utilizado para enviar a máquina para uma posição segura de troca ou fim de programa, em vez do G28 G91 usado no Fanuc. O G53 cancela temporariamente o G54 e lê o home da máquina.

```gcode
G53 G0 Z0. (Retrai Z ao home da máquina)
G53 G0 X0. Y0. (Retrai XY ao home)
```

## 4.2 Sistemas de Coordenadas de Trabalho (WCS)

A Haas possui o G54 até G59.
Além disso, utiliza do **G110 ao G129** como coordenadas adicionais (semelhante ao G54.1 P1-P48 do Fanuc).

---

# 5. Compensações de Ferramentas

Idêntico ao Fanuc.

## 5.1 Comprimento (G43 / H)

```gcode
T1 M6
G43 Z50. H1 (Ativa o corretor H1 de altura para a T1)
```

## 5.2 Raio (G41 / G42 / D)

A Haas suporta compensação tanto "Wear" (desgaste) quanto "Geometry" (geometria).
```gcode
G41 G1 X10. Y10. D1 F300. (Compensa o raio, buscando o valor na tabela D1)
```

---

# 6. Ciclos Fixos de Usinagem

A estrutura dos ciclos (G81, G82, G83, G84) funciona exatamente como no Fanuc.

- **G81** X_ Y_ Z_ R_ F_ (Furação simples)
- **G83** X_ Y_ Z_ R_ Q_ F_ (Furação profunda com alívio - peck drilling)
- **G84** X_ Y_ Z_ R_ F_ (Roscamento)

### 6.1 Padrões de Furação (Bolt Hole Circle) - G70 / G71 / G72

A Haas possui ciclos para distribuir furos (Círculo, Arco, Linha angular) sem precisar calcular a trigonometria das coordenadas de cada furo.

- **G70:** Padrão circular de furos
Sintaxe: `G70 I_ J_ L_`
(I = Raio do círculo, J = Ângulo do primeiro furo, L = Número total de furos)

**Exemplo com G81 e G70:**
```gcode
G0 X0 Y0 (Centro do círculo)
G81 Z-10. R2. F200. L0 (L0 = Não faz o furo no centro, apenas armazena o ciclo)
G70 I50. J0. L6 (Círculo de Raio 50mm, começa no grau 0, faz 6 furos distribuídos, 60° cada)
G80 (Cancela)
```

---

# 7. Subprogramas Locais (M97) e Externos (M98)

## 7.1 M97 — Subprograma Local (Exclusivo/Especialidade Haas)

Em vez de criar outro arquivo "O" (ex: O0002) para um padrão que se repete em várias peças do G54 e G55, você pode criar uma linha com número `N` no fim do programa principal e chamá-la com **M97 P_**.

**Exemplo M97:**
```gcode
%
O01000 (PROGRAMA PRINCIPAL)
G0 G90 G54 X0 Y0
M97 P1000 (Chama a linha N1000)

G0 G90 G55 X0 Y0
M97 P1000 (Chama a linha N1000)

G53 G0 Z0.
M30 (FIM DO PROGRAMA PRINCIPAL)

N1000 (INICIO DO SUBPROGRAMA LOCAL)
G1 Z-5. F250.
G1 X50.
G1 Y50.
G1 X0.
G1 Y0.
G0 Z50.
M99 (RETORNA PARA LOGO ABAIXO DA CHAMADA M97)
%
```

*(O M97 facilita a organização dos arquivos na máquina, mantendo o subprograma seguro e embutido).*

## 7.2 M98 — Subprograma Externo

Funciona igual ao Fanuc. Chama outro programa pelo número O.
`M98 P2000` (Chama arquivo O02000).

---

# 8. Ciclos Específicos Haas (G12/G13)

Esses ciclos são amplamente usados para fresar furos circulares ou rebaixos.

- **G12:** Fresamento de bolsa circular em sentido Horário (Concordante se começar do centro, mas geralmente usado como Discordante - CCW - G13 para acabamento).
- **G13:** Fresamento de bolsa circular em sentido Anti-horário (Corte Concordante - Climb Milling, o mais recomendado).

**Sintaxe Básica G13:**
`G13 I_ Z_ Q_ F_ D_`
- **I:** Raio do furo/bolsa
- **Z:** Profundidade final
- **Q:** Passo radial (distância de corte em espiral por passe)
- **D:** Número do corretor da ferramenta
- **F:** Avanço

**Exemplo de G13 (Usinar Furo Ø50 com Fresa Ø10):**
```gcode
T1 M6 (Fresa 10)
G43 Z50. H1
G0 X0 Y0 (O ciclo G12/G13 assume a coordenada atual como o centro do círculo)
G1 Z0. F500.
G13 I25. Z-10. Q5. D1 F300. (Raio de usinagem = 25mm, desce até Z-10, faz incrementos espirais de 5mm, compensa D1)
G0 Z50.
```
*No exemplo acima, a fresa inicia no centro X0 Y0, entra na peça cortando em espiral até alcançar o raio 25, realiza um passe final a 360°, e depois retorna ao centro X0 Y0.*

---

# 9. Exemplos de Programas Completos

## Exemplo: 4 Furos M10 em dois G-Codes (G54 e G55) usando M97

```gcode
%
O02000 (Furos M10 em 2 Morças)
T1 M6 (BROCA)
G0 G90 G54 X0. Y0.
S2500 M3
G43 Z50. H1 M8
M97 P50 (Chama Furação)

G0 G90 G55 X0. Y0.
M97 P50 (Chama Furação)

G53 G0 Z0. M9
G53 G0 Y0.
M30

N50 (SUBPROGRAMA LOCAL - FURAÇÃO)
G98 G83 X20. Y20. Z-25. R2. Q5. F250.
X80. Y20.
X80. Y80.
X20. Y80.
G80
M99
%
```
