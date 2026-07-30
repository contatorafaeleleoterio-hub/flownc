# Relatório de Monetização — FlowNC

> Criado: 2026-07-30 · Status: **relatório de confirmação — aguarda decisão do Mestre**
> Objetivo: consolidar, em um único lugar, tudo que já foi decidido sobre cobrança, tudo que já foi prometido em público, o que ainda está em aberto e o que precisa ser decidido **antes** de enviar o app aos primeiros testadores.
> Fontes conferidas: `docs/PLANEJAMENTO/PLANO-BETA-TESTADORES.md`, `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` (Anexo D), `docs/marketing/CONTEXTO-ESTRATEGICO.md`, `docs/marketing/RESPOSTAS-CRITICAS.md`, `docs/marketing/01-COPY-PAGINA.md`, `site/index.html`, `flownc/core/beta_guard.py`.

---

## 1. Resposta curta

**O modelo de cobrança e o valor NÃO foram decididos.** Nenhum documento do projeto contém um preço em reais. O que existe é:

- A **fase beta grátis** está 100% decidida, documentada e já implementada no código.
- O **formato de cobrança** foi escrito na página de vendas como **licença anual** (assinatura), mas isso nunca passou por uma decisão formal registrada — entrou pela copy.
- **Preço, nomes dos planos, condição de fundador e prazo de garantia** continuam listados como **pendências do Mestre** desde 02/07/2026.

Ou seja: dá para enviar o beta aos testadores hoje sem risco técnico, mas **a "condição de fundador" já foi prometida no site sem ter conteúdo definido** — isso precisa ser resolvido antes da divulgação (ver §6).

---

## 2. O que JÁ está decidido e travado

| Item | Decisão | Onde está | Situação |
|---|---|---|---|
| Fase atual | **Beta gratuito**, acesso completo, sem cartão | `PLANO-BETA-TESTADORES.md` | ✅ no ar |
| Fim do beta | **01/09/2026** (data fixa embutida no build) | `flownc/core/beta_guard.py` (`BETA_EXPIRY`) | ✅ implementado |
| Aviso de fim | Faixa nos **últimos 7 dias** + tela de expirado com link de volta ao site | `beta_guard.py` (`WARNING_DAYS = 7`) | ✅ implementado |
| Distribuição | ZIP portátil no **GitHub Releases**, sem instalador, sem admin | Etapa 4 do plano do beta | ✅ no ar |
| Porta de entrada | **E-mail antes do download** (formulário → Cloudflare D1); portão suave, nunca bloqueia o download | Anexo D, rodada 2 | ✅ no ar |
| Canal de contato | `contato.flownc@gmail.com` | Anexo D, item 5 | ✅ definido |
| Contrapartida do testador | Acesso grátis **em troca de feedback/depoimento** | Bloco de Fundador do site | ✅ no ar |
| CNPJ / Nota Fiscal | Fora do escopo por enquanto | Anexo D | ✅ decidido (adiado) |
| Assinatura digital do .exe | Só no lançamento pago (~US$100–400/ano) | Etapa 4 do plano do beta | ✅ decidido (adiado) |

**Estrutura de planos prevista para o lançamento** (planejada, sem valores): Trial 30 dias sem cartão · Assinatura mensal/anual · Licença perpétua · pagamento por **Pix e cartão** · **garantia de 30 dias** de reembolso.
Fonte: `04-PESQUISA-PAGINA-VENDAS.md`, Bloco 7 / OFERTA-01. Nunca foi confirmada pelo Mestre.

---

## 3. O que já foi prometido em público (isso amarra a decisão)

O site no ar (`site/index.html`) já diz, com todas as letras:

1. **"O app solicitará que você baixe a nova versão ou realize a assinatura da licença anual"** (FAQ, fim do beta) → o público já foi informado que o modelo é **anual**.
2. **"O custo anual será menor que o valor de uma única fresa de topo média"** → âncora de preço já pública. Pelos números do próprio projeto (`CONTEXTO-ESTRATEGICO.md`), fresa de topo/insertos = **R$ 150 a R$ 600**. Na prática isso fixa um **teto de ~R$ 600/ano**.
3. **"Preço extremamente amigável para a realidade das usinagens brasileiras, com pagamento por Pix e emissão de Nota Fiscal"** → Pix e **NF prometidos** (mas CNPJ está fora do escopo — ver §5).
4. **"Quem participa do beta garante o direito de adquirir as licenças comerciais permanentes com a maior condição de desconto exclusiva de lançamento"** → fundador promete **licença permanente com desconto**.
5. **"O preço oficial será anunciado antes do encerramento do beta"** → prazo público: o preço tem que estar definido **antes de 01/09/2026**.
6. Tabela comparativa mostra a linha "Preço em R$: **Grátis no Beta**" contra "US$ 250 a US$ 575" dos concorrentes.

---

## 4. O que NÃO está decidido (pendências abertas)

Copiadas do Anexo D de `04-PESQUISA-PAGINA-VENDAS.md`, todas ainda abertas:

1. **Preços e nomes dos planos** (mensal/anual e perpétua, em R$).
2. **Prazo de garantia do lançamento** — o documento padronizou **30 dias**, falta o Mestre confirmar.
3. **Condição de fundador** — qual é o benefício comercial real do testador. Marcado como `[FALTA]` em `RESPOSTAS-CRITICAS.md` e `CONTEXTO-ESTRATEGICO.md`.
4. **Condição de lançamento** — preço promocional com data (única urgência permitida pelo documento).

---

## 5. Contradições a resolver antes de falar com testador

- **"Assinatura anual" × "licença permanente":** a FAQ do site fala em *assinatura da licença anual*; o bloco de Fundador fala em *licenças comerciais permanentes*. São modelos diferentes. Um testador que ler os dois vai perguntar.
- **Nota Fiscal × CNPJ fora do escopo:** o site promete emissão de NF, mas o CNPJ está adiado por decisão do Mestre. Sem CNPJ (ou MEI) não há NF — e sem CNPJ o Pix é pessoa física, o que reduz a confiança do decisor (dono de usinagem) na hora de comprar. **Isso não bloqueia o beta grátis, mas bloqueia a venda.**

---

## 6. Recomendação (proposta a aprovar — nada disso está decidido)

### 6.1 Modelo

**Assinatura anual como plano principal**, com mensal disponível só como porta de entrada cara. Motivo: já é o que o site prometeu, é o que sustenta suporte e atualizações contínuas, e evita o problema do concorrente perpétuo (G-Wizard descontinuou e deixou clientes órfãos). A **licença perpétua fica reservada como o prêmio do fundador** — assim as duas frases do site deixam de se contradizer e a perpétua vira escassez real e honesta.

### 6.2 Valores propostos

| Plano | Valor proposto | Racional |
|---|---|---|
| Trial | **30 dias, sem cartão** | Padrão do setor (CIMCO, Predator, NCPlot) |
| Mensal | **R$ 69/mês** | Existe para empurrar o anual; ninguém deve escolher |
| **Anual (principal)** | **R$ 490/ano** (≈ R$ 41/mês) | Abaixo do teto público de "uma fresa de topo"; ~1/3 do Predator (US$250 ≈ R$1.400) |
| Fundador (beta) | **R$ 290/ano, congelado enquanto renovar** | Desconto de 40% e vitalício no valor — cumpre "a maior condição de desconto" |
| Perpétua | **R$ 1.290** (uma vez) | ≈ 2,6 anos de anual; só para quem recusa recorrência |

Referência de mercado (de `CONTEXTO-ESTRATEGICO.md`): Predator US$ 575 perpétua / US$ 250 ano · G-Wizard US$ 99 ano / US$ 299 vitalício · NCPlot US$ 299 licença única. O FlowNC entra bem abaixo, o que é coerente com o posicionamento "feito para a realidade brasileira".

### 6.3 Condição de fundador — proposta concreta

Para quem baixar o beta **e** devolver feedback (ou depoimento com nome/foto):

- **R$ 290/ano vitalício** (o valor nunca sobe enquanto a assinatura estiver ativa), **ou**
- **licença perpétua por R$ 690** (metade do preço cheio), escolha do testador;
- **acesso ininterrupto** na virada de 01/09/2026 (não fica sem app enquanto decide);
- nome no crédito de fundadores dentro do app, se autorizar.

Vantagem: é concreto, cabe numa frase de e-mail e resolve a única promessa vaga que já está no ar.

---

## 7. O que precisa ser decidido ANTES da divulgação (próximos dias)

Ordem de prioridade para os primeiros testadores:

1. **Definir a condição de fundador** (§6.3) — é a única promessa pública sem conteúdo. Sem ela, o convite ao testador não pode ser específico.
2. **Escolher o modelo** (anual como principal + perpétua como prêmio de fundador) e **corrigir a FAQ do site** para eliminar a contradição da §5.
3. **Decidir se anuncia o preço agora ou só perto de 01/09** — recomendação: **não anunciar o valor cheio ainda**; anunciar só a condição de fundador. Preço público sem prova social ainda derruba conversão do beta.

Nada disso bloqueia o download em si: o beta está funcional, com expiração, aviso e canal de feedback prontos.

## 8. Pode ficar para depois (pós-beta, antes de 01/09/2026)

4. Confirmar **garantia de 30 dias** de reembolso.
5. Resolver **CNPJ/MEI** — pré-requisito de Pix empresarial e Nota Fiscal (ambos já prometidos no site).
6. Escolher **meio de cobrança** (recomendado: gateway com Pix recorrente e cartão; assinatura recorrente por Pix exige gateway, Pix avulso não renova sozinho).
7. Implementar o **controle de licença de verdade** no app (hoje só existe a trava de data do beta — `beta_guard`). Sem isso não há como distinguir quem pagou de quem não pagou.
8. Definir a **condição de lançamento datada** (promoção com prazo real).
9. Publicar os **cards de preço** (OFERTA-01) na página, substituindo o bloco "grátis no beta".

---

## 9. Resumo em uma frase

Está decidido **como o beta funciona**; não está decidido **quanto e como se cobra**. O site já comprometeu o formato (**anual**), o teto (**menos que uma fresa de topo, ~R$ 600/ano**) e o prazo (**preço anunciado antes de 01/09/2026**) — falta o Mestre aprovar valor, condição de fundador e garantia, sendo que **só a condição de fundador é urgente** para começar a divulgar.
