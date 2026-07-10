# Briefing de Auditoria Adversarial — Frente REFATORACAO-PAGINA-VENDAS (Versão 4 Storytelling)

**Para:** agente auditor independente. **Papel:** cético profissional. Sua função **não** é elogiar —
é encontrar onde o trabalho está errado, incompleto, inconsistente ou "economizado". Assuma que o
autor pode ter cortado caminho. **Prove com evidência (arquivo:linha), não com opinião.**

> Contexto mínimo: projeto FlowNC (app desktop de edição em lote de G-code CNC). Está sendo criada uma
> nova página de vendas — a **Versão 4 "Storytelling"** — onde a **usinagem/fábrica é a protagonista
> visual** e o **sistema aparece o mínimo** (1 espiada desfocada + 2 telas na revelação) só pra criar
> curiosidade. A página é **única** (não é mais teste A/B/C — isso foi congelado).

---

## 1. Fontes de verdade (leia ANTES de julgar — o autor tem que obedecer a estas)

| Documento | O que define |
|---|---|
| `ESTRUTURA-D-STORYTELLING.md` | o arco de 7 beats (D1→D7) da página aprovada |
| `11-ELEMENTOS-VISUAIS.md` (v2) | princípio visual: usinagem protagonista, sistema mínimo, mapa imagem→beat |
| `14-COPY-DOIS-CENARIOS.md` | copy aprovada (Cenário 1, variações marcadas ⭐) |
| `docs/marketing/02-DS-PAGINA.md` | Design System: tokens, classes, antipadrões, regras de imagem |
| `docs/marketing/01-COPY-PAGINA.md` | contrato da copy no ar (referência) |

## 2. Artefatos produzidos pelo autor (o que você vai auditar)

| Artefato | O que o autor alega ter feito |
|---|---|
| `13-PLANO-IMPLEMENTACAO.md` (v2) | alinhado de A/B/C para página única |
| `12-COMPONENTES.md` | matriz A/B/C marcada como histórica |
| `site/v3/index.html` | página única composta no arco D1→D7 com a copy ⭐ |
| `site/v3/assets/css/sections.css` | acrescido do estilo `.statement` (bandas D3/D4) |
| `16-CENAS-IMAGENS.md` | descrição das 4 cenas de atmosfera |
| `17-PROTOCOLO-GERACAO-IMAGENS.md` | protocolo passo a passo pro Gemini gerar as imagens |
| `15-IMAGENS-...md` | **marcado como superado** — confirmar que não é mais citado como válido |

---

## 3. O que auditar — por dimensão (seja implacável em cada uma)

### A. Honestidade factual
- Alguma afirmação sobre o produto que **não** seja verificável? (ex.: recurso, número, "tempo real",
  depoimento). Cheque cada frase de `index.html` contra os fatos do `14-COPY` e do contexto do app.
- As regras do `14-COPY` (topo do arquivo) proíbem: número de tempo fixo, prova social inventada,
  "em tempo real", roadmap como pronto. **Alguma foi violada no `index.html`?**

### B. Fidelidade à decisão "storytelling / página única"
- O `index.html` **abre com usinagem/atmosfera** (correto) ou com **tela de sistema** (violação do
  princípio "zero sistema no hero")? → **checar o slot de imagem do hero explicitamente.**
- O corpo tem **no máximo 2 telas de sistema**? Conte os placeholders de imagem de sistema no HTML.
- Restou algum resíduo de A/B/C (arquivos `a/b/c.html`, texto "versão A", roteamento por versão) que
  contradiga a decisão de página única? Vasculhe `site/v3/` e o `13`.

### C. Consistência interna (a mais provável de pegar erro)
- Os **placeholders de imagem** do `index.html` batem com o mapa imagem→beat do `11`/`ESTRUTURA-D`?
  Ou o autor deixou rótulos antigos (ex.: `SOL-01`, `HERO-01`) que são da **página descartada**?
- Os **nomes de cena** do `16`/`17` batem com os beats do `ESTRUTURA-D`? (D1 hero, D2 dor, D3 custo,
  D7 fechamento). Falta alguma cena que o arco pede? Sobra alguma que o arco não pede?
- `13` ainda menciona blocos/seções que não existem mais na página única?

### D. Qualidade e fidelidade da copy
- O texto no `index.html` é **exatamente** o das variações ⭐ do `14-COPY`, ou o autor parafraseou/
  inventou? Compare parágrafo a parágrafo (Herói, Dor, Custo, Virada, Revelação, Prova+Oferta, Fechamento).
- A FAQ do `index.html` tem respostas **factuais** (o `14-COPY` não fornece copy de FAQ — o autor
  escreveu do zero; as respostas são verdadeiras e alinhadas aos fatos do produto?).

### E. Qualidade das cenas e dos prompts de imagem
- As descrições do `16` são **específicas e distintas** entre si, ou genéricas/intercambiáveis?
- A "linguagem de cor" (azul frio = tensão/empresa; laranja = ação, sutil) está **aplicada de forma
  diferente em cada cena** (arco de cor) ou é só enfeite repetido?
- Os prompts do `17` **traduzem fielmente** cada cena? Um prompt geraria mesmo a emoção descrita?
- O protocolo tem de fato **gate de validação por imagem** (uma por vez, parada pra aprovar)? Ou é só
  uma lista disfarçada de "processo"?
- Faltou instrução crítica pro Gemini (proporção, sem texto na imagem, área pro título, versão mobile)?

### F. Técnica / Design System
- As classes usadas no `index.html` (`.statement`, `.card-grid`, `.pillar`, `.eyebrow`, `.hero`, etc.)
  **existem** no CSS de `site/v3/assets/css/`? Alguma referência quebrada?
- `.statement` foi adicionado ao `sections.css` — está **coerente** com os tokens do DS (cores, escala)?
- Antipadrões do DS (§5): emoji em elemento estrutural, laranja fora de CTA, IA como prova de produto —
  **algum aparece no `index.html`?**
- Acessibilidade básica: SVGs decorativos com `aria-hidden`? Form com `label`/`aria-live`? Contraste?

### G. Caça à "economia de trabalho" (o que o Mestre mais quer saber)
- O autor **abriu/verificou** o que afirmou, ou deduziu de documento? (ex.: afirmou que imagens de
  atmosfera "existem" — elas existem mesmo em `site/assets/img/`? conferir por `ls`.)
- Há afirmação de "pronto/verificado" que não foi realmente testada? (o autor **não** conseguiu abrir a
  página no navegador nesta sessão — então nenhuma validação visual real foi feita. Isso está admitido
  ou foi mascarado?)
- O `index.html` foi construído **antes** da correção do contexto de imagem — procure a contaminação.

---

## 4. Pontos que o próprio autor suspeita (comece por aqui — economia de tempo)

O autor declara honestamente onde acha que errou. **Confirme ou refute cada um com evidência:**

1. **Hero do `index.html` com imagem de sistema (provável defeito).** O autor construiu o `index.html`
   ainda usando placeholder `[ SOL-01 · compositor ]` no herói. Isso **contradiz** o princípio "zero
   sistema no hero; abertura é atmosfera de usinagem" (`11` §D1). Verifique e, se confirmado, é correção
   obrigatória: o hero deve ser a CENA 1 (fábrica/máquina).
2. **Placeholders do corpo com nomenclatura antiga** (`SOL-01/02`, `DEMO-01`) herdada da página
   descartada, em vez dos nomes de cena/beat do storytelling. Verifique todos os slots de imagem.
3. **Nenhuma validação visual real** — a página não foi aberta em navegador nesta sessão (extensão do
   Chrome não conectou). Logo, layout/quebra/responsividade do `index.html` **não** foram observados.
4. **Imagens de atmosfera existentes não foram inspecionadas visualmente** — o autor as descreveu a
   partir dos documentos, não abrindo os `.webp`. Pode haver descolamento entre a cena descrita no `16`
   e o que a imagem antiga realmente mostra.
5. **DS pede versão mobile de tudo** (desktop E mobile — regra do projeto). O `index.html` é responsivo
   de verdade ou só herda o CSS e ninguém testou o mobile?

---

## 5. Processo da auditoria (como conduzir e reportar)

1. Leia as 5 fontes de verdade da §1.
2. Percorra cada artefato da §2 e cada dimensão da §3. Confirme/refute a §4.
3. Para **cada achado**, reporte neste formato:
   - **[Severidade]** `arquivo:linha` — descrição do problema — **evidência** (o que a fonte de verdade
     diz × o que o artefato faz) — **correção sugerida**.
   - Severidades: **BLOQUEADOR** (viola decisão/fato aprovado) · **ALTO** (inconsistência real) ·
     **MÉDIO** (qualidade/robustez) · **BAIXO** (polimento).
4. Ao fim, um **veredito**: o trabalho está fiel ao storytelling aprovado e honesto, ou não? Liste os
   BLOQUEADORES primeiro.
5. **Não corrija nada** — só aponte. As correções voltam pro autor original aplicar.

## 6. Regras do auditor
- Ceticismo por padrão: se algo "parece ok" mas você não checou contra a fonte, marque como **não
  verificado**, não como aprovado.
- Sem elogio de preenchimento. Um relatório sem achados só é aceitável se você **provar** que checou tudo.
- Prefira `Grep`/`Read` direto; não confie em resumo. Conte os itens (imagens de sistema, cenas, beats).
- Se encontrar um erro que o autor **não** listou na §4, destaque — é o mais valioso.
