# Plano de Execução — MVP "Painel Explorer Otimizado" (Editor CNC)

> Entrada: `04-PROPOSTA-MVP-PAINEL-OTIMIZADO.md` (contexto/intenção). Este documento é o **plano de execução** derivado dele, cruzado com a documentação canônica.
> Formato: índice numerado, 1 linha por etapa + tamanho de modelo sugerido, ordem por dependência técnica → maior impacto.

---

## Contexto (por que este plano existe)

O documento-base `04-PROPOSTA-MVP-PAINEL-OTIMIZADO.md` pede um **MVP enxuto, construível em um dia**, extraído do mockup `01-MOCKUP-EXPLORER.html` (6.678 linhas, cheio de telas e ferramentas de apoio). O objetivo é um **Editor CNC** com o mínimo de telas, priorizando **velocidade → clareza → redução de erros**, mantendo **três funções obrigatórias**: (1) lista/visualizador com pré-visualização, (2) Editor 2D básico, (3) Setup (configuração por intenção). O restante vira "fora de escopo".

O trabalho de investigação cruzou o documento-base com a documentação canônica e ajustou o que estava impreciso ou incompleto (ver "Correções" abaixo), decidiu o modelo de monetização deste MVP e confirmou o diferencial competitivo.

### Correções do documento-base contra as fontes canônicas
- **Categoria** = "Editor CNC" (decisão #16) — o documento-base já está correto; manter, nunca "editor em lote".
- **Setup "completo"**: a referência real é `Painel_configurar_programas_interativo/cnc_state_panel_abstraction_v2.html` — painel de estados Fanuc com controles tipados (segmented/radio/toggle/slider/stepper/number/conditional) por grupo modal, cada um gerando código NC ao vivo. Usar **só** essa camada de Setup; ignorar o resto do arquivo.
- **Editor 2D — tensão resolvida**: o documento-base o quer obrigatório com extras "desejáveis"; a monetização (`11 §4.5` / `02`) alerta que editor de texto **não é fosso competitivo** e não deve receber engenharia pesada nem virar isca paga. Reconciliação: Editor 2D **básico e replicado** (table-stakes); extras (realce, buscar, ir-para-linha, vigia externa) só se baratos no mockup; **nunca** gate de pagamento sobre ele.
- **Regras de usinagem** (rodadas 3/4 do `03-DECISOES-PAINEL.md`) que o MVP herda: "destino declarado" (grupo = destino, Conferência materializa a troca de WCS), nunca troca cega em multi-WCS/multi-ferramenta, "uma verdade por número" (`countPlanned` único), clique no programa já abre editando + Desfazer sempre presente.

---

## Monetização — decisão para este MVP (prioridade 1→2 da missão)

**O que funciona no mercado (concorrência real):** CIMCO Edit (US$ 475–3.629), NCPlot (US$ 299), Predator (~US$ 575 / US$ 250/ano), G-Wizard (descontinuado). Todos são **editores de arquivo único**, code-first, caros e sem edição em lote nem camada de intenção. O que comprovadamente vende no B2B de usinagem: preço de impulso em R$, offline-first/portátil, e **integridade/segurança do código intactas** (aversão a sinistro de fuso).

**Cruzamento com as decisões internas (`11`, `02`, `03`, `04`):** modelo travado = **Freemium com teto por tamanho de lote**. No lançamento: **todas as funções liberadas no grátis; a única limitação é 5 programas por lote**, sem expiração. Muro concentrado no volume (5 grátis → ilimitado pago), porque é o único ponto sem fuga grátis fácil. Editor 2D = bônus, não isca. Painel/funções novas = tier pago no futuro. Segurança (varredura, SHA-256) 100% intacta no grátis.

**Ajuste do MVP (seção 4 do documento-base) para coerência:** as 3 funções já entregam o valor percebido exato do modelo — preview de códigos = confiança grátis; Setup intenção→código = o valor; Editor 2D = bônus. O **único muro** do MVP é o cap de **5 programas por lote** no fluxo de Setup/aplicação (modal limpo "grátis até 5 · assine para volume total"), sem gate em nenhuma outra função.

---

## Diferencial competitivo (prioridade 5 da missão)

As três funções obrigatórias **já contêm** diferenciais que nenhum concorrente mapeado oferece:
1. **Lista com coluna "Códigos"** — badges de G54/T/S detectados no arquivo direto no explorador, com ⚠ para multi-WCS. Nenhum editor concorrente mostra os códigos na navegação (é preciso abrir arquivo por arquivo).
2. **Setup por intenção** — intenção → G-code com prévia amigável ao vivo antes de gravar. Concorrentes são code-first, sem camada de abstração de intenção.
3. **Editor 2D** é table-stakes (replicado), mas combinado com os dois acima compõe um conjunto inédito.

**Conclusão:** as três funções bastam para competir. **Nenhuma função nova é proposta** — o plano se concentra apenas nelas.

---

## Melhorias de valor (aprovadas 25/07/2026)

Cinco melhorias aprovadas pelo Mestre para reforçar o valor central ("sem medo de errar") e a velocidade, sem criar tela nova nem gate de pagamento:
1. **Diff visual na Conferência** — o relatório mostra o trecho do código antes/depois lado a lado, com a linha alterada destacada; conferir vira "ver com os próprios olhos", não "confiar no resumo".
2. **Receitas de Setup** — a combinação de intenções montada no Setup pode ser salva como receita nomeada e reaplicada em 1 clique; o trabalho repetido do dia a dia cai de minutos para segundos.
3. **Painel proativo** — a varredura que já alimenta os badges também aponta divergências ("3 programas desta pasta com WCS diferente ⚠") como checklist que o operador só confirma; o painel deixa de esperar e passa a assistir a preparação.
4. **Desfazer publicação** — botão "reverter última publicação" devolve os arquivos ao estado anterior à gravação (no mockup, simulado em memória); elimina o último resquício de medo.
5. **Zero fricção de entrada** — o painel abre já na última pasta usada, com varredura e badges prontos, sem nenhuma configuração inicial.

---

## Plano de execução (índice)

1. **Cópia isolada** — copiar `01-MOCKUP-EXPLORER.html` para o arquivo do MVP na pasta nova, sem tocar no original — **pequeno**
2. **Poda de escopo** — remover do MVP tudo fora das 3 funções: Área de Trabalho multi-grupo, calculadora, tabelas, carrinho multi-pasta, favoritos/recentes, seletor de máquina, importador antigo e o formato "Por código", deixando Explorer + gavetas — **intermediário**
3. **Função 1 — Lista/visualizador** — garantir coluna "Códigos" (badges G54·T·S, ⚠ multi-WCS via varredura leve read-only) + painel de pré-visualização de código — **avançado**
4. **Função 2 — Editor 2D básico** — clique no programa abre já editando; padrão (digitar/salvar-grava-direto/Desfazer sempre presente); extras baratos (realce, buscar, ir-para-linha; vigia externa apenas simulada no mockup) — **intermediário**
5. **Função 3 — Setup por intenção** — integrar a camada do `cnc_state_panel_abstraction_v2.html` (controles tipados por grupo modal → código) na gaveta, com linha viva de resumo amigável e CTA numerado — **avançado**
6. **Função central — aplicar de verdade** — fluxo selecionar na lista → Setup → Conferir (relatório modo "check": "→ será G55", nunca troca cega em conflito) → Publicar (gravação segura) — **intermediário**
7. **Muro de monetização** — cap de 5 programas por lote no fluxo de aplicação, com modal limpo coerente com o freemium; nenhum outro gate — **pequeno**
8. **Higiene de estado** — `countPlanned` único alimentando resumo/CTA/relatório; plural por palavra inteira; limpar campos do Setup pós-aplicar mantendo a seleção — **intermediário**
9. **Responsividade** — compactação automática ≤1366px + smoke test em 1366×768 — **pequeno**
10. **Fora de escopo documentado** — bloco no próprio arquivo do MVP listando o que foi retirado e por quê — **pequeno**
11. **Diff visual na Conferência** — relatório com trecho antes/depois lado a lado e linha alterada destacada (depende da etapa 6) — **avançado**
12. **Receitas de Setup** — salvar a combinação de intenções como receita nomeada e reaplicar em 1 clique (depende da etapa 5) — **intermediário**
13. **Painel proativo** — varredura aponta divergências da pasta ("3 programas com WCS diferente ⚠") como checklist confirmável (depende da etapa 3) — **avançado**
14. **Desfazer publicação** — reverter a última publicação em lote, simulado em memória no mockup (depende da etapa 6) — **pequeno**
15. **Zero fricção de entrada** — abrir já na última pasta usada com varredura e badges prontos, sem configuração inicial — **pequeno**

---

## Arquivos-chave
- Base a copiar: `docs/experimento-explorer/Painel_interativo_explorer/01-MOCKUP-EXPLORER.html`
- Fonte do Setup: `docs/experimento-explorer/Painel_configurar_programas_interativo/cnc_state_panel_abstraction_v2.html`
- Regras herdadas: `docs/experimento-explorer/Painel_interativo_explorer/03-DECISOES-PAINEL.md`
- Regras de usinagem: `docs/experimento-explorer/Painel_configurar_programas_interativo/Manual_Programacao_Fanuc_CNC.md`
- Novo arquivo do MVP: a criar em pasta nova dedicada, conforme a proposta `04 §1` (ex.: `docs/experimento-explorer/Painel_explorer_otimizado/MVP-PAINEL-EXPLORER-OTIMIZADO.html`)

## Fora de escopo desta 1ª versão
Área de Trabalho multi-grupo por ponto zero · carrinho multi-pasta · calculadora e tabelas · favoritos/recentes · seletor de máquina/perfil · importador "Trocar pasta…" · formato "Por código" (substituir/inserir/renomear/remover) · placar de fatos · Sequenciador. Todos registrados como candidatos a versões seguintes.

## Verificação
1. Abrir o HTML do MVP no navegador (protocolo de abertura de entrega): as 3 funções operáveis a partir de uma única tela + gavetas.
2. Roteiro manual: navegar a lista → ver badges de código → clicar e editar no Editor 2D → selecionar ≥2 programas → Setup por intenção → conferir prévia viva → Conferir → Publicar.
3. Muro: marcar 6 programas → modal de 5/lote aparece; 5 ou menos → fluxo livre.
4. Smoke 1366×768: colunas secundárias compactam com gaveta aberta.
5. Diff visual: no Conferir, cada alteração mostra o trecho antes/depois com a linha destacada.
6. Receitas: montar intenções → salvar como receita nomeada → limpar → reaplicar em 1 clique com o mesmo resultado na prévia.
7. Proativo: pasta com WCS divergente exibe o alerta-checklist; pasta homogênea não exibe nada.
8. Desfazer publicação: após Publicar, "reverter última publicação" restaura o estado anterior dos programas.
9. Entrada: recarregar o painel reabre a última pasta usada com badges já visíveis, sem passo de configuração.
