# 12 — Contexto e Racional da Decisão de Freemium (Lançamento)

**Para quem lê isto:** documento de handoff para qualquer agente/pessoa que precise entender
**por que** o FlowNC vai lançar com um modelo grátis específico, sem ter acompanhado a discussão.
Autoexplicativo. Decisão tomada em 2026-07-22.

> **Decisão final, em uma linha:** no lançamento, **todas as funções ficam liberadas no grátis; a
> única limitação é 5 programas por lote**. Volume maior e o painel novo são pagos.

Documentos irmãos: `11-DECISOES-MODELO-FREEMIUM.md` (opções viáveis/a evitar + aprendizados),
`analise-teto-lote-e-editor-2d.html` (análise visual). Regra de categoria: `_canonico/08-DECISOES.md #16`.

---

## 1. Contexto do produto (o que restringe as opções)

- **FlowNC = Editor CNC desktop**, Windows, **offline-first**. Diferencial: edição em lote de G-code.
- **Usuário e comprador são a mesma entidade física** na prática: quem usa é o operador/programador/fresador
  dentro de uma empresa. Não há hobbista editando G-code em lote por lazer.
- **Custo marginal de uso ≈ zero:** processar mais um lote não custa nada (software local, sem servidor por uso).
- **Papel do produto na fábrica:** preparar a máquina pra rodar. Se a ferramenta falha no meio da produção,
  a máquina para ou o operador volta ao método manual.
- **Objetivo declarado do dono:** adoção ampla → virar **ferramenta padrão** da indústria → receita recorrente.
- **Dado de validação disponível:** o próprio dono é fresador e usou a ferramenta (n=1, uma fábrica, um tipo de trabalho).

Essas quatro características (comprador = usuário, custo marginal zero, ferramenta crítica de produção,
meta de virar padrão) são o que elimina vários modelos de cobrança comuns. Ver seção 3.

---

## 2. A decisão, em camadas

1. **Distribuição:** freemium (tem versão grátis permanente).
2. **Eixo do limite grátis:** **tamanho de lote** — não tempo, não identidade, não cota mensal.
3. **Valor do teto no lançamento:** **5 programas por lote.**
4. **Funções no grátis:** **todas liberadas.** O grátis limita só o *volume por operação*, nunca trava função.
5. **O que é pago:** volume ilimitado de lote + painel novo + funções futuras.
6. **Editor 2D:** visualizar grátis / editar pago — como bônus, **não** como principal isca de conversão.

---

## 3. Por que cada alternativa foi REJEITADA (o racional que outro agente precisa)

### 3.1 Grátis total e ilimitado do núcleo — REJEITADO
Entrega de graça a função que alivia a dor central (editar muitos programas de uma vez) e **ancora o
mercado em preço zero**. Repricing depois é quase irreversível e gera revolta numa base já grande.
Ubiquidade grátis sem caminho de conversão = fama sem negócio (ex.: NC Viewer, Notepad++).

### 3.2 Portão "pessoa física sim, empresa não" — REJEITADO
**Inexequível.** O usuário É a empresa; não há como distinguir tecnicamente quem instala no PC do chão
de fábrica. Resultado: ou todo mundo usa de graça (receita zero), ou você bloqueia o próprio comprador.
Funciona na Autodesk Fusion porque lá existe segmento hobbista real + peso jurídico de marca — **condições
que o FlowNC não tem**. Copiar o modelo sem as condições quebra.

### 3.3 Trial / expiração por tempo — REJEITADO
Cria bloqueio psicológico em ferramenta de fluxo contínuo: o usuário não investe workflow no que pode
se autodestruir. Contradiz diretamente a meta de virar padrão.

### 3.4 Cota mensal com reset e bloqueio (modelo "ferramenta de IA") — REJEITADO
Dois mecanismos matam a ideia:
- **Bloqueio no meio da produção destrói a confiabilidade.** Cota zera dia 20, chega lote urgente dia 21 →
  máquina espera ou volta ao manual. Uma ferramenta que te abandona no meio do mês **nunca vira dependência
  de chão de fábrica**. É o oposto do objetivo.
- **Custo marginal zero remove a justificativa.** IA cobra cota porque cada uso queima compute (dinheiro real).
  No FlowNC o uso extra custa nada; cota sobre custo zero o usuário sente como punição arbitrária.
- Bônus: reintroduz a ansiedade de expiração (agora mensal) e convida a gaming (esperar reset, reinstalar).

### 3.5 Feature-gating de função com substituto grátis trivial — REJEITADO como isca principal
Travar edição de 1 arquivo enquanto o Bloco de Notas faz de graça em segundos = muro no ponto mais fácil
de pular. Por isso o editor 2D virou bônus, não a aposta de conversão.

---

## 4. Por que o teto de LOTE foi ESCOLHIDO (o mecanismo positivo)

**Princípio central:** *um muro de conversão só converte quando a alternativa grátis dói.*
- O muro de **volume de lote não tem fuga grátis**: ninguém edita 30 programas de uma vez no Bloco de Notas —
  é literalmente a razão de o FlowNC existir. Muro forte.
- O teto de lote **nunca bloqueia totalmente**: o usuário roda quantas vezes quiser, sempre, só capado no
  tamanho. Isso preserva a confiabilidade que faz virar padrão e ainda pressiona a conversão no volume real.
- **Todas as funções liberadas** dão a experiência completa ("ver como funciona por inteiro") sem relógio e
  sem função capada — atende o desejo do dono de um grátis generoso sem os defeitos da cota.

Regra de ouro para decisões futuras: **cobrar pelo que só o FlowNC faz (volume em lote), não pelo que o
Bloco de Notas também faz (editar 1 arquivo).**

---

## 5. Aprendizados transferíveis (valem para outras decisões de monetização)

1. Um muro converte na proporção em que a fuga grátis dói. Sem fuga fácil = muro forte.
2. Limitar por **valor/volume**, não por **tempo**, em ferramenta de fluxo contínuo de produção.
3. Cota mensal só se justifica quando o uso tem **custo marginal real**. Software local não tem.
4. Portão de **identidade** (pessoa vs. empresa) é inexequível quando usuário e comprador são a mesma pessoa.
5. Não confundir **adoção** com **receita**: grátis famoso sem caminho de conversão é negócio nenhum.
6. **Benchmark se aplica, não se copia:** o "personal free" da Fusion depende de condições ausentes aqui.
7. Dado de usuário real (n=1) tem peso alto mas exige confirmação em amostra maior antes de virar regra fixa.
8. Confiabilidade > fricção de conversão: nada que interrompa a produção no meio, mesmo que converta mais no curto prazo.

---

## 6. Próximos passos lógicos

**Antes do lançamento (implementação):**
1. Implementar o limitador de **5 programas por lote** no grátis, com **fluxo de reset limpo** (mensagem
   "grátis vai até 5 — assine pra rodar o lote inteiro"), lido como *limite de propósito*, não como *erro/bug*.
2. Garantir que **nenhuma função** fica travada no grátis além do volume (todas liberadas).
3. Definir o mecanismo de licença/desbloqueio do tier pago (o app é offline-first — ver `05-SPEC-TECNICA-LICENCIAMENTO-OFFLINE.md`).

**No lançamento e logo após (medição — resolve as incertezas abertas):**
4. Instrumentar e medir a **distribuição real de tamanho de lote** nos primeiros 20–30 usuários ativos.
   - Metade rodando lotes de 8–10 → o teto de 5 aperta cedo demais (rever pra cima).
   - Metade rodando 3–4 → o teto de 5 já entrega valor demais de graça (rever pra baixo).
5. Medir **como os usuários esbarram no limite**: quantos assinam vs. quantos rodam vários lotes de 5
   (sinal de que o muro precisa de ajuste).
6. Observar se pedem uma **função específica** — sinaliza candidata a ser paga no futuro.

**Depois (empacotamento pago — só com dado):**
7. Empacotar o **painel novo** + funções no tier pago.
8. Definir preço do pago com teste de faixa (ex.: preço de fundador/early-adopter por tempo limitado no PAGO —
   urgência de compra sem ameaçar o usuário do grátis).
9. Avaliar complementos sem substituto grátis: receitas/templates reutilizáveis, verificação automática
   pós-edição, modo recursivo, histórico/rollback de lote, watch-folder, biblioteca de perfis de máquina,
   créditos avulsos (top-up), licença por planta, pré-pago anual. (Catálogo completo em `11`.)

---

## 7. O que NÃO reabrir sem motivo novo

- Não repropor cota mensal, trial por tempo, ou portão pessoa/empresa — todos rejeitados com mecanismo (seção 3).
- Não cobrar por edição avulsa de 1 arquivo (Bloco de Notas é a fuga grátis).
- Não descrever o produto como "editor em lote" na categoria (categoria = "Editor CNC"; lote = diferencial). Ver `08-DECISOES #16`.
