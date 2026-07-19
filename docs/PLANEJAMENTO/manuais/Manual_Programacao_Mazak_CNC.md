# MANUAL DE PROGRAMAÇÃO — Mazak CNC (EIA/ISO)

> **CONTROLE NUMÉRICO COMPUTADORIZADO**
> Mazak · Centros de Usinagem
>
> **Referência Técnica Completa (Linguagem ISO/EIA)**
>
> **Compatível com:** Mazatrol Matrix · Smart · SmoothX · SmoothG · SmoothC
> Fresadoras CNC · Centros de Usinagem Vertical e Horizontal
>
> *Versão 1.0 · Português Brasileiro*

---

## Sumário

1. [Introdução ao Controle Mazak (Modo ISO)](#1-introdução-ao-controle-mazak)
2. [Códigos G — Referência Completa](#2-códigos-g--referência-completa)
3. [Códigos M — Funções Auxiliares](#3-códigos-m--funções-auxiliares)
4. [Sistemas de Coordenadas](#4-sistemas-de-coordenadas)
5. [Compensações de Ferramentas (Parâmetros Mazatrol vs EIA)](#5-compensações-de-ferramentas)
6. [Ciclos Fixos de Usinagem](#6-ciclos-fixos-de-usinagem)
7. [Subprogramas (M98) e Macros](#7-subprogramas-m98-e-macros)
8. [Exemplos de Programas Completos](#8-exemplos-de-programas-completos)

---

# 1. Introdução ao Controle Mazak

Os comandos **Mazatrol** da Mazak (Matrix, Smart, Smooth) são conhecidos mundialmente pela sua linguagem conversacional gráfica de altíssimo nível (o próprio Mazatrol). Contudo, todas essas máquinas são amplamente capazes de rodar a linguagem G-Code padrão (chamada pela Mazak de **EIA/ISO**).
Este manual cobre a programação e operação dessas máquinas operando no modo EIA/ISO, ideal para programas gerados por softwares CAD/CAM ou para compatibilidade com outros comandos.

## 1.1 Características Únicas no Modo EIA/ISO

- **Integração de Ferramentas (Tool Data):** Um dos maiores diferencias é que os programas EIA da Mazak podem buscar o comprimento e o raio da ferramenta diretamente da página "TOOL DATA" do Mazatrol, eliminando a necessidade de gerenciar as antigas páginas de Offset ISO (H e D).
- **Semelhança com Fanuc:** 95% do código G programado em Fanuc é lido sem erros pelo comando Mazak no formato EIA.
- **Transições Suaves:** É possível chamar um subprograma EIA de dentro do Mazatrol, e vice-versa.

## 1.2 Estrutura Geral de um Programa

**Exemplo de Estrutura de Programa (EIA)**

```gcode
O0100 (NOME DO PROGRAMA MAZAK - EIA)
N10 G17 G54 G90 G40 G80
N20 T1 T2 M6 (PREPARA T2 ENQUANTO TROCA PARA T1)
N30 S3500 M3
N40 G43 Z50. H1 (COMPENSACAO DE ALTURA)
N50 M8
N60 G0 X0. Y0.
N70 G1 Z-5. F250.
  ...
N900 G91 G28 Z0. M9
N910 G91 G28 Y0. M5
N920 G90
N930 M30
```

## 1.3 Regras de Sintaxe

- **Número de Ferramenta e Troca:** A Mazak utiliza braços duplos de troca na maioria dos centros (VCN). Programar a próxima ferramenta após o M6 acelera a produção. Ex: `T1 T2 M6` (coloca a T1 no spindle e já gira o magazine para deixar a T2 na posição de espera).
- Os blocos terminam com `End of Block` mas não necessitam de pontuação especial no editor offline (apenas salto de linha).
- **Símbolo EOB:** Em fita antiga ou editores PC, pode iniciar e terminar com `%`.

---

# 2. Códigos G — Referência Completa

Muitos códigos (G0, G1, G2, G3) têm o mesmo comportamento que no padrão ISO (Fanuc).

## 2.1 Tabela Resumo — Principais Códigos G

| Código G | Função |
|---|---|
| G00 | Posicionamento rápido |
| G01 | Interpolação linear |
| G02 / G03 | Interpolação circular CW / CCW |
| G04 | Pausa (Dwell). Sintaxe com `X`, `U` ou `P`. Ex: `G4 X2.0` |
| G17/18/19 | Seleção de plano (XY, ZX, YZ) |
| G20/G21 | Polegadas / Milímetros (Em geral, configurado na máquina) |
| G28 | Retorno ao zero de máquina (Via ponto intermediário) |
| G40/41/42 | Cancelamento / Compensação de Raio |
| G43 / G44 | Compensação de Comprimento de Ferramenta (+) / (-) |
| G43.1 / G43.4 | Compensação especial / TCP (5-Eixos) |
| G54-G59 | Offsets de Sistema de Trabalho 1 a 6 |
| G54.1 P1-P48 | Offsets de Trabalho Adicionais |
| G61 / G64 | Parada exata / Modo contínuo (corte suave) |
| G81/G82/G83 | Ciclos de Furação |
| G84 | Roscamento Rígido |
| G90/G91 | Modo Absoluto / Incremental |
| G98/G99 | Retorno ao plano Z Inicial / Plano R |

---

# 3. Códigos M — Funções Auxiliares

Os códigos M na Mazak podem variar dependendo dos opcionais (Coolant através do Spindle, etc.), mas seguem este padrão:

| Código M | Função |
|---|---|
| M00 | Parada programada (A máquina para e aguarda Start) |
| M01 | Parada opcional (Botão Optional Stop do painel) |
| M02 | Fim do programa |
| M03 / M04 | Spindle horário (CW) / Spindle anti-horário (CCW) |
| M05 | Parada do Spindle |
| M06 | Troca de ferramenta |
| M08 / M09 | Liga / Desliga refrigeração (Coolant padrão) |
| M19 | Orientação do eixo-árvore |
| M30 | Fim do programa e volta para o início |
| M50 | Sopro de ar no Spindle (Varia conforme modelo) |
| M98 | Chamada de Subprograma Externo |
| M99 | Retorno de Subprograma |
| M132 | Refrigeração de alta pressão Através do Spindle (Geralmente 15 bar+) - Desliga com M9 |

---

# 4. Sistemas de Coordenadas

## 4.1 Offsets de Peça
A máquina responde aos G-codes padrão:
`G54, G55, G56, G57, G58, G59`
E estendidos:
`G54.1 P1` até `G54.1 P300` (dependendo do modelo do comando Matrix/Smooth).

## 4.2 G28 — Home Position
Retorna o eixo à posição de home da máquina. No Mazak, é muito utilizado no formato Incremental (`G91`) para recuar os eixos com segurança:
```gcode
G91 G28 Z0. (Levanta o eixo Z para a coordenada Z de máquina 0)
G91 G28 Y0. (Traz a mesa para perto do operador)
G90         (Sempre retorne para G90 após usar G91!)
```

---

# 5. Compensações de Ferramentas

Aqui reside a maior diferença entre a operação do Mazak e outros comandos. O controle Mazak baseia-se na ferramenta centralizada em seu banco de dados `TOOL DATA`.

## 5.1 O Dilema: Tool Data vs Offset EIA

A máquina pode ser parametrizada de duas formas (via parâmetro de máquina, ex: F92):
1. **Compensação H e D puxando do TOOL DATA (Recomendado):**
   Ao chamar `T1 M6`, e depois `G43 Z50. H1` (ou apenas `G43 Z50.` sem o H, ou `G43.1`), a máquina ignora a aba de offsets EIA e puxa os valores corretos diretamente da página visual de Ferramentas (TOOL DATA). Isso unifica o Setup.
2. **Compensação Tradicional ISO:**
   O controle mantém a tabela "TOOL OFFSET" separada da "TOOL DATA". Aqui, o `H1` (altura) e `D1` (raio) operam exatamente como num comando Fanuc puro.

*Nota Prática: Para a maior parte das empresas, os operadores inserem as ferramentas na página Mazatrol Tool Data. No EIA, basta usar `G43 Z_ H_` com `H` correspondendo ao `T`.*

## 5.2 Compensação de Raio (G41 / G42)

O comportamento é padrão:
```gcode
G41 G1 X10. Y10. D1 F300. (Ativa compensação à esquerda pegando o raio do corretor 1)
```

---

# 6. Ciclos Fixos de Usinagem

O Mazak EIA possui os mesmos ciclos Fanuc (G81, G83, G84, etc).

- **G81** X_ Y_ Z_ R_ F_ (Furação simples)
- **G83** X_ Y_ Z_ R_ Q_ F_ (Furação com quebra-cavaco). *Nota: O parâmetro Q (incremento) às vezes precisa ser programado sem o ponto decimal em alguns parâmetros antigos, mas no Smooth aceita ponto (Q2.0).*
- **G84** X_ Y_ Z_ R_ F_ (Roscamento)

### 6.1 Exemplo Furação Pica-Pau (Pecking)
```gcode
G0 G90 G54 X20. Y20.
Z10.
G98 G83 Z-25. R2. Q5. F150.
X40. Y40.
G80 (Cancela)
```

---

# 7. Subprogramas (M98) e Macros

O comando EIA suporta Macro B completo.

## 7.1 M98 / M99

Chama um subprograma.
```gcode
M98 P0100 (Chama arquivo O0100)
M98 P20100 (Chama arquivo O0100 duas vezes)
```
*Dica:* Em comandos Mazak mais modernos (Smooth), a memória pode ser roteada para Pen-Drive (USB) ou Disco Rígido. Para chamar um subprograma que está no HD via EIA, às vezes é utilizado M198 ou caminhos de diretório, porém M98 é padrão se o subprograma estiver na Memória Principal.

## 7.2 Integração Mazatrol e EIA

Se você criar um programa principal em Mazatrol, pode inserir uma unidade "SUBPROGRAMA" e chamar um arquivo EIA (ex: para usinar um perfil complexo de CAM no meio de uma peça programada na máquina).
O inverso também é válido (Chamar um programa Mazatrol de dentro de um programa EIA).

---

# 8. Exemplos de Programas Completos

## Exemplo: Faceamento e Furação no Padrão ISO/Mazak

```gcode
O0123 (PEÇA GUIA SUPERIOR - MÁQUINA MAZAK VCN)
(FERRAMENTAS)
(T1 - CABECOTE Ø50)
(T2 - BROCA Ø10)

G0 G17 G40 G80 G90 (Cancelamentos e Setup Inicial)

N10 (FACEAMENTO)
T1 T2 M6 (CARREGA T1, PREPARA T2 NO MAG)
G54 X-60. Y0.
S1200 M3
G43 Z50. H1 M8
G0 Z5.
G1 Z0. F100.
G1 X100. F600.
G0 Z50.

N20 (FURACAO)
G91 G28 Z0. (Retrai Eixo Z em modo Incremental)
G90 (Volta para Absoluto)
T2 M6
G54 X20. Y20.
S2500 M3
G43 Z50. H2 M8
G98 G81 Z-15. R2. F250.
X60. Y20.
X60. Y60.
X20. Y60.
G80
G0 Z100.

N30 (FIM DE PROGRAMA)
G91 G28 Z0. M9
G91 G28 Y0. M5
G90
M30
```
