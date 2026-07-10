# Etapa 4 — Insumos da Copy (fatos, provas e lacunas)

**Criado:** 2026-07-06 · **Etapa 4/14** da frente `REFATORACAO-PAGINA-VENDAS` · **Status:** produzido — aguarda gate "pode seguir".
**Base:** `docs/_canonico/02-CONTEXTO-FLOWNC.md` (§8, §13–16), `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md`, `docs/marketing/05-BANCO-DE-COPY v2.md`, `docs/marketing/01-COPY-PAGINA.md`.
**Escopo:** reunir **os fatos verificáveis, as provas disponíveis e as lacunas** que a copy pode (ou não pode) usar. É o **arsenal de prova** — a regra "benefício→prova" do projeto se apoia nele. **Não é copy final.**

> **Como usar este documento:** toda afirmação da página de vendas deve **rastrear para uma linha aqui**. Se não há fato que sustente, não vai para o ar (regra de honestidade). Status de cada fato: **✅ verificável hoje** · **⚠ existe mas precisa validar/qualificar antes de anúncio pago** · **❌ lacuna (não afirmar ainda)**.

---

## ⚠ ALERTA Nº 1 — conflito de número de tempo (decisão do Mestre necessária)

Há **duas contas de tempo economizado incompatíveis** nas fontes. A copy só pode usar **uma** como número oficial.

| Fonte | Cenário | Manual | Com FlowNC | Taxa por programa (manual) |
|---|---|---|---|---|
| **CONTEXTO §8** (fonte de verdade do produto) | ~10 programas de uma ficha | **10–20 min** (o lote todo) | 3–10 min | **~1–2 min/programa** |
| **Página / Pesquisa §3** (no ar hoje, §4 Economia) | 30 programas | **~5 horas** | minutos | **~10 min/programa** |

As duas descrevem **complexidades diferentes de tarefa**: a do CONTEXTO parece uma **troca simples** (um código, rápido, com snippets prontos); a da página, um **ajuste complexo** (abrir, navegar, conferir, inserir bloco em cada arquivo). Ambas podem ser "reais", mas **citar as duas na mesma página se contradiz** e a de "5 horas" é bem mais agressiva que o próprio doc de produto assume.

**Decisão pedida ao Mestre (uma das opções):**
- **(a) Conservador:** usar o número do produto (10 programas, 10–20 min → 3–10 min) como baseline defensável.
- **(b) Agressivo qualificado:** manter "5 horas", mas **explicitando a hipótese** ("num ajuste complexo, com abertura e conferência arquivo por arquivo, ~10 min cada").
- **(c) Faixa:** apresentar como faixa honesta ("de poucos minutos a várias horas, dependendo da complexidade — o FlowNC resolve em minutos nos dois casos").

> Enquanto não decidido, **nenhuma copy nova deve fixar "5 horas" como fato** — fica ⚠.

---

## 1. O que o FlowNC FAZ hoje (capacidades reais — base de todo benefício)

Fonte: CONTEXTO §13–15, §3; funções confirmadas no contrato `01` e na bridge. Todas **✅ existem no v4**.

| Capacidade | Fato concreto (para "Na prática:") | Status |
|---|---|---|
| **Edição em lote** | Uma alteração montada uma vez é aplicada a **quantos programas você marcar** — substituir código, inserir bloco, remover código, renomear. | ✅ |
| **Pré-visualização antes de gravar** | Cada programa mostra um **chip** com o que vai mudar; **nada toca o disco** antes de você mandar executar. | ✅ |
| **Avisos antes de executar** | Código não encontrado ou conflito entre alterações viram **badge âmbar ANTES** da execução. | ✅ |
| **Relatório pós-execução** | Ao final, relatório do que foi aplicado **em cada programa** ("X de X alterados"). | ✅ |
| **Verificação (tela própria)** | Varre os programas marcados conferindo se códigos saíram/existem — **relatório código × programa**; usa o mesmo motor da publicação. | ✅ |
| **Editor 2D integrado** | Realce por família (G azul, M laranja, coordenadas verde, comentário cinza), pesquisa rápida, **ir-para-linha (Ctrl+G)**, desfazer, **reverter (Ctrl+Z)**, duplo-clique seleciona o programa inteiro. | ✅ |
| **Biblioteca + perfis por máquina** | Cada máquina é um **perfil isolado** com biblioteca própria; troca no seletor do topo e a biblioteca certa carrega; snippets editáveis, com favoritos. | ✅ |
| **Renomear no disco** | Muda **só o nome do arquivo** (conteúdo intocado); prefixo + nº que incrementa sozinho; nomes repetidos **bloqueiam** a publicação. | ✅ |
| **Biblioteca de consulta (manual Fanuc)** | Superfície **read-only** de referência técnica, separada da biblioteca operacional. | ✅ (Bloco H) |
| **Relatar bug de dentro do app** | Modal com contexto automático; fila local offline que reenvia sozinha quando volta a internet. | ✅ (Fase 13) |
| **Modo guiado** | Tutorial de 4 passos ancorado em elementos reais; começa sozinho na 1ª execução. | ✅ |

---

## 2. Segurança e confiabilidade (o arsenal que desarma o medo)

Fonte: CONTEXTO §5, §15; auditoria 05/07 (ITEM-03/04). Diferencial forte para o público que "tem medo de errar" e para o dono (proteção do investimento).

| Fato | Tradução honesta para a copy | Status |
|---|---|---|
| **Gravação atômica** | Ou grava o arquivo inteiro e certo, ou não grava — **nunca deixa o arquivo pela metade / corrompido**. | ✅ |
| **Dupla conferência SHA-256** | O FlowNC confere o conteúdo gravado por "impressão digital" — garante que o que foi salvo é exatamente o que você viu. | ✅ |
| **Desfazer após salvar** | Logo depois de gravar, um "Desfazer" imediato no aviso. | ✅ |
| **Borda CNC no matcher** | `M8` **não** é confundido com `M80` nem com `T1.0` — a troca respeita a fronteira do código. | ✅ |
| **Ordem previsível** | As edições rodam **em cadeia, na ordem do lote**; a conferência conta na mesma ordem da gravação (número conferido = número gravado). | ✅ |
| **Vigia de alteração externa** | Se o arquivo mudou no disco (CAM, editor externo) desde a última conferência, o FlowNC **avisa e aborta a gravação daquele arquivo** em vez de sobrescrever. | ✅ |
| **Renomear tudo-ou-nada** | Valida o lote inteiro (nome inválido/repetido/colisão) **antes** de mover qualquer arquivo. | ✅ |
| **Sem backup, por decisão de produto** | O original fica no **seu PC** — o FlowNC não copia seus programas pra lugar nenhum. | ✅ (posicionar como privacidade, não como falta) |

---

## 3. Requisitos, distribuição e privacidade (fatos do FAQ)

Fonte: CONTEXTO §17.3, §13; copy §8 (FAQ) no ar.

| Fato | Valor | Status |
|---|---|---|
| Sistema | **Windows 10+ (64 bits)**, sem hardware especial | ✅ |
| Conexão | **100% offline**, sem servidor, sem internet | ✅ |
| Instalação | **Executável portátil** — extrai o ZIP e roda; sem admin, não altera o sistema | ✅ |
| Tamanho do download | **~211 MB** (ZIP); pasta extraída ≈559 MB | ✅ (confirmar no build atual) |
| Compatibilidade CNC | Lê G-code de **Fanuc, Siemens, Haas, Mazak, Heidenhain** (edita arquivo-texto padrão) | ✅ |
| Privacidade | Tudo local, **zero telemetria**; único dado coletado = o e-mail do formulário do site | ✅ |
| Beta | Teste gratuito durante o beta (expiração embutida no build; data só em Termos/fine-print — não em destaque) | ✅ |
| Abertura à prova de falha | Splash instantâneo + trava de instância única + aviso claro se o ZIP não foi extraído | ✅ (do build 03/07 em diante) |

---

## 4. Fatos de qualidade/engenharia (credibilidade — usar com cuidado)

Fonte: CONTEXTO §17.2 (Z1), auditoria 05/07.

| Fato | Valor | Uso na copy |
|---|---|---|
| Testes automatizados | **276 testes pytest verdes** (registro 06/07/2026) + `ruff`/`mypy` sem regressão + `qa_agent_test.py` 17/17 | ⚠ Sinal de credibilidade ("software de verdade, testado"), **não** número de vitrine. O nº exato muda — preferir **"centenas de testes automatizados"** ou confirmar no build. Pode soar jargão pro operador; melhor para o dono/técnico. |

> **Regra:** não transformar "276 testes" em manchete. É prova de bastidor (confiança), não benefício direto.

---

## 5. Âncoras econômicas (números de R$ — status de verificação)

Fonte: pesquisa Anexo C, banco §10, §14.

| Âncora | Valor usado | Fonte | Status |
|---|---|---|---|
| **Hora-máquina parada** (centro 3 eixos) | R$150–250 | **GRV Software 2024** (480 oficinas): R$189,78 Grande SP · R$179,82 MG | ⚠ A fonte mede **preço cobrado do cliente**, não "custo de hora parada" (conceitos vizinhos). Usar como **reforço direcional**; **não** citar como "custo de downtime" em anúncio pago sem validar. |
| **Fresa / inserto quebrado** | R$150–600 | — | ❌ **Sem fonte de mercado BR verificada.** Estimativa. Não usar como número firme em anúncio. |
| **Salário programador CNC BR** | ~R$3.000–4.500/mês (~R$17–26/h); página usa R$20/h | Portal Salário / Indeed | ✅ direcional |
| **Perfil demográfico** | ~34 anos, ensino médio/técnico, ~93% homens, 44h/semana | CAGED / Portal Salário | ✅ (contexto, não copy de venda) |
| **Mercado** | Software CNC global ~US$3,1 bi (2023, +2,8%/a.a.); máquinas-ferramenta BR ~US$900 M (2024) | Relatórios de mercado | ✅ (contexto interno, não página) |

---

## 6. Concorrência (inteligência verificada em 04/07/2026)

Fonte: banco §14 (dados conferidos com sites oficiais). Base do bloco comparativo.

| Concorrente | Preço (fonte oficial) | Lacuna vs. FlowNC | Status |
|---|---|---|---|
| **CIMCO Edit** | Assinatura US$15/30d–US$999/ano · vitalício US$475–3.629 | "File compare" é **par a par** (2 arquivos); **sem edição em lote real** de dezenas de arquivos | ✅ |
| **Predator CNC Editor** | A partir de ~US$250 (perpétuo ou /ano); ecossistema DNC | Editor **unitário**; foco em rede/DNC; **sem lote real** | ✅ |
| **G-Wizard Editor** | **Descontinuado** (confirmado no site oficial) | Público de busca **órfão** — oportunidade de captação | ✅ |
| **Notepad++ / genérico** | Grátis | 1 arquivo por vez, sem preview, sem relatório, sem noção de G-code | ✅ |

> **Fato-âncora do posicionamento:** *nenhum* concorrente pesquisado oferece **edição em lote real** (múltiplos arquivos, uma alteração, um preview, um relatório). É a lacuna central — ✅ verificável.

---

## 7. Provas visuais disponíveis (o que existe × o que falta)

Fonte: pesquisa §9 (inventário), `SESSION-HANDOFF-IMAGES.md`, `03-SPEC-IMAGENS.md`.

| Prova | Disponível hoje? | Observação |
|---|---|---|
| **Screenshots reais do app** (tema claro) — Lote, relatório, Editor 2D, seletor de máquina | ⚠ a **capturar** com dados de demo caprichados | O app existe e roda; falta gerar as capturas finais. Dark mode **não existe** (roadmap) — só tema claro. |
| **Demo navegável** (o próprio HTML contrato) | ✅ existe | Diferencial **único** — nenhum concorrente tem. Trunfo visual da página. |
| **GIFs de fluxo** (selecionar→montar→executar→relatório) | ❌ a produzir | Gravação do app. |
| **Imagens atmosféricas por IA** | ✅ geradas | `bg-transicao-spindle`, `bg-fechamento-usinagem`, `fundo-hero-industrial` + criativos do "caos do Bloco de Notas". |
| **Vídeo speed-run** (manual × FlowNC) | ❌ a produzir | Vira asset de anúncio também. |
| **Fotos reais de beta testers / chão de fábrica** | ❌ a coletar | Fotos de pessoas **sob restrição de IA** — precisa foto real. Nunca stock de "operário sorrindo". |

---

## 8. Lacunas e pendências (o que a copy NÃO pode afirmar ainda)

Consolidado — cada item é um ❌ até ser resolvido:

1. **❌ Número de tempo oficial** — conflito do Alerta nº 1 (decisão do Mestre).
2. **❌ Prova social real** — sem depoimentos, sem contagem de usuários/downloads. Proibido inventar. Entram só quando existirem (nome/cidade/foto reais).
3. **❌ Valor de fresa/inserto** verificado com fonte BR.
4. **❌ Preços e nomes dos planos** pós-beta (pendência do Mestre) — trava os cards de oferta e o ROI-02.
5. **❌ Condição de fundador** — o que exatamente o beta tester ganha no lançamento (pendência do Mestre).
6. **❌ Vídeo speed-run e GIFs** — a produzir.
7. **❌ Fotos reais** de beta testers / fábrica.
8. **⚠ Âncora hora-máquina** — usável como direcional, não como "custo de downtime" em anúncio pago.

---

## 9. Roadmap — o que é "em breve" (NUNCA afirmar como pronto)

Fonte: CONTEXTO §16, copy "No roadmap". Estes recursos **não existem** no v4:

- **Validação de códigos perigosos em tempo real** (linter). ❌ não existe.
- **Tradução automática entre dialetos** de controladores. ❌ não existe.
- **Dark mode** (tema escuro). ❌ não existe — o app é **tema claro**. (Já causou copy bloqueada em 05/07.)

> Só podem aparecer na faixa "No roadmap / em breve". Qualquer copy que dependa deles é 🔒 e não vai ao ar.

---

## Próxima etapa e registro

- **Concluído:** etapa 4 — arsenal de fatos, provas e lacunas, com o conflito de número de tempo destacado para decisão.
- **Próxima (aguarda "pode seguir"):** etapa 5 — `05-BENEFICIOS-OBJECOES.md` (matriz benefício → evidência → objeção → resposta).
- **Ações que dependem do Mestre (registradas, não bloqueiam a etapa 5):** decidir o número de tempo (Alerta nº 1); confirmar valor de fresa; preços/planos; condição de fundador.

### Changelog
- **2026-07-06 (v1):** documento criado na sessão dedicada de Pesquisa e Estratégia de Copy (etapa 4 da frente).
