# Etapa 5 — Benefícios, Diferenciais e Objeções (matriz única)

**Criado:** 2026-07-06 · **Etapa 5/14** da frente `REFATORACAO-PAGINA-VENDAS` · **Status:** produzido — aguarda gate "pode seguir".
**Base:** etapas `03-PROPOSTA-DE-VALOR.md` e `04-INSUMOS-COPY.md` desta frente + `docs/marketing/05-BANCO-DE-COPY v2.md` (§9 objeções, §14 concorrência) + `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` (§3).
**Escopo:** consolidar numa **matriz única** o encadeamento **benefício → evidência → objeção → resposta**, mais o ranking de diferenciais e o aprofundamento das objeções (o medo por trás de cada uma). **Não é copy final** — é o mapa de onde cada argumento se apoia.

> **Status de evidência** (herdado da etapa 4): **✅ verificável hoje** · **⚠ existe mas precisa validar/qualificar** · **❌ lacuna (não afirmar ainda)**.

---

## 1. Matriz mestre — benefício → evidência → objeção → resposta

O núcleo desta etapa. Cada linha liga um **benefício** ao **mecanismo real** que o entrega, à **prova**, à **objeção** que ele derruba e à **resposta** de uma linha. Público: **O** = operador (usa) · **D** = dono (paga).

| # | Benefício | Mecanismo real (o que faz) | Evidência | Objeção que derruba | Resposta (1 linha) | Público |
|---|---|---|---|---|---|---|
| 1 | A mesma alteração em todos os programas de uma vez | Edição em lote (substituir/inserir/remover/renomear) | ✅ | "Uso Notepad++ de graça / retrabalho sem fim" | "Notepad++ edita um arquivo por vez, às cegas. O FlowNC altera a pasta inteira de uma vez." | O |
| 2 | Ver o que vai mudar **antes** de gravar | Pré-visualização: chip por programa; nada toca o disco antes | ✅ | "Tenho medo de errar e quebrar ferramenta" | "Você vê cada alteração antes de mandar — nada é gravado sem sua conferência." | O |
| 3 | Ser avisado de conflito/código ausente antes | Badge âmbar antes de executar | ✅ | "E se eu aplicar num arquivo que não tinha aquele código?" | "Código não encontrado ou conflito viram aviso ANTES de executar." | O |
| 4 | Saber exatamente o que foi feito | Relatório pós-execução por programa | ✅ | "Como sei que deu certo em todos?" | "No fim, o relatório mostra o que mudou em cada programa — sua conferência documentada." | O·D |
| 5 | Nunca corromper o arquivo | Gravação atômica + dupla conferência SHA-256 | ✅ | "E se travar no meio da gravação?" | "Ou grava inteiro e certo, ou não grava — nunca deixa o arquivo pela metade." | O·D |
| 6 | A troca não bagunça código parecido | Borda CNC no matcher (`M8` ≠ `M80`/`T1.0`) | ✅ | "Ferramenta de substituir vai trocar o que eu não quero" | "A troca respeita a fronteira do código — `M8` não vira `M80`." | O |
| 7 | Não misturar dialeto de máquina | Perfis isolados por máquina + biblioteca própria | ✅ | "Torre de Babel / meu controlador é diferente" | "Cada máquina tem seu perfil — comando de Fanuc não vai parar no programa da Siemens." | O·D |
| 8 | Ler e editar código sem cansar a vista | Editor 2D: cor por família, ir-para-linha (Ctrl+G), desfazer, reverter | ✅ | "Editor com cara de 2005" | "Código colorido por família, busca e desfazer — um comando fora do lugar salta aos olhos." | O |
| 9 | Trabalhar 100% em português | Interface + suporte PT-BR nativo | ✅ | "Os editores bons são todos em inglês" | "Página, produto e suporte em português — feito para o chão de fábrica brasileiro." | O·D |
| 10 | Instalar sem depender de TI/internet | Executável portátil, offline, sem admin | ✅ | "A TI não deixa instalar / internet ruim na fábrica" | "Extrai o ZIP e roda. Offline, sem admin, sem mexer no sistema." | O·D |
| 11 | Manter os programas só no seu PC | Zero telemetria; sem backup na nuvem | ✅ | "Vocês veem meus programas?" | "Tudo local. Nada sobe pra internet. Seus arquivos ficam com você." | O·D |
| 12 | Reusar cabeçalhos/ciclos/snippets | Biblioteca por máquina, editável, com favoritos | ✅ | "Vou ter que remontar tudo toda vez" | "Salvou uma vez, usa sempre — organizados por máquina." | O |
| 13 | Mais horas de fuso girando | Preparo de horas → minutos conferidos | ⚠ (número de tempo — Alerta nº 1 da etapa 4) | "Vale o investimento? / Já resolvo no CAM" | "O gargalo não é a máquina, é o preparo. Preparo em minutos = mais produção com a mesma equipe." | D |

> **Nota de honestidade:** a linha 13 depende do número de tempo ainda **em aberto** (etapa 4, Alerta nº 1). Até a decisão do Mestre, usar a versão **qualitativa** ("de horas para minutos"), sem fixar "5 horas".

---

## 2. Diferenciais (ordem de força — o que nos separa)

O que responde "por que o FlowNC e não a alternativa". Ranqueado por força e por quão **defensável/verificável** é.

1. **★ Edição em lote real** — múltiplos arquivos, uma alteração, um preview, um relatório. **✅ Nenhum concorrente pesquisado tem** (banco §14). É a cunha central.
2. **PT-BR nativo** — página, produto e suporte em português. ✅ Único; custo zero pra comunicar; defensável.
3. **Segurança antes de gravar** — preview + avisos + relatório + gravação atômica. ✅ Transforma o medo em confiança.
4. **Perfis por máquina** — biblioteca isolada por máquina, sem mistura de dialeto. ✅ Ataca a Torre de Babel hoje (tradução automática é roadmap).
5. **Offline + portátil** — sem servidor, sem TI, sem internet. ✅ Alinhado à realidade do chão de fábrica brasileiro (não é atraso, é vantagem).
6. **Demo navegável** — a própria interface roda no navegador. ✅ Diferencial visual único; nenhum concorrente oferece.
7. **Preço em R$ com Pix** (pós-beta) — acessível a ferramentaria pequena vs. US$250–3.629 dos gringos. 🔒 depende do pricing (pendência do Mestre).

> **O que NÃO é diferencial (não usar):** dark mode, linter em tempo real, tradução de dialetos — **não existem** (roadmap). Superlativos genéricos ("o melhor", "o mais moderno") — fracos por natureza; trocar sempre por fato/comparação.

---

## 3. Objeções — aprofundamento (o medo por trás + resposta + onde)

Consolida o arsenal do banco §9 e da pesquisa §3, acrescentando **a verdade emocional por trás** de cada objeção (o que a pessoa realmente teme). Isso orienta o **tom** da resposta na etapa 6.

| Objeção (o que diz) | O medo real por trás | Resposta-base | Evidência | Onde na página |
|---|---|---|---|---|
| "Uso Notepad++ de graça" | "Não quero pagar por algo que já faço" | Grátis edita 1 por vez, às cegas; o FlowNC faz a pasta inteira com preview, aviso e relatório | ✅ | Comparativo + FAQ |
| "Meu controlador é antigo" | "Software novo não vai funcionar com a minha realidade" | Se lê G-code, serve — edita arquivo-texto padrão; perfis evitam mistura | ✅ | FAQ 1 |
| "A TI não deixa / sem internet" | "Vou querer e não vou poder usar" | Portátil, offline, sem admin, não altera o sistema | ✅ | FAQ 2–3 + CTA |
| "Já resolvo no CAM" | "Já tenho ferramenta, pra que outra?" | CAM **gera**; o ajuste fino de dezenas de arquivos gerados continua manual — aí entra o FlowNC | 🟢 (não usada hoje) | Bloco de dor |
| "Já uso CIMCO/Predator" | "Troca dá trabalho e risco" | Nenhum dos dois faz lote real de dezenas de arquivos com preview único; e custam US$250–3.629 | ✅ (§14) | Comparativo |
| "Quanto custa depois do beta?" | "Vou me viciar e depois vem a conta salgada" | Preço em R$, Pix e NF, "menos que uma fresa"; beta tester tem condição de fundador | ⚠ preço pendente | FAQ 4b |
| "É vírus? O Windows bloqueou" | "Não confio em .exe sem assinatura" | Sem assinatura paga ainda (entra no lançamento); 3 passos ilustrados; roda offline, não acessa internet | ✅ | Guia SmartScreen |
| "Vocês veem meus programas?" | "Meu código é meu segredo industrial" | 100% local, zero telemetria; único dado é o e-mail do formulário | ✅ | FAQ + privacidade |
| "Preciso saber programar pra usar?" | "Vai ser complicado demais pra mim" | Feito pra operador/preparador; interface visual, em português | ✅ | FAQ |
| "E se eu me arrepender?" | "Medo de jogar dinheiro fora" | (pós-beta) trial sem cartão + reembolso 30 dias | 🔒 pós-lançamento | Oferta |

---

## 4. Visão rápida por público (qual argumento puxa cada um)

Atalho para a etapa 6/7 montar as versões:

| | Operador (usa) — entra pela dor | Dono (paga) — entra pela conta |
|---|---|---|
| **Benefícios-chave** | 1 (lote), 2 (preview), 3 (avisos), 8 (editor), 12 (snippets) | 4 (relatório), 5 (nunca corrompe), 13 (fuso girando), 7 (padronização) |
| **Diferencial que mais pesa** | Lote real + PT-BR + editor moderno | Lote real + segurança/proteção + preço R$ |
| **Objeção nº 1 a derrubar** | "Já faço no Notepad++" / "medo de errar" | "Vale o investimento?" / "já resolvo no CAM" |
| **Emoção-alvo** | Alívio / segurança | Ambição / proteção |
| **Prova que fecha** | Ver a demo / preview funcionando | O número (ROI) + relatório de conferência |

---

## Próxima etapa e registro

- **Concluído:** etapa 5 — matriz mestre benefício→evidência→objeção→resposta + diferenciais ranqueados + objeções com o medo por trás + visão por público.
- **Próxima (aguarda "pode seguir"):** etapa 6 — `06-ESTRATEGIA-COPY.md` + `BANCO-DE-IDEIAS-COPY.md` (a estratégia nova completa + o banco de múltiplas variações). É a etapa **avançada** e a maior desta sessão.
- **Pendências herdadas (não bloqueiam):** número de tempo (Alerta nº 1), preços/planos, condição de fundador, valor de fresa.

### Changelog
- **2026-07-06 (v1):** documento criado na sessão dedicada de Pesquisa e Estratégia de Copy (etapa 5 da frente).
