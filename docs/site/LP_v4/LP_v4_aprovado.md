# LP_v4_aprovado — Estrutura aprovada da nova página de vendas

> **ATUALIZAÇÃO 2026-07-16:** a copy final foi aprovada seção a seção em `LP_v4_copy-secoes.md`
> (fonte de verdade da copy). Mudanças em relação à estrutura abaixo: seções "Segurança do
> arquivo" e "Convite do fundador" CORTADAS (backup não é argumento de venda; página 100%
> anônima). Página final tem 10 seções.

Data: 2026-07-16 · Etapa 2 do refazimento (decisões do Mestre sobre o mapeamento).
Base: `MAPEAMENTO-TODAS-AS-SESSOES.md` (não alterar — registro histórico).
Próximo passo: blueprint seção a seção (Estágio 1 do `PROTOCOLO.md`).

## Decisões estratégicas (fechadas com o Mestre)

- **Persona única: o fresador/operador CNC.** Ele tem a dor diária, decide sozinho e é barato de
  alcançar. O dono da oficina fica pra fase paga (pós-beta). Nada de papo corporativo ou ROI.
- **Momento: aquisição de usuários iniciais.** Produto grátis (beta) → a página não vende, ela
  gera confiança e remove atrito do download.
- **Técnica de lançamento: "usuários fundadores".** Honestidade como oferta — "você é um dos
  primeiros, seu feedback molda o produto". Sem prova social fabricada (regra do protocolo).
- **Curiosidade calculada:** a página mostra o resultado, não a interface inteira. Quem quiser
  ver por dentro, baixa — o custo é zero, a curiosidade trabalha a favor.

## Estrutura aprovada (ordem das seções)

| # | Seção | Conteúdo |
|---|-------|----------|
| 1 | Topo | Dor na primeira frase + vídeo demo visível + botão baixar |
| 2 | Demonstração | Vídeo/animação do app editando N programas de uma vez (protagonista da página) |
| 3 | O problema | Curto, ~3 linhas, só pro fresador se reconhecer |
| 4 | Como funciona | 3 passos: aponta a pasta → confere → publica |
| 5 | O que ele faz | 4–6 funções como ganho prático (editar individual, inserir bloco, renomear, remover código, biblioteca, modelos salvos) |
| 6 | Segurança do arquivo | Backup automático + conferir antes de publicar (objeção nº 1) |
| 7 | Convite do fundador | Mensagem curta e pessoal: beta grátis, feedback molda o produto |
| 8 | Como instalar | Passo a passo + aviso do Windows (SmartScreen) explicado com prints reais |
| 9 | Aviso do beta | Grátis até 01/09/2026, atualizado constantemente, o que acontece depois |
| 10 | FAQ | As 6 objeções reais da persona (`ref/flownc.md`) |
| 11 | Chamada final | Botão + campo de e-mail antes do download |
| 12 | Rodapé | Contato, privacidade, termos |

**Cortadas nesta versão:** A conta/ROI (papo de dono), Preço/Planos (não prometer preço sem
contrato), Comparativo, Fechamento emocional/storytelling ("são 23h..."), Custo do problema
como seção separada (funde-se no Problema).

**Adormecidas (regra do protocolo, reativar só com prova real):** Depoimentos, Casos de
sucesso, Resultados medidos.

**Peças de apoio mantidas:** barra de navegação, botão fixo de rolagem, textos para
buscadores, e-mail de boas-vindas, privacidade/termos.

## Regras de copy (vinculantes para o blueprint)

- **Curta e direta, sem enrolação.** Zero storytelling, zero "historinha". Só informação clara
  e necessária. Cada seção resolve em poucas linhas. A página atual peca por excesso — a nova
  corta.
- Vocabulário de oficina (programa, G-code, G54, T01) — sem corporativês, sem jargão de
  marketing.
- H1/copy congelada: respeitar `01-COPY-PAGINA.md` + `02-CONGELAMENTO-COPY-D.md` (mudança só
  via contrato).
- Nunca inventar número, prova ou depoimento.

### 4 informações obrigatórias (devem aparecer claras na página)

1. É para **Windows (computador/desktop)** — não funciona no celular.
2. Está em **fase de lançamento** e recebe **atualização constante**.
3. **Não precisa instalar** — roda direto, inclusive de um **pendrive**.
4. **Funciona sem internet.**

Nota mobile: a maioria acessa pelo celular, mas o app é só Windows → deixar isso claro perto
do botão de baixar, e usar o gate de e-mail a favor: cadastra pelo celular, recebe o link pra
baixar depois no computador. Evita frustração e não perde o lead.

## Receita visual (vinculante para o blueprint)

- **2 fotos do setor, como fundo de seção** (não foto solta no meio do texto):
  1. Topo — fundo industrial com máquinas (`assets/img/fundo-hero-industrial@*.webp`)
  2. Fechamento — spindle/usinagem (`assets/img/bg-transicao-spindle@*.webp` ou
     `bg-fechamento-usinagem@*.webp`)
- **1 vídeo demo** — a única "tela do app" da página; carrega toda a prova visual (plano de
  animação de 33 passos em `docs/marketing/recurso_visuais/roteiro_videos/02-PLANO-ANIMACAO-DEMO.md`).
- **Miolo: gráficos simples + tipografia** — antes/depois tipográfico, micro-animação de um
  elemento só (ex.: G54→G55 numa lista de arquivos), ícones e números grandes. Sem prints do
  painel (só se entende aberto no desktop; no celular vira borrão).
- **Prints reais só no guia de instalação** (aviso do Windows) — instrução, não estética.
- Mobile-first: leve, texto protagonista, fundos que se adaptam ao corte da tela.

## Status

- [x] Mapeamento completo (`MAPEAMENTO-TODAS-AS-SESSOES.md`)
- [x] Decisões de persona, estrutura, copy e visual (este documento)
- [ ] Blueprint seção a seção com copy final (Estágio 1 do protocolo) → GATE 1 do Mestre
- [ ] Contratos 🔶 (`01-COPY` / `02-DS` / `03-SPEC-IMAGENS`) → GATE 2 do Mestre
- [ ] HTML em área de refino → produção
