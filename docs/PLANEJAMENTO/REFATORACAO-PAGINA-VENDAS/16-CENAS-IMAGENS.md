# 16 — Cenas das imagens da Versão 4 (Storytelling)

**Criado:** 2026-07-10 · **Base narrativa:** `ESTRUTURA-D-STORYTELLING.md` + `11-ELEMENTOS-VISUAIS.md`.
**Substitui** o `15-IMAGENS-DESCRICAO-E-PROMPTS.md` (que reaproveitava demais o contexto antigo).

> **Por que refazer as imagens.** A página anterior tinha outra estrutura (vitrine de telas). A Versão 4
> é **storytelling** — a máquina e a fábrica contam a história, o sistema quase não aparece. As imagens
> antigas servem só de **referência/base**; cada cena abaixo é **redesenhada pro novo contexto** e pra
> criar **impacto e curiosidade**. Este documento descreve a CENA (o "o quê" e o "porquê"). Os prompts
> de execução ficam no `17-PROTOCOLO-GERACAO-IMAGENS.md`.

---

## Linguagem de cor da marca (regra que atravessa todas as cenas)

Uso **sutil**, nunca poster colorido. As cores contam a jornada emocional:

- 🔵 **Azul frio / teal** (`#2E6BE6` e tons frios) = a máquina, a ordem, a empresa, o "esperando".
  É a cor do **problema em suspenso** e do ambiente industrial sério. Domina o começo.
- 🟠 **Laranja** (`#E85D04`) = ação, energia, calor humano, a faísca da solução. Entra **em pontos
  mínimos** (um LED de painel, o brilho do cavaco quente, uma luminária) — nunca banha a cena.
  Cresce sutilmente do começo (quase ausente) pro fim (presente, calmo).
- **Arco de cor:** D1 frio e tenso (laranja = só uma brasa distante) → D2 calor cansado vs frio →
  D3 frio + faísca de custo → D7 equilíbrio resolvido (frio calmo + um respiro quente).

Regra fixa: **fotorrealista**, sem cara de IA, sem texto na imagem, sem operário sorrindo de banco de
imagem, sem HUD futurista. Sempre com **espaço escuro** reservado pro texto/logo por cima.

---

## CENA 1 — "A máquina que espera" (hero / D1)

**Contexto:** é a primeira coisa que o visitante vê. Ele precisa pensar "essa é a minha fábrica" em 5
segundos e sentir uma tensão silenciosa.
**Lógica da cena:** uma máquina cara, imponente, **parada e ociosa** no escuro — poder contido que não
está produzindo. Abre o loop da narrativa: *e se o gargalo não for ela?* Nada de sistema aqui.
**Composição:** plano aberto, uma fileira de centros de usinagem CNC recuando na profundidade; a máquina
da frente em destaque, porta fechada. Câmera ligeiramente baixa (a máquina "impõe"). **Terço esquerdo
e topo em preto** pra caber o título (H1) e o CTA.
**Luz e cor:** ambiente **azul-teal frio**, penumbra de galpão à noite, névoa volumétrica leve. Um único
ponto **laranja discreto** — um LED de painel ou uma luz piloto — como "brasa" que insinua que há vida/saída.
**Sensação-alvo:** respeito + tensão ("isso custou caro e está parado").
**Formato:** 16:9 full-bleed (LCP do hero). Gerar também recorte 1:1 pra mobile/OG.
**Proibido:** pessoas, cores quentes dominando, chão limpo de showroom, marca/logo de fabricante.

---

## CENA 2 — "A ferida" (a dor do jeito antigo / D2)

**Contexto:** reviver o dia do leitor — o preparo manual que dói. É o "antes" real.
**Lógica da cena:** o **sofrimento humano** do método antigo, sem mostrar o app. Bancada de fim de turno:
o operador (ausente ou só as mãos/silhueta) lutou com G-code no bloco de notas. O ambiente conta o cansaço.
**Composição:** bancada em primeiro plano com um monitor CRT velho (ou notebook surrado) exibindo **G-code
cru em bloco de notas**; ao lado, paquímetro, caderno engordurado com anotações à mão, ficha de processo em
papel. Ao fundo, desfocada, a silhueta fria de uma CNC. Sem espaço de texto obrigatório (texto vem em coluna
ao lado no layout).
**Luz e cor:** contraste **quente × frio** — uma luminária de bancada **âmbar/laranja baixa** (o humano,
o cansaço) contra as **sombras azuis frias** da máquina ao fundo. O laranja aqui é fadiga, não energia.
**Sensação-alvo:** peso, repetição, "de novo isso".
**Formato:** 16:9.
**Proibido:** telas modernas limpas, código legível do FlowNC (é o jeito ANTIGO, tem que parecer precário),
pessoas sorrindo, escritório corporativo bonito.

---

## CENA 3 — "O custo" (a conta do parado / D3)

**Contexto:** nomear o prejuízo — cada hora parada é dinheiro escorrendo. Fundo pra um número âncora por cima.
**Lógica da cena:** tempo e dinheiro em movimento. Diferente da CENA 1 (parada), aqui há **ação intensa e
cara** — o metal sendo cortado — pra dar peso à ideia de custo por hora.
**Composição:** close **macro** do fuso e da fresa cortando aço, cavaco saltando, névoa de fluido. Metade
da imagem em **fundo escuro** pra sobrepor o número ("R$ X/hora parada" — direcional).
**Luz e cor:** base **fria e dessaturada** (metal, seriedade) com o **laranja quente** do atrito/cavaco
incandescente como acento — aqui o laranja é **calor de custo**, dinheiro queimando.
**Sensação-alvo:** urgência, "isso está me custando agora".
**Formato:** 16:9 (banda de transição).
**Proibido:** fundo claro, clima alegre, números/texto embutidos na imagem.

---

## CENA 7 — "O retorno" (a máquina volta a rodar / D7)

**Contexto:** fecho da história — o loop aberto na CENA 1 se resolve. A máquina **voltou a produzir**.
**Lógica da cena:** alívio e ordem. O oposto emocional da abertura: onde havia tensão parada, agora há
trabalho fluido e calmo. Fundo esmaecido atrás do logo branco e do CTA final.
**Composição:** interior de uma CNC, **morsa azul de precisão segurando uma peça já usinada, limpa**, fresa
acima, fluido limpo. Enquadramento fechado e organizado. Bastante área escura pro logo + botão por cima.
**Luz e cor:** **azul frio agora calmo** (não tenso), com um **respiro laranja suave** e equilibrado — a
faísca da solução que amadureceu; o quente e o frio finalmente em paz.
**Sensação-alvo:** resolução, confiança, "agora flui".
**Formato:** 16:9 (banda de fechamento).
**Proibido:** cavaco voando/caos (isso é a CENA 3), fundo claro, pessoas.

---

## Fora deste documento (não são geradas por IA)

Estas **não entram no protocolo do Gemini** — são prova real e não podem ser inventadas:

- **Espiada desfocada (D4)** e **as 2 telas da revelação (D5: fila pronta + relatório)** = **capturas reais**
  do FlowNC rodando. IA aqui seria falsear o produto.
- **Retrato do fundador (D6)** = **foto real do Rafael** numa máquina de verdade. IA seria desonesto.
- **Selo "Feito no Brasil" e gráficos de ROI** = SVG/código, feitos no build.

---

## Resumo — cenas a gerar

| Cena | Beat | Emoção | Cor dominante | Acento |
|---|---|---|---|---|
| CENA 1 | hero | tensão / respeito | azul frio | brasa laranja mínima |
| CENA 2 | dor | cansaço / peso | quente×frio | âmbar de fadiga |
| CENA 3 | custo | urgência | frio dessaturado | laranja de cavaco (custo) |
| CENA 7 | fechamento | resolução / calma | azul frio calmo | respiro laranja equilibrado |

São **4 cenas de atmosfera** a gerar no Gemini. Protocolo passo a passo em `17-PROTOCOLO-GERACAO-IMAGENS.md`.
