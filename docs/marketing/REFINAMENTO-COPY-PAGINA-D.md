# REFINAMENTO-COPY-PAGINA-D.md — Análise e Refinamento da Página Canônica (Versão D · Storytelling)

> **Versão 1.0 · 15 de Julho de 2026**
> Mesmo método do [REFINAMENTO-AUDITORIA-COPY.md](REFINAMENTO-AUDITORIA-COPY.md), agora aplicado à **página que virou a raiz canônica** (`site/index.html`, ex-`site/v3/d.html`).
> A página antiga (blocos 1–9, estrutura AIDA) foi arquivada em `site/_paginas-arquivadas/`. O documento anterior era sobre ela; **este o substitui como base de decisão de copy.**
> Para cada item: diagnóstico + **2 versões refinadas** prontas pra você escolher (A/B). Nada vai pro ar sem sua aprovação e sem passar pelo contrato `01-COPY-PAGINA.md`.

---

## 1. RELATÓRIO ANALÍTICO

A página D é **estruturalmente muito boa**: narrativa de "loop aberto" (o frio na barriga às 23h) que fecha no final, sem depoimento inventado, com tom certo pro operador. O refinamento não mexe no arco — mexe em quatro pontos de atrito reais:

1. **Excesso de texto acima da dobra.** O hero empilha eyebrow + título + parágrafo de 5 frases + fine print + frase-gancho. É muita leitura antes de qualquer prova. Risco de perder o operador apressado logo na entrada.
2. **O argumento de custo (D3) perdeu a âncora concreta.** A versão antiga tinha R$ de hora-máquina e de fresa; a D trocou por "um minuto vira uma tarde". Ganhou em emoção, perdeu a régua financeira que convence **dono/gestor** (quem assina a compra depois). Vale reforçar sem virar "papo de vendedor".
3. **A prova de compatibilidade e de gratuidade aparece tarde.** Máquinas suportadas e "roda offline / grátis" só surgem lá embaixo, na oferta. Quem decide rápido quer isso mais cedo.
4. **Sumiu o gancho de "Fundador".** A página antiga amarrava o beta a uma vantagem comercial permanente (desconto vitalício). A D não menciona — é uma decisão comercial sua (pode ser proposital pra não prometer preço), mas fica registrado como escolha, não esquecimento.

Pontos que **já estão bons e não recomendo mexer:** SmartScreen suavizado, "sem depoimento inventado", fechamento que fecha o loop, FAQ enxuta.

---

## 2. SUGESTÕES DE COPY REFINADAS (BLOCO A BLOCO)

### D1 — HERO (CENA)
*Foco: aliviar a carga de texto acima da dobra sem matar a cena.*

#### Item 1.1: Subtítulo do Hero (hoje com 5 frases)
* **Problema:** parágrafo longo demais pra primeira coisa que se lê. A cena é boa, mas pode ser cortada pela metade sem perder força.
* **Versão A (enxuta, mantém a cena):**
  ```text
  São 23h. Faltam 18 programas com a mesma troca de ferramenta, e você abre um por um no Bloco de Notas — com a máquina esperando e o medo de um código passar batido. Esse frio na barriga tem conserto.
  ```
* **Versão B (direta ao benefício):**
  ```text
  Faça a troca uma vez e aplique na fila inteira de programas — vendo o que muda em cada um antes de gravar. Sem abrir arquivo por arquivo, sem medo de deixar passar erro.
  ```

#### Item 1.2: Eyebrow / categoria (hoje "Para quem edita programa CNC um por um")

> ⚠️ **SUPERADO pela decisão de posicionamento (12/07/2026 — `08-DECISOES.md` `#16`):** a categoria oficial é **"Editor CNC"**, e "edição em lote" é o **diferencial**, não a categoria. As versões A/B abaixo usavam "Editor CNC em lote"/"Editor de G-code em lote" como rótulo de categoria — **descontinuado**. Usar em vez disso: `Editor CNC · edição em lote` ou `Editor CNC · para quem edita programa um por um`.

* **Problema:** não nomeia a categoria do produto, o que ajuda reconhecimento e busca. A frase atual é boa de dor, fraca de categoria.
* **Versão A (categoria + dor) — ~~"Editor CNC em lote · Para quem edita programa um por um"~~ → corrigida:**
  ```text
  Editor CNC · Para quem edita programa um por um
  ```
* **Versão B (categoria + português) — ~~"Editor de G-code em lote · 100% em português"~~ → corrigida:**
  ```text
  Editor CNC · edição em lote · 100% em português
  ```

---

### D3 — O CUSTO (A CONTA)
*Foco: devolver uma âncora concreta sem quebrar o tom narrativo.*

#### Item 3.1: Linha de custo (hoje "A troca leva um minuto. O jeito manual vira uma tarde.")
* **Problema:** ótima imagem, mas sem régua de dinheiro o dono não sente o tamanho. Dá pra manter a frase e acrescentar uma âncora leve.
* **Versão A (tempo + custo implícito, sem número duro):**
  ```text
  A troca em si leva um minuto. O jeito manual transforma esse minuto numa tarde — e uma tarde de fuso parado é a conta mais cara da fábrica.
  ```
* **Versão B (com âncora de mercado, discreta):**
  ```text
  A troca em si leva um minuto. O jeito manual transforma esse minuto numa tarde inteira — e cada hora de centro de usinagem parado custa, no Brasil, de R$ 150 a R$ 250.
  ```

---

### D5 — A REVELAÇÃO
*Foco: adiantar a prova de compatibilidade para dentro da explicação.*

#### Item 5.1: Fecho da seção (hoje "Editor código a código, realce por família e biblioteca por máquina existem também")
* **Problema:** é o lugar natural pra dizer QUAIS máquinas, mas isso só aparece na oferta. Antecipar reduz a dúvida "será que serve pra mim?".
* **Versão A (adiciona compatibilidade):**
  ```text
  Editor código a código, realce por família e biblioteca por máquina existem também — e ele lê G-code de Fanuc, Siemens, Haas, Mazak e Heidenhain. Tem mais lá dentro, na demo.
  ```
* **Versão B (foco no "serve pra mim"):**
  ```text
  Se o seu programa é texto (.nc, .txt, .min e afins), o FlowNC abre — Fanuc, Siemens, Haas, Mazak, Heidenhain. Editor código a código, realce por família e biblioteca por máquina também estão lá dentro, na demo.
  ```

---

### D6b — OFERTA
*Foco: (opcional) reintroduzir a vantagem de Fundador, se você quiser mantê-la.*

#### Item 6.1: Reforço de vantagem do beta (hoje ausente)
* **Problema:** o beta é gratuito, mas não há motivo pra agir AGORA em vez de depois. Uma condição de fundador cria urgência honesta.
* **Versão A (fundador com desconto — se aprovar a promessa comercial):**
  ```text
  Quem entra no beta e manda feedback vira Membro Fundador: garante desconto permanente quando a versão paga for lançada.
  ```
* **Versão B (sem promessa de preço, só pertencimento):**
  ```text
  Você está entrando cedo: o feedback de quem usa agora molda o FlowNC — e fica registrado como um dos primeiros a rodar.
  ```
* **Nota:** esta é uma **decisão comercial sua** (promete preço futuro ou não). Se não quiser prometer nada, o item some.

---

## 3. O QUE NÃO MEXER (deliberadamente)

- SmartScreen (já suave e amigável).
- "Sem depoimento inventado. A prova é você fazer." (âncora de confiança da página).
- Fechamento D7 (fecha o loop do hero — é o ponto mais forte da copy).
- FAQ (enxuta e clara).

---

## 4. PRÓXIMO PASSO

Você escolhe A/B (ou "deixa como está") item a item. O que for aprovado eu aplico em `site/index.html` via contrato `01-COPY-PAGINA.md`, e a página republica no deploy.
