# Etapa 11 — Elementos Visuais + Arco de Storytelling (versão única)

**Criado:** 2026-07-09 · **Revisado:** 2026-07-09 (v2 — pivô Storytelling) · **Etapa 11/14** · **Status:** produzido — aguarda gate "pode seguir".
**Base:** estruturas `08/09/10` + contrato `docs/marketing/03-SPEC-IMAGENS.md` + ativos reais já existentes no projeto.
**Decisão do Mestre (2026-07-09):** a página deixa de ser "vitrine de telas" e vira **narrativa de Storytelling** com **curiosidade** — imagem de **usinagem (fresadora/fábrica) como protagonista visual**, capturas do sistema **no mínimo (1–2 telas)** e só na revelação. **As versões A/B/C ficam CONGELADAS (mantidas, mas em pausa — não descartadas).** O Storytelling nasce como **Versão 4 (D)**, uma quarta versão própria, aproveitando o material já criado (estruturas, banco de copy, insumos). Foco atual = só a Versão 4.
**Escopo:** o arco narrativo, o mapa imagem→momento (usando ativos reais) e as regras visuais. **Sem copy final, sem layout, sem código.**

> Legenda: 📷 captura sistema · 🎬 vídeo/GIF · 🏭 foto de usinagem/atmosfera · 🎨 SVG/gráfico inline · 🧩 componente.

---

## 1. Princípio visual (a regra que manda em tudo)

**A máquina e a fábrica contam a história; o sistema só aparece quando a curiosidade já está no talo.**
- Protagonista visual = usinagem (fresa, fuso, cavaco, chão de fábrica). O visitante se vê ali.
- Sistema = **ator coadjuvante**, entra tarde, parcial, nunca como galeria. Máximo **2 capturas** na página; o resto vive na **demo navegável** (sob clique).
- Curiosidade > exposição: mostrar o **resultado** e o **antes**, esconder o "como" até a revelação e a demo.
- Menos imagens, muito respiro. Cada imagem carrega um beat da narrativa, não decora.

---

## 2. Ativos reais já existentes (inventário verificado no projeto)

Verificados em `site/assets/img/`. **Prioridade: usar estes; nada aleatório.**

| Arquivo | Conteúdo real | Papel na narrativa |
|---|---|---|
| 🏭 `fundo-hero-industrial` | Fileira de centros de usinagem CNC, fábrica escura, cinematográfico | **Abertura** (fundo do hero, tela cheia escurecida) |
| 🏭 `criativo-anuncio-16-9` | Split "jeito antigo × moderno": monitor velho c/ G-code + caderno + paquímetro na bancada · CNC usinando | **Dor** (é o "antes" real — dispensa DOR-01 desenhado) |
| 🏭 `bg-transicao-spindle` | Close do fuso/fresa com cavaco, tom frio | **Transição/agitação** (fundo de seção entre dor e teaser) |
| 🏭 `bg-fechamento-usinagem` | Morsa azul + fresa dentro da máquina | **Fechamento** (fundo esmaecido + logo) |
| 🏭 `criativo-anuncio-1-1` | Versão quadrada do criativo (validar recorte) | Reserva / mobile / OG |
| 📷 `hero-lote-completo` | Tela Edições em Lote (chips + Executar) | **Revelação** (1ª das 2 telas — "a fila pronta") |
| 📷 `solucao-relatorio-auditoria` | Relatório "aplicadas com sucesso" + checks | **Revelação** (2ª tela — "conferido, sem erro") |
| 📷 `solucao-editor-2d` / `solucao-perfil-maquina` / `solucao-aviso-conflito` / `solucao-edicao-lote` | Editor 2D, seletor, badge conflito, crop lote | **Demo navegável** (sob clique) — **fora** do corpo da página |
| 🎬 `hero-demo-loop.mp4/.webm` | Loop chips brotando | Dentro da **demo**, não no hero |
| 🎨 `zoom-pilar-1` | Crop de sistema | **Teaser desfocado** antes da revelação (espiada) |

**Lacunas visuais que sobram (fichar no `03-SPEC` só se necessário):** retrato do fundador no chão de fábrica (PROVA-04, foto real do Rafael — ideal para a prova), selo "Feito no Brasil" (PROVA-03, SVG), tabela comparativa (COMP-01, 🧩), gráficos ROI (ROI-01/03, 🎨), formulário (FORM-01, 🧩). **Nenhuma nova foto de usinagem precisa ser gerada** — o acervo cobre o arco.

---

## 3. O arco de Storytelling (spine único — substitui a ordenação de 08/09/10)

Sete beats. Cada beat tem 1 função emocional, 1 mídia dominante e uma regra de curiosidade.

| # | Beat | Função | Mídia dominante | Curiosidade |
|---|---|---|---|---|
| **1** | **Cena** | Identificação: "essa é a minha fábrica" | 🏭 `fundo-hero-industrial` (tela cheia, escurecido) | **Zero sistema.** Só a máquina cara e a headline. Abre um loop aberto ("e se o gargalo não fosse ela?"). |
| **2** | **A ferida** | Agitar a dor real do preparo manual | 🏭 `criativo-anuncio-16-9` (bancada/G-code no bloco de notas) | Mostra o **sofrimento**, não o app. O leitor revive o próprio dia. |
| **3** | **O custo** | Nomear o prejuízo (máquina parada) | 🏭 `bg-transicao-spindle` como fundo + 🎨 ROI leve | Números direcionais; ainda **sem** solução visível. |
| **4** | **A virada** (teaser) | Prometer saída e gerar vontade | 🎨 `zoom-pilar-1` **desfocado**, recorte parcial | "A fila inteira sai pronta em minutos — e você confere antes de gravar." **Não mostra como.** Convida a demo/scroll. |
| **5** | **A revelação** | Pagar a curiosidade, com parcimônia | 📷 `hero-lote-completo` + 📷 `solucao-relatorio-auditoria` (**só estas 2**) | Mostra o **resultado** (fila pronta + conferida). Editor/seletor ficam pra demo — "tem mais lá dentro". |
| **6** | **Prova + oferta** | Confiança honesta + converter | 🏭/📷 retrato do fundador na fábrica + 🧩 form beta | Fundador real no chão de fábrica > depoimento inventado. CTA único. |
| **7** | **O retorno** | Fecho: a máquina volta a rodar | 🏭 `bg-fechamento-usinagem` esmaecida + logo branca | Fecha o loop aberto do beat 1. CTA terminal. |

**Demo navegável** = sob clique nos CTAs secundários (modal), onde moram editor 2D, seletor, avisos e o `hero-demo-loop`. É o "prêmio" de quem quer ver tudo — nunca despejado no corpo.

**FAQ** entra entre 6 e 7 (acordeão, sem imagem).

### Relação com A/B/C (congeladas)
A/B/C **permanecem documentadas e válidas** (`08/09/10`), apenas **pausadas** — não são refeitas nem descartadas. A Versão 4 (D) é **outra página**, construída sobre este arco. Quando fizer sentido, A/B/C podem inclusive **doar o ângulo/headline** para variantes internas do beat 1–4 da D, mas isso é reuso de copy, não fusão de estruturas. A estrutura própria da Versão 4 está em `ESTRUTURA-D-STORYTELLING.md`.

---

## 4. Regras visuais transversais

1. **Usinagem primeiro, sistema depois e pouco** (máx. 2 capturas no corpo).
2. **Nunca sistema como imagem-líder do hero** (era assim na v1 desta etapa — revertido).
3. Fundos de atmosfera sempre **escurecidos/overlay** para o texto respirar e ter contraste AA.
4. Capturas do sistema: **tema claro**, moldura coesa, dados de chão de fábrica (`O2583.nc`…).
5. **Sem imagem gerada por IA como prova de produto**; atmosfera IA é aceitável só como fundo/mood (já é o caso dos `_geradas`).
6. a11y: todo SVG ilustrativo `aria-hidden="true"` + `focusable="false"`; fundos com texto legível têm `role`/alt adequado.
7. Números direcionais (hora-máquina, fresa) com disclaimer até resolver o **Alerta nº 1**.
8. Peso/performance: WebP q=82, @2x/@1x; o LCP agora é o **fundo de usinagem** do hero (otimizar prioritário).

---

## Registro
- **Concluído:** etapa 11 (v2) — arco de Storytelling da **Versão 4 (D)**, mapa imagem→beat com ativos reais de usinagem, sistema reduzido a 1–2 telas.
- **Impacto:** A/B/C (`08/09/10`) **congeladas**; a Versão 4 é uma quarta página com estrutura própria (`ESTRUTURA-D-STORYTELLING.md`). Etapas 12 (componentes) e 13 (implementação) herdam este spine.
- **Próxima:** etapa 12 — `12-COMPONENTES.md` (header, CTA sticky, form beta, cards de dor, acordeão FAQ, selos, modal de demo).
- **Pendências (não bloqueiam):** Alerta nº 1; retrato real do fundador (PROVA-04) a produzir; confirmar recorte do `criativo-anuncio-1-1`.

### Changelog
- **2026-07-09 (v2):** pivô para Storytelling+curiosidade (decisão do Mestre); usinagem como protagonista, sistema mínimo, A/B/C viram variações de ângulo. Substitui a v1 (que usava captura de sistema como imagem-líder).
- **2026-07-09 (v1):** inventário de ativos e imagem-líder por versão (abordagem sistema-primeiro).
