# Utilitários CNC do setor (software CAM excluído)

> Catálogo de utilitários usados por programadores, operadores e gestores de usinagem.
> Base: os itens do benchmark (`BENCHMARK-MERCADO.md`) + complementos do setor. Para cada
> um: o que faz e como funciona, em uma linha. Serve de mapa de features Pro e de iscas de
> marketing para o FlowNC.

## A. Mencionados no benchmark

1. **Calculadora de corte (feeds & speeds)** — calcula rotação (RPM), avanço (mm/min) e
   profundidade de corte a partir do material, da ferramenta e do diâmetro; aplica fórmulas
   de Vc e fz para sugerir parâmetros seguros. (ex.: FSWizard, HSMAdvisor)
2. **Simulador / backplot de G-code** — lê o programa e desenha o caminho da ferramenta na
   tela (2D/3D), permitindo "ver antes de rodar" e flagrar colisões e erros. (ex.: NC Viewer,
   CNC Simulator Pro, CutViewer)
3. **Calculadora de trigonometria de oficina** — resolve triângulos, ângulos e coordenadas
   de furos/chanfros que o desenho não dá prontos; o operador entra com o que sabe e recebe
   as cotas que faltam.
4. **Conversor de unidades / formatos** — converte mm↔polegada, RPM↔Vc, e formatos de
   arquivo (ex.: DXF→G-code simples); padroniza valores entre máquinas e desenhos.
5. **Estimador de tempo de ciclo** — soma os tempos de cada movimento do programa (avanço,
   rápido, trocas) e estima quanto a peça leva para usinar, útil para orçar e planejar.
6. **Comparador de versões NC** — abre dois programas lado a lado e destaca as diferenças
   linha a linha, mostrando o que mudou entre revisões.

## B. Complementos do setor (não estavam no benchmark)

7. **Editor de G-code com destaque de sintaxe** — colore comandos G/M, coordenadas e
   comentários, numera linhas e valida a estrutura; reduz erro de digitação na edição manual.
8. **Software DNC / transferência RS-232** — envia e recebe programas direto do controle da
   máquina via cabo serial ou rede, dispensando pen drive e digitação no painel.
9. **Calculadora de roscas / tap drill** — dado o tipo de rosca (métrica, NPT, UNC), retorna
   o diâmetro de furo, passo e profundidade corretos para macho ou rosca fresada.
10. **Calculadora de cone / taper** — converte ângulo de cone em cotas (diâmetros e
    comprimento) e vice-versa, para tornear cônicos sem cálculo manual.
11. **Calculadora de círculo de furos (bolt circle)** — distribui N furos igualmente em um
    diâmetro e devolve as coordenadas X/Y de cada um, prontas para o programa.
12. **Tabela / calculadora de tolerâncias e ajustes ISO** — dado o ajuste (ex.: H7/g6),
    retorna os limites de folga/interferência do furo e do eixo.
13. **Calculadora de potência e força de corte** — estima a potência (kW/HP) e o esforço
    exigidos pelo corte, para checar se a máquina aguenta o parâmetro escolhido.
14. **Calculadora de acabamento superficial (Ra)** — relaciona avanço e raio de ponta da
    ferramenta com a rugosidade teórica, ajudando a atingir o acabamento pedido.
15. **Decodificador de código de pastilha (ISO)** — interpreta a nomenclatura da pastilha
    (ex.: CNMG120408) e explica formato, raio, ângulo e quebra-cavaco.
16. **Conversor de offset / correção de ferramenta** — ajuda a calcular e ajustar
    comprimento e raio de ferramenta (registradores de offset) entre máquinas e setups.
17. **Renumerador / formatador de programa** — renumera blocos (N10, N20…), padroniza
    cabeçalho e espaçamento e limpa o programa — função muito próxima do que o FlowNC já faz.
18. **Calculadora de chanfro / interpolação** — devolve coordenadas e profundidades para
    chanfros e raios, incluindo compensação de raio da ferramenta.
19. **Conversor de post / adaptador entre controles** — traduz trechos de programa entre
    dialetos (Fanuc, Siemens, Heidenhain, Mach), ajustando códigos equivalentes.
20. **Calculadora de divisão / cabeçote divisor** — calcula voltas e furos do prato divisor
    para usinar engrenagens e polígonos com indexação correta.
21. **Calculadora de interpolação helicoidal / rosca fresada** — gera os parâmetros de
    passo e raio para fresar roscas e rampas em hélice.
22. **Biblioteca de códigos G/M (referência)** — lista o significado de cada código G e M
    por controle, servindo de consulta rápida para o operador.
23. **Contador / monitor de produção (OEE simples)** — registra peças, tempos e paradas para
    o gestor acompanhar produtividade da máquina.

---
_Itens 1–6 confirmados no benchmark; 7–23 são utilitários correntes do setor (conhecimento
de mercado), a priorizar conforme demanda real. Relacionados: `BENCHMARK-MERCADO.md`._
