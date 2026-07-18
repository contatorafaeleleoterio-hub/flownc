# EVIDÊNCIA TESTADA — GoodUI (camada causal do validador)

**O que é:** colheita da parte **gratuita** do GoodUI (goodui.org), coletada em
2026-07-18. São **A/B tests reais com lift medido** — cada linha é "trocar X por Y
rendeu +Z% de conversão". Serve pra **calibrar direção e pesos** dos itens do checklist
com respaldo causal (recomendação nº 2 de `RECOMENDACOES-CALIBRACAO.md` §0), **não** pra
tirar mediana estrutural.

**Como ler (2 ressalvas honestas):**
1. **Cada caso é n=1**, num produto específico (site de ingresso, seguro, decoração…),
   não no FlowNC. É evidência de **direção**, não regra. Por isso a coluna
   **Transfere?** (alta/média/baixa) pesa o quanto vale pro nosso caso — LP de
   ferramenta técnica com **gate de e-mail** e **beta grátis** (sem carrinho, sem preço).
2. O **número fino** (screenshot, amostra, método) é pago no GoodUI (Solo US$60/mês). Só
   a manchete + lift + tipo de página são gratuitos — foi o que se coletou aqui.

---

## 1. Os 26 casos testados (gratuitos, com lift)

| # | Mudança testada | Lift | Métrica | Página | Empresa | → item | Transfere? |
|---|---|---|---|---|---|---|---|
| 21 | Melhor que um pop-up modal (inline no lugar do modal) | **+191%** | Cadastros | Home | Goodui.org | **G3** | **alta** |
| 9 | "Cobrindo o básico" (deixar claro o quê/pra quem/por quê) | **+232%** | Cadastros | Home | Nousdecor | **A2/B1** | **alta** |
| 3 | Alargar o funil (menos barreira pro cadastro) | **+49%** | E-mails | Lead page | Deedgrabber | **G1** | **alta** |
| 8 | "Nos dá sua atenção?" (destacar o CTA de e-mail) | **+31%** | E-mails | Home | Goodui.org | **C/G3** | **alta** |
| 5 | Palavras + formulário juntos (copy junto do campo) | **+28%** | Cadastros | Lead page | Prizegrab | **G1** | **alta** |
| 25 | Tranquilização gradual (reassurance ao longo da página) | **+20%** | Vendas | Home | WPallimport | **E1** | **alta** |
| 20 | Seis tranquilizações pra mais vendas | **+17%** | Contas pagas | Home | Covenanteyes | **E1/E2** | **alta** |
| 7 | "Uma coisa leva à outra" (caminho único guiado) | +21% | Trial | Home | Findsomeone | **F1** | média |
| 16 | Avaliações de clientes no meio do ruído | +7,8% | Compras | Home | Site de ingresso | **D1/D3** | média |
| 18 | "Melhora agora, mede depois" (limpar o funil de cadastro) | +33% | Cadastros | Funil signup | Massagebook | **G1/F1** | média |
| 17 | Melhor tentativa pra mais cadastros | +15% | Cadastros | Home | Scoutapp | **A/B** | média |
| 10 | Achar vencedor em tráfego baixo (método p/ pouca visita) | +46% | Compras | E-book | Busyteacher | *(método)* | média |
| 14 | "Algumas coisas nem precisam de teste" (corrigir o óbvio) | +58% | Leads | Dashboard | Theorytestpro | *(método)* | média |
| 24 | Pressão de "faltam 5 dias" (urgência) | **−4%** | Compras | Home | 5DayDeal | **G3** (negativo) | **alta** |
| 23 | Quiz gradual antes do cadastro (multi-passo) | **−14%** | Cadastros | Home | Theorytestpro | **G1** (negativo) | **alta** |
| 26 | Mostrar o melhor preço no carrinho | +2,6% | Vendas | Carrinho | Adoramapix | (oferta) | baixa |
| 6 | Fechar a lacuna do checkout | +8% | Receita | Preço | Findsomeone | (oferta) | baixa |
| 4 | Empurrão pro plano melhor | +48% | Compras | Preço | Poll-app | (oferta) | baixa |
| 12 | Melhor usabilidade, melhor negócio | +24% | Compras | Seleção assento | Ingresso | (usabilidade) | baixa |
| 11 | Checkout skeumórfico | +34% | Compras | Checkout | Ingresso | (checkout) | baixa |
| 15 | Falhas, reteste e 1 checkout vencedor | +17% | Compras | Checkout | Ingresso | (checkout) | baixa |
| 13 | "Menor esforço primeiro" | +25% | Contas pagas | Home | Olark | *(método)* | baixa |
| 22 | Persistência e iteração | +22% | Cadastros | Home | Checkineasy | *(método)* | baixa |
| 19 | "Quando o 1º melhor não bastou" | +15% | Cadastros | Signup | Checkineasy | *(método)* | baixa |
| 2 | "Na terceira é que vai" | +12% | Trial | Home | Managewp | *(método)* | baixa |
| 1 | "Nosso primeiro teste" | +53% | Cotações | Quoter | Seguradora | *(método)* | baixa |

## 2. Padrões nomeados coletados (grátis; direção testada)

Só 11 dos ~141 apareceram sem login — os mais relevantes pra nós:
- **#41 Sticky Call To Action** → confirma o CTA fixo da LP (já temos). → **C3**
- **#11 Gradual Reassurance** / **#15 Bulleted Reassurances** → tranquilização em lista ao longo da página. → **E1/E2**
- **#113 More Or Fewer Plans** / #114 preços mais/menos visíveis → oferta. → (baixa: beta grátis)
- **#98 Auto Suggest** → ajuda no preenchimento de campo. → **G1**
- #26 Cart Reminder, #37 List/Grid, #82 Onboarding Callouts, #92 Already Viewed, #93 Auto Next, #141 Botão quadrado/arredondado → contexto e-commerce/app, baixa transferência.

---

## 3. O que a evidência diz pro NOSSO validador (síntese)

Filtrando pelo que transfere (alta), o padrão é forte e consistente:

1. **Tranquilizar perto da conversão paga muito** (#9 +232%, #25 +20%, #20 +17%,
   padrões #11/#15). → **Sustenta manter E (Ansiedade) com peso alto** e reforça
   **E1/E2** como itens de alavancagem. Bate com o achado da rodada #1 (E2 é o conserto
   de maior peso).
2. **Menos fricção no formulário vence; multi-passo perde** (#3 +49%, #5 +28%, e o
   **negativo #23 −14%** do quiz gradual). → **Sustenta G1 com peso alto** e valida o
   formulário de 1 campo da LP v4.
3. **Pop-up/modal agressivo atrapalha** (#21 **+191%** ao trocar modal por inline). →
   **Sustenta G3**; nada deve competir com o CTA. A LP v4 já não usa pop-up.
4. **Urgência falsa pode dar tiro no pé** (#24 **−4%** com pressão de prazo). → Evidência
   **contra** inventar escassez/contagem regressiva. Combina com a regra do FlowNC de
   não usar prova/pressão falsa.
5. **Clareza do básico é o maior salto isolado** (#9 +232% "cobrindo o básico"). →
   Reforça **A2/B1** (o quê, pra quem, por quê) como base de tudo.

**Conclusão pra calibração:** a evidência **valida os pesos atuais** (MECLABS: B×3, A×2,
E×2, G×2) — em especial **E e G altos**. Não há motivo, com esses dados, pra rebaixar
Ansiedade ou Fricção. A Prova (D) tem suporte (#16 reviews +7,8%), mas fraco e de
e-commerce — coerente em mantê-la peso ×1 por enquanto.

---

## 4. Limites e o que ainda falta

- Isto calibra **direção e peso**, não os **limiares estruturais** (nº de seções,
  palavras do H1…). Esses continuam precisando de **LPs reais de ferramenta técnica**
  raspadas (parte estrutural — pendente; ver `RECOMENDACOES-CALIBRACAO.md` §1).
- Os casos são de 2014–2016 e de outros nichos — usar como direção, não como número a
  copiar. Reavaliar se o Mestre assinar o datastore pago (634 testes, filtráveis por
  tipo de tela) — aí dá pra pegar só os de "signup/lead/download".

**Fonte:** goodui.org — [26 Datastories](https://goodui.org/datastories/) ·
[Patterns](https://goodui.org/patterns/) (coleta gratuita, 2026-07-18).
