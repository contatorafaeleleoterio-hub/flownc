# FlowNC — Editor 2D · Biblioteca-semente Fanuc (paleta de snippets)
### v1.1 · 27/06/2026 · extraído do manual oficial (fresamento; sem torno)

> **O que é:** conteúdo **real e validado** dos snippets da paleta do Editor 2D, **extraído** de `Manual_Programacao_Fanuc_CNC.md` (manual fornecido pelo dono). Substitui os "placeholders" do mockup — pode ser entregue ao agente que monta o mockup junto com o brief.
> **Origem única:** manual Fanuc. Nada aqui foi inventado; os modelos seguem a sintaxe/exemplos do manual.
> **Escopo:** **fresamento (milling)** — foco do manual e do produto. **Torneamento (torno) está fora de escopo** por ora.
> **Uso futuro:** semente das **bases Operacionais** do app — códigos isolados → base *Substituir*; blocos de várias linhas → base *Inserir bloco*. A família **★ Meus snippets** nasce vazia (CRUD do usuário).

## Convenções
- `__` = valor que o operador preenche (ex.: `Z__`, `F__`). No app, é o ponto de edição.
- **Modal** = fica ativo até trocar; **Não-modal** = vale só no bloco.
- Ponto decimal segue o manual (`X10.0`, `Z0.`) — obrigatório em valores com decimais.
- Família = a aba da paleta (D1 do brief).

---

## Família 1 — Código G (funções preparatórias)
> base *Substituir* (códigos isolados) · preview = a coluna Snippet

| Código | Grupo | Modal | Descrição | Snippet |
|---|---|---|---|---|
| G00 | 1 | Modal | Posicionamento rápido | `G00 X__ Y__ Z__` |
| G01 | 1 | Modal | Interpolação linear (corte) | `G01 X__ Y__ Z__ F__` |
| G02 | 1 | Modal | Arco horário (CW) | `G02 X__ Y__ I__ J__ F__` |
| G03 | 1 | Modal | Arco anti-horário (CCW) | `G03 X__ Y__ I__ J__ F__` |
| G04 | 0 | Não-modal | Tempo de espera (dwell) | `G04 P__` |
| G09 | 0 | Não-modal | Parada exata (só no bloco) | `G09` |
| G10 | 0 | Não-modal | Entrada de dados (offsets/WCS) | `G10 L__ P__ X__ Y__ Z__` |
| G11 | 0 | Não-modal | Cancela G10 | `G11` |
| G15 | 17 | Modal | Cancela coordenada polar | `G15` |
| G16 | 17 | Modal | Coordenada polar ativa | `G16` |
| G17 | 2 | Modal | Plano XY (padrão) | `G17` |
| G18 | 2 | Modal | Plano ZX | `G18` |
| G19 | 2 | Modal | Plano YZ | `G19` |
| G20 | 6 | Modal | Unidade polegada | `G20` |
| G21 | 6 | Modal | Unidade milímetro | `G21` |
| G27 | 0 | Não-modal | Verifica retorno ao ref. | `G27 X__ Y__ Z__` |
| G28 | 0 | Não-modal | Retorno ao home | `G91 G28 Z0.` |
| G29 | 0 | Não-modal | Retorno a partir do ref. | `G29 X__ Y__` |
| G30 | 0 | Não-modal | Retorno ao 2º/3º/4º ref. | `G91 G30 Z0.` |
| G31 | 0 | Não-modal | Função de salto (skip) | `G31 X__ F__` |
| G37 | 0 | Não-modal | Medição auto. de comprimento | `G37 Z__` |
| G39 | 0 | Não-modal | Comp. circular de canto | `G39` |
| G40 | 7 | Modal | Cancela comp. de raio | `G40` |
| G41 | 7 | Modal | Comp. de raio à esquerda | `G41 D__` |
| G42 | 7 | Modal | Comp. de raio à direita | `G42 D__` |
| G43 | 8 | Modal | Comp. de comprimento (+H) | `G43 Z__ H__` |
| G44 | 8 | Modal | Comp. de comprimento (–H) | `G44 Z__ H__` |
| G49 | 8 | Modal | Cancela comp. de comprimento | `G49` |
| G50 | 11 | Modal | Cancela escalonamento | `G50` |
| G51 | 11 | Modal | Escalonamento (scaling) | `G51 X__ Y__ Z__ P__` |
| G50.1 | 22 | Modal | Cancela espelho programável | `G50.1` |
| G51.1 | 22 | Modal | Espelho programável (mirror) | `G51.1 X__` |
| G52 | 0 | Não-modal | Coordenada local temporária | `G52 X__ Y__` |
| G53 | 0 | Não-modal | Coordenadas de máquina (MCS) | `G53 Z0.` |
| G54 | 14 | Modal | WCS 1 (origem peça) | `G54` |
| G55 | 14 | Modal | WCS 2 | `G55` |
| G56 | 14 | Modal | WCS 3 | `G56` |
| G57 | 14 | Modal | WCS 4 | `G57` |
| G58 | 14 | Modal | WCS 5 | `G58` |
| G59 | 14 | Modal | WCS 6 | `G59` |
| G54.1 | 14 | Modal | WCS adicional P1–P48 | `G54.1 P__` |
| G61 | 15 | Modal | Parada exata | `G61` |
| G62 | 15 | Modal | Override automático de canto | `G62` |
| G63 | 15 | Modal | Modo roscamento | `G63` |
| G64 | 15 | Modal | Corte contínuo (padrão) | `G64` |
| G65 | 0 | Não-modal | Chamada de macro (Macro B) | `G65 P__ ` |
| G66 | 12 | Modal | Chamada modal de macro | `G66 P__ ` |
| G67 | 12 | Modal | Cancela chamada modal | `G67` |
| G68 | 16 | Modal | Rotação de coordenadas | `G68 X__ Y__ R__` |
| G69 | 16 | Modal | Cancela rotação | `G69` |
| G90 | 3 | Modal | Coordenadas absolutas | `G90` |
| G91 | 3 | Modal | Coordenadas incrementais | `G91` |
| G92 | 0 | Não-modal | Define origem | `G92 X0. Y0. Z0.` |
| G92.1 | 0 | Não-modal | Reset do WCS ao padrão | `G92.1 X0. Y0. Z0.` |
| G93 | 5 | Modal | Avanço por tempo inverso | `G93` |
| G94 | 5 | Modal | Avanço por minuto (padrão) | `G94` |
| G95 | 5 | Modal | Avanço por revolução | `G95` |
| G98 | 10 | Modal | Ciclo: retorno ao plano inicial | `G98` |
| G99 | 10 | Modal | Ciclo: retorno ao plano R | `G99` |

---

## Família 2 — Código M (funções auxiliares)
> base *Substituir* · ⚠️ os marcados **(MTB)** variam por máquina — confirmar no manual do fabricante

| Código | Tipo | Descrição | Snippet |
|---|---|---|---|
| M00 | Padrão | Parada programada | `M00` |
| M01 | Padrão | Parada opcional | `M01` |
| M02 | Padrão | Fim de programa | `M02` |
| M03 | Padrão | Spindle horário (CW) | `S__ M03` |
| M04 | Padrão | Spindle anti-horário (CCW) | `S__ M04` |
| M05 | Padrão | Para spindle | `M05` |
| M06 | Padrão | Troca de ferramenta | `T__ M06` |
| M07 | Padrão | Refrigerante névoa (mist) | `M07` |
| M08 | Padrão | Refrigerante inundação | `M08` |
| M09 | Padrão | Desliga refrigerante | `M09` |
| M19 | Padrão | Orientação do spindle | `M19` |
| M30 | Padrão | Fim de programa + rewind | `M30` |
| M98 | Padrão | Chama subprograma | `M98 P____` |
| M99 | Padrão | Fim de subprograma / retorno | `M99` |
| M10 / M11 | MTB | Trava / destrava 4º eixo | `M10` |
| M13 / M14 | MTB | Spindle + refrigerante (CW/CCW) | `S__ M13` |
| M41–M44 | MTB | Faixa de velocidade (marcha) | `M41` |
| M48 / M49 | MTB | Habilita / desabilita override | `M49` |

---

## Família 3 — Ciclos fixos (furação / rosca / mandril)
> base *Inserir bloco* · cancelar sempre com **G80** · `G98` retorno ao plano inicial · `G99` retorno ao plano R

| Código | Aplicação | Snippet |
|---|---|---|
| G73 | Furo profundo — cavaco curto (peck rápido) | `G98 G73 X__ Y__ Z__ R__ Q__ F__` |
| G74 | Roscamento à esquerda (CCW) | `G98 G74 X__ Y__ Z__ R__ F__` |
| G76 | Mandrilamento fino (precisão) | `G98 G76 X__ Y__ Z__ R__ Q__ P__ F__` |
| G80 | Cancela ciclo fixo | `G80` |
| G81 | Furação simples | `G98 G81 X__ Y__ Z__ R__ F__` |
| G82 | Furação com dwell (rebaixo) | `G98 G82 X__ Y__ Z__ R__ P__ F__` |
| G83 | Furo profundo — cavaco longo (peck) | `G98 G83 X__ Y__ Z__ R__ Q__ F__` |
| G84 | Roscamento à direita (F = S × passo) | `G98 G84 X__ Y__ Z__ R__ F__` |
| G85 | Mandrilamento leve (retorno em avanço) | `G98 G85 X__ Y__ Z__ R__ F__` |
| G86 | Mandrilamento semi-fino (retorno rápido) | `G98 G86 X__ Y__ Z__ R__ F__` |
| G87 | Mandrilamento reverso (back boring) | `G87 X__ Y__ Z__ R__ Q__ F__` |
| G88 | Mandrilamento manual | `G98 G88 X__ Y__ Z__ R__ P__ F__` |
| G89 | Mandrilamento com dwell | `G98 G89 X__ Y__ Z__ R__ P__ F__` |

**Parâmetros:** `Z` profundidade final · `R` plano de segurança · `Q` peck/shift · `P` dwell (ms) · `F` avanço · `K`/`L` repetições.

---

## Família 4 — Cabeçalho (blocos prontos de várias linhas)
> base *Inserir bloco* · do §8 do manual (boas práticas/segurança)

**Inicialização segura** (sempre no início — não confiar no estado herdado):
```gcode
G21 G17 G90 G94 G40 G49 G80 G54
```

**Modelo de troca de ferramenta** (copiar e adaptar):
```gcode
G49 G40 G80         (cancela tudo)
G91 G28 Z0.         (Z ao home — incremental, seguro)
T__ M06             (troca de ferramenta)
G90 G54             (absoluto, WCS 1)
G43 Z100. H__       (comp. de comprimento)
S__ M03 M08         (spindle + refrigerante)
G00 X__ Y__         (posiciona XY)
```

**Encerramento de programa**:
```gcode
G49 G40 G80         (cancela compensações e ciclos)
G91 G28 Z0.         (Z ao home)
G28 X0. Y0.         (XY ao home — opcional)
G90                 (modo absoluto)
M05                 (para spindle)
M09                 (desliga refrigerante)
M30                 (fim de programa)
```

---

## Família 5 — Sub-rotinas (M98 / M99)
> base *Inserir bloco*

**Chamar subprograma:**
```gcode
M98 P____          (chama Oxxxx uma vez)
```
**Chamar com repetições:**
```gcode
M98 P____ L__      (repete L vezes)
```
**Esqueleto de subprograma:**
```gcode
O____
(conteúdo do subprograma)
M99                (retorna ao programa principal)
```

---

## Família ★ — Meus snippets
Nasce **vazia**. É a área de CRUD do usuário (criar/editar/duplicar/excluir). Não vem do manual. No mockup, mostrar o **estado vazio** ("Crie seu primeiro snippet" + botão).

---

## Apêndice — Regras de ouro (para tooltips / barra-guia · §8.3 do manual)
Curtas, úteis como dica contextual (hover-doc Fase 2):
- **Z primeiro:** recolher Z antes de qualquer deslocamento XY em rápido.
- **Nunca confiar no estado:** inicializar G40/G49/G80 no começo.
- **H = T:** o número H no G43 deve casar com a ferramenta T.
- **G98 vs G99:** com grampos/obstáculos entre furos, preferir G98.
- **Rosca:** F = S × passo (em G95, F = passo).

*FlowNC · Editor 2D · Biblioteca-semente Fanuc · v1.1 · 27/06/2026 · fresamento (sem torno) · fonte: Manual_Programacao_Fanuc_CNC.md*
