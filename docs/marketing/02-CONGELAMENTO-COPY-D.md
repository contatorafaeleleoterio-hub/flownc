# CONGELAMENTO-COPY-D.md — Headline e Copy Principal da Página D

**Status:** CONGELADO — decisão do Mestre, sessão 2026-07-12.

> **Regra:** a headline e a copy principal da página D NÃO podem ser alteradas sem aprovação explícita do Mestre. Qualquer variação só é permitida para **teste A/B controlado** em URL separada (ex.: `/d-var`), **nunca** editando o arquivo principal.

---

## Copy Congelada (Não Alterar)

### Headline H1 — D1 (CONGELADA)
```
A mesma troca em 30 programas. De uma vez.
```
**Decisão:** retirada de 3 candidatos (banco de copy) e aprovada como a única pra página D.
**Variação permitida APENAS em teste A/B:** sim, com novo arquivo (ex.: `d-alt.html`) e URL própria.
**Variação não permitida:** editar `site/v3/d.html` com outro H1.

### Sub-Headline — D1 (CONGELADA)
```
São 23h. Faltam 18 programas, e é a mesma troca de ferramenta em todos eles. Você abre um por um no Bloco de Notas, cansado, com a máquina esperando — sabendo que basta um código passar batido pra peça virar sucata e o turno virar retrabalho. Esse frio na barriga tem conserto. E é mais simples do que você imagina.
```
**Decisão:** cena narrativa aprovada (arco 7 beats, loop aberto).
**Variação permitida APENAS em teste A/B:** sim.
**Variação não permitida:** editar a cena no HTML principal.

### Eyebrow — D1 (CONGELADA)
```
Para quem edita programa CNC um por um
```
**Decisão:** retirada de 3 candidatos e aprovada como a única.

### Blocos de Dor — D2 (CONGELADA)
Os 4 cards de dor, na ordem e redação exata, conforme em `01-COPY-PAGINA.md` Parte D.

### Encerramento — D7 (CONGELADA)
```
O gargalo nunca foi a sua máquina. Era o Bloco de Notas.
São 23h. Os 18 programas já foram.
A troca feita de uma vez, conferida antes, relatório no fim. A máquina volta a rodar, e o frio na barriga fica no passado. A única diferença entre essa noite e as outras? Você baixou o FlowNC hoje.
```
**Decisão:** fechamento narrativo que paga o loop aberto em D1.

---

## Protocolo de Variação (A/B Teste)

Se o Mestre quiser testar uma variação da headline ou sub-headline:

1. **Criar novo arquivo:** `site/v3/d-[variacao].html` (ex.: `d-alt`, `d-v2`, `d-test-b`)
2. **Novo CSS se necessário:** `site/v3/assets/css/story-[variacao].css` (ou reusar)
3. **Nova URL:** `/d-[variacao]` (sem `d-alt` — respeitar a convenção de versão)
4. **Rastreamento:** registrar o teste em `01-COPY-PAGINA.md` como linha à parte ("Teste A/B — variação X em `/d-[var]`, headline/sub alterado em [data], resultado em [métrica]")
5. **Canônico:** arquivo principal `d.html` continua com copy congelada até decisão do Mestre

---

## O Que Não Pode Mudar Sem Aprovação

- ❌ H1 da página D (headline)
- ❌ Sub-headline narrativo (cena das 23h)
- ❌ Eyebrow de público
- ❌ 4 cards de dor (ordem ou redação)
- ❌ Encerramento narrativo (D7)
- ❌ CTA "Experimentar grátis" (está em contrato `01-COPY-PAGINA.md`)

## O Que Pode Mudar

- ✅ Placeholders (DEMO-01, PROVA-04 — substituir por conteúdo real)
- ✅ Imagens (se melhorar contraste/qualidade, sem mudar o beat)
- ✅ Teste A/B em arquivo separado (`d-alt.html` + nova URL)
- ✅ QA e bug fixes (layout, a11y, performance — sem tocar copy)

---

## Histórico

- **2026-07-12:** copy aprovada pelo Mestre; headline "A mesma troca em 30 programas. De uma vez." finalizada.
- **2026-07-12:** congelamento registrado neste documento.

**Responsável:** Mestre (Rafael). **Dúvidas ou mudanças:** Mestre aprova → agente aplica + registra changelog em `01-COPY-PAGINA.md`.
