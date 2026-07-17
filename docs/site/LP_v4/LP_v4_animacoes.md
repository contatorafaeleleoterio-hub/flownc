# LP_v4_animacoes — Sugestões de animação da página de vendas

Data: 2026-07-17 · Origem: sessão de refinamento visual com o Mestre.
Status: **DECIDIDO PELO MESTRE (2026-07-17, gate do refino)** — item aprovado fica ✅, reprovado fica ~~riscado~~.
Objetivo: prender o lead com animação profissional e sóbria (B2B industrial), nunca "parque de diversões".

Documentos-irmãos: `LP_v4_aprovado.md` (estrutura/receita visual) · `LP_v4_copy-secoes.md` (copy) ·
contratos `docs/marketing/01-COPY` (PARTE E) / `02-DS` (§8) / `03-SPEC` (§5).

## Regras transversais (valem para TODAS as animações)

- CSS + JavaScript leve (IntersectionObserver) — **sem biblioteca de animação externa**.
- Tudo desliga automaticamente com `prefers-reduced-motion` (acessibilidade).
- No máximo **1 animação de charme por seção**; revelação ao rolar acontece **uma vez só** (não repete ao subir/descer).
- Nenhum loop rápido, nada piscando, nenhum countdown — antipadrões do DS continuam valendo.
- Duração padrão: entradas 300–500ms com easing suave (`cubic-bezier(0.16, 1, 0.3, 1)`, token `--t` do DS).

## Índice

| # | Animação | Onde | Esforço | Status |
|---|---|---|---|---|
| 1 | Entrada em cascata no Topo | Seção 1 | pequeno | ✅ aprovada + implementada |
| 2 | Sublinhado que se desenha no H1 | Seção 1 | pequeno | ✅ aprovada + implementada |
| 3 | Revelação ao rolar (base da página) | todas | pequeno | ✅ prevista no contrato, implementada |
| 4 | Dores em sequência | Seção 3 | pequeno | ✅ aprovada + implementada |
| 5 ⭐ | Micro-animação G54→G55 | Seção 4 | intermediário | ✅ prevista no contrato, implementada |
| 6 ⭐ | Legendas sincronizadas com o vídeo | Seção 2 | intermediário | 🔶 aguarda VIDEO-01 (legendas estáticas até lá) |
| ~~7~~ | ~~Números que se desenham~~ | Seção 4 | pequeno | ~~reprovada (sobriedade)~~ |
| ~~8~~ | ~~Pulso no botão final~~ | Seção 9 + botão fixo | pequeno | ~~reprovada (sobriedade)~~ |
| 9 | Botão fixo inteligente | global | pequeno | ✅ prevista no contrato, implementada |
| 10 | Header que encolhe ao rolar | global | pequeno | ✅ ratificada (já implementada) |
| 11 | Microinterações do formulário | Seção 9 | pequeno | ✅ prevista no contrato, implementada |
| ~~12~~ | ~~Respiração do fundo do topo (opcional)~~ | Seção 1 | pequeno | ~~reprovada (sobriedade)~~ |

⭐ = maior impacto para prender o lead (recomendação do agente).

## Detalhamento

### 1 — Entrada em cascata no Topo
Eyebrow → H1 → subtítulo → botão → linha de apoio surgem em sequência no primeiro carregamento:
fade-in + subida de 12px, ~90ms de intervalo entre cada elemento. Primeiro impacto premium sem
atrasar a leitura (tudo visível em <1s).

### 2 — Sublinhado que se desenha no H1
A expressão **"de uma vez"** ganha um traço laranja (`--cta-orange`, 3px) que se desenha da
esquerda para a direita (~400ms), disparado logo após a cascata do item 1. Guia o olho para a
promessa central. Implementação: pseudo-elemento com `width 0 → 100%`.

### 3 — Revelação ao rolar (base da página)
Cada seção (e cartões internos) entra com fade + subida suave (16px) na primeira vez que aparece
na tela (IntersectionObserver, threshold ~0.15, `once`). É o "liga" geral que faz a página
parecer construída, não colada.

### 4 — Dores em sequência (Seção 3)
Os 3 blocos de dor entram um após o outro (120ms de intervalo) quando a seção aparece; o fecho
"Não é falta de atenção. É ferramenta errada pro trabalho." entra por último com destaque
(peso/escala levemente maior). Cria ritmo de leitura — retenção.

### 5 ⭐ — Micro-animação G54→G55 (Seção 4, a estrela do miolo)
No cartão do Passo 2, uma mini-lista tipográfica de 5 programas (`O2500.cnc` … `O2504.cnc`) onde
o código `G54` vira `G55` **linha por linha**: flash âmbar no código antigo → troca → confirmação
verde. Loop lento (1 linha por ~700ms, pausa de ~3s ao completar, reinicia). É a única animação
"de produto" do miolo — carrega a curiosidade calculada sem mostrar print do painel.
Já prevista no contrato (`02-DS` §8); este item especifica o comportamento.

### 6 ⭐ — Legendas sincronizadas com o vídeo (Seção 2)
As legendas "1 · Aponte a pasta / 2 · Monte a alteração / 3 · Confira e salve" **acendem conforme
o vídeo passa por cada fase** (JS `timeupdate` com os tempos de corte do vídeo): passo ativo em
destaque, passos passados esmaecidos. O site "narra" a demo — o lead entende o fluxo mesmo sem
som. É o item que mais segura atenção na seção de prova.
Dependência: tempos exatos só quando o VIDEO-01 final (30 programas) existir; com o provisório
`hero-demo-loop`, deixar as 3 legendas estáticas.

### 7 — Números que se desenham (Seção 4)
O círculo em volta dos números 1, 2, 3 dos cartões se desenha em traço (SVG `stroke-dashoffset`,
~500ms, em cascata) quando a seção entra na tela. Toque técnico e sutil, combina com o produto.

### 8 — Pulso no botão final (Seção 9 + botão fixo)
A cada ~5s, a sombra laranja do botão "Receber o link" pulsa **1 vez** (box-shadow expande e
recolhe, ~800ms). Chama a atenção sem piscar nem irritar. Nunca aplicar em dois botões visíveis
ao mesmo tempo.

### 9 — Botão fixo inteligente
O botão fixo "Baixar grátis" desliza de baixo para cima só depois que o lead rola além do Topo,
e **se esconde** quando o formulário da Seção 9 está visível (para não competir com a conversão).
IntersectionObserver no hero e na Seção 9.

### 10 — Header que encolhe ao rolar
Ao passar de ~80px de rolagem, a barra de navegação reduz a altura (72 → 56px) e ganha fundo
translúcido com leve desfoque (`backdrop-filter: blur`). Padrão de site caro; mantém o CTA do
menu sempre à mão.

### 11 — Microinterações do formulário (Seção 9)
Campo de e-mail com anel azul no foco (token de foco do DS). Ao enviar: botão trava e mostra
spinner → vira check verde → mensagem "Pronto! O link tá no seu e-mail. Se não chegar em 1
minuto, olhe o spam." Erros aparecem com shake curto (4px, 2 ciclos) + mensagem do contrato
(E.10). Confiança no momento exato da conversão.

### 12 — Respiração do fundo do topo (OPCIONAL)
Zoom lentíssimo na foto industrial do hero (scale 1 → 1.05 em ~20s, alternando), **só no
desktop** (no celular desliga: bateria e performance). Dá vida à dobra sem parallax pesado.
Marcada opcional: se pesar no LCP (carregamento), cai fora sem dó.

---

## Pendências ligadas (fora do escopo de animação)

- **VIDEO-01 final** (33 passos, 30 programas) — destrava a versão completa do item 6.
- **SMART-02** (print real do SmartScreen) — captura no Windows, sem animação.
- Decisão de fundos registrada: imagem IA liberada pelo Mestre (2026-07-17, `02-DS` §5 revogado);
  FUNDO-02 recomendado = `bg-transicao-spindle`.
