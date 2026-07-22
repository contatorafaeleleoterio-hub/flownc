# 11 — Documento Técnico: Modelo Freemium do FlowNC

**Escopo:** decisões de distribuição gratuita, eixo de limitação do tier grátis e empacotamento
de funções pagas. Documento neutro — lista opções com as condições em que cada uma é viável ou
deve ser evitada, sem recomendação editorial. Fonte: análise da sessão 2026-07-22.

---

## 1. Contexto

- Produto: Editor CNC desktop (Windows, offline-first). Diferencial: edição em lote de G-code.
- Usuário = operador/programador/fresador dentro de uma empresa (o usuário e a empresa não são separáveis na prática).
- Objetivo: adoção ampla + receita recorrente sustentável.
- Dado disponível: 1 validação de usuário real (fresador, 1 fábrica, 1 tipo de trabalho). Peso alto, amostra n=1.

---

## 2. Eixo de limitação do tier grátis — comparação

| Eixo | Como funciona | Viável quando | Evitar quando |
|---|---|---|---|
| **Uso / tamanho de lote** | Grátis até N programas por lote; ilimitado no pago | O valor é graduável e não há substituto grátis para o volume alto | — (é o eixo com fuga grátis mais fraca) |
| **Tempo (trial/expiração)** | Acesso expira em data/prazo | Vendas assistidas com prazo curto e follow-up humano | Ferramenta de fluxo contínuo de produção — cria ansiedade e bloqueia adoção de workflow |
| **Identidade (pessoa vs. empresa)** | Grátis só para pessoa física | Existe segmento hobbista real + alavanca legal/marca que force o comercial a pagar | Usuário e empresa são inseparáveis e não há hobbista (caso do FlowNC) — portão inexequível |
| **Função (feature-gating)** | Grátis dá funções básicas; pago dá avançadas | A função paga não tem substituto grátis fácil | A função paga tem substituto grátis trivial (ex.: editar 1 arquivo = Bloco de Notas) |

**Princípio transversal:** um muro de conversão só converte quando a alternativa grátis é dolorosa.
Muro sem fuga grátis (editar 30 programas de uma vez) é forte; muro com fuga grátis de segundos
(editar 1 arquivo no Bloco de Notas) é fraco.

---

## 3. Opções VIÁVEIS

1. **Freemium com teto por tamanho de lote.** Grátis útil de verdade em lotes pequenos; volume alto é pago. Sem substituto grátis para o volume.
2. **Grátis sem expiração.** Remove a ansiedade de perda de acesso e permite investir workflow na ferramenta.
3. **Reservar o painel novo e funções novas ao tier pago.** Valor novo nasce pago — ninguém perde o que já tinha, zero revolta.
4. **Visualização inline grátis** como recurso de confiança/verificação (ver o que mudou).
5. **Edição inline no pago** como bônus secundário (não como isca principal de conversão).
6. **Fluxo de reset do limite explícito e limpo**, comunicando "grátis vai até N — assine para volume total" (limite de propósito, não erro).
7. **Preço de fundador/early-adopter por tempo limitado no tier PAGO** — cria urgência de compra sem ameaçar o usuário do grátis.

### Modelos de monetização candidatos (sem substituto grátis fácil)
- Receitas/templates de edição reutilizáveis (salvar troca padrão e reaplicar).
- Verificação automática pós-edição (checagem de sintaxe/anomalia).
- Modo recursivo (pasta + subpastas de uma vez).
- Histórico e desfazer de lote inteiro (rollback).
- Biblioteca de perfis de máquina (Fanuc/Haas/Siemens) como add-on.
- Licenciamento por seat (usuário nomeado) em vez de por máquina física.
- Licença por planta com painel de uso para o dono (expansão B2B).
- Pré-pagamento anual com desconto (trava caixa, reduz churn).

---

## 4. Opções a EVITAR (com o mecanismo do problema)

1. **Grátis total, ilimitado e permanente do núcleo.** Entrega de graça a função que alivia a dor central e ancora o mercado em preço zero — repricing posterior é quase irreversível e dispara churn/revolta em base maior.
2. **Portão "pessoa física sim, empresa não".** Inexequível: o usuário é a empresa; não há como distinguir tecnicamente. Resultado: downloads sem MRR ou bloqueio do próprio comprador.
3. **Trial por tempo / expiração como limite do grátis.** Cria bloqueio psicológico em ferramenta de fluxo contínuo; usuário não investe workflow no que pode se autodestruir.
4. **Feature-gating de função com substituto grátis trivial** (ex.: travar edição de 1 arquivo enquanto o Bloco de Notas faz de graça em segundos). Muro no ponto mais fácil de pular = conversão fraca.
5. **Investir engenharia em editor de texto avançado (editor 2D).** Editor de texto não é fosso competitivo; concorre com um oceano de alternativas grátis. Custo de manutenção sem retorno de cobrança.
6. **Fluxo de limite com aparência de erro/bug.** Um reset clunky é lido como "grátis quebrado" e derruba a confiança da marca.
7. **Presumir que "grátis = padrão da indústria".** Chão de fábrica não tem efeito de rede tipo app; adoção anda por confiança, demonstração e boca a boca offline. Preço zero não espalha sozinho; o gargalo é distribuição, não preço.

---

## 5. Decisões desta sessão

- Eixo do grátis = **tamanho de lote**, sem expiração.
- Teto grátis inicial = **5 programas por lote** (validado por 1 usuário real; a confirmar em amostra maior).
- Muro de conversão = **concentrado no volume de lote** (5 grátis → ilimitado pago).
- Editor 2D = **rebaixado de isca a bônus**: visualizar grátis, editar no pago; sem investimento adicional.
- Painel novo + funções novas = **tier pago**.

### 5.1 Decisão de lançamento (2026-07-22)
**Na fase de lançamento: todas as funções liberadas no grátis; a única limitação é 5 programas por lote.**
Descartado o modelo de cota mensal com reset/bloqueio — bloqueio no meio da produção destrói a
confiabilidade que faz virar padrão, e o custo marginal zero do software local não justifica cota
(ao contrário de ferramentas de IA, onde cada uso custa compute). Empacotamento por função e o
tier pago do painel novo entram depois, com base no comportamento real dos primeiros usuários.

---

## 6. Incertezas abertas e dado que as resolve

| Incerteza | Dado que resolve |
|---|---|
| O teto de 5 é generalizável? | Distribuição de tamanho de lote nos primeiros 20–30 usuários ativos. Metade em 8–10 → 5 aperta cedo; metade em 3–4 → 5 entrega valor demais de graça. |
| Taxa de conversão do muro de lote | % de usuários que esbarram no teto e assinam vs. que rodam múltiplos lotes de 5. |
| Sensibilidade a preço do tier pago | Teste A/B de faixa de preço no fundador/early-adopter. |

---

## 7. Aprendizados

1. **Muro só converte com fuga grátis dolorosa.** A força de um limite pago é inversamente proporcional à facilidade da alternativa grátis. Cobrar pelo que só o produto faz (volume em lote), não pelo que o Bloco de Notas também faz (editar 1 arquivo).
2. **Limitar por valor, não por tempo.** Em ferramenta de fluxo contínuo, expiração bloqueia adoção; teto de uso preserva permanência e ainda pressiona a conversão.
3. **Portão de identidade (pessoa vs. empresa) é inexequível** quando usuário e comprador são a mesma entidade física — não usar como mecanismo de cobrança.
4. **"Notepad já resolve" e "usar como isca" se contradizem.** Uma função sem valor não converte; uma função com valor não deve ser descartada. Decidir por uma leitura antes de empacotar.
5. **Não confundir adoção com receita.** Ubiquidade grátis sem caminho de conversão (ex.: NC Viewer, Notepad++) é fama sem negócio.
6. **Peso de dado de usuário real com transparência de amostra.** Validação de fresador n=1 é o melhor sinal disponível, mas exige confirmação em amostra maior antes de virar regra fixa.
7. **Benchmark aplicado, não copiado.** O tier "personal free" da Autodesk Fusion funciona por segmento hobbista + alavanca legal — condições ausentes no FlowNC; copiar o modelo sem as condições quebra.
