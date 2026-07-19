# LP_v4_roteiro-video — Roteiro do vídeo demo da página de vendas (VIDEO-01)

Data: 2026-07-17 · Status: ✅ **APROVADO pelo Mestre (2026-07-17)** · Auditado contra o contrato
visual (Fase 3 do protocolo ✔). · **PRODUZIDO em 2026-07-18 — ver revisão v2 abaixo.**

> ## ⚠ Revisão v2 (2026-07-18) — o que foi produzido difere deste roteiro
>
> O vídeo foi produzido conforme o plano aprovado `docs/site/LP_v4/VIDEO-01/PLANO-VIDEO01-V2.md`,
> que **substitui** partes deste roteiro. As seções abaixo ficam como registro histórico da
> aprovação original; onde houver divergência, **vale o plano v2 + `VIDEO-01/LEIA-ME.md`**.
>
> Mudanças em relação ao roteiro original:
> - **Não é mais "UMA troca".** Entrou a cena **4b**: além de `G54→G55` nos 30, o vídeo monta
>   `T1 M06→T3 M06` (14 arquivos), `S1500→S2200` (10) e `M09→M07` (12) — rodapé fecha em
>   **30 programas · 66 alterações · 0 avisos**. O ponto do vídeo passou a ser "empilhe várias
>   alterações e aplique em todos", não uma troca única.
> - **Cartelas com a logo OFICIAL** de `docs/logo/` (proibido recriar a wordmark em
>   HTML/CSS/tipografia). Copy nova: abertura "Monte as alterações necessárias. Aplique em
>   todos." / "Avisa os erros antes de salvar — tudo em segundos."; fecho "Monte uma vez.
>   Aplique em todos. Salve sem medo."
> - **Legendas no padrão DS** (36px SemiBold, códigos G/M/T/S em IBM Plex Mono) e **cursor**
>   com halo pulsante contínuo + burst no clique.
> - **Sem zoom.** O roteiro original previa zooms de 140–160%; a produção mantém câmera 100%
>   parada (regra das diretrizes de produção) — a leitura vem das legendas grandes.
> - **Técnica de produção:** animação HTML autônoma dirigindo o contrato real (piloto
>   automático + Playwright), não captura manual. Duração final **41s** (limite 45s).
>
> **Pendência de copy:** o apoio da Seção 2 no ar ainda fala em "uma troca aplicada em 30
> programas". Precisa de ajuste via contrato `docs/marketing/01-COPY-PAGINA.md` **com aprovação
> do Mestre** — não alterado por conta própria.

Fonte: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (vence em qualquer divergência) +
`01-ROTEIRO-DEMO.md` (fluxo de cliques já validado contra o contrato) + PARTE E do
`docs/marketing/01-COPY-PAGINA.md` (copy) + `02-DS-PAGINA.md` §8 (regras visuais do vídeo).
Protocolo seguido: `docs/operacional/PROTOCOLO-DE-ROTEIRO-DE-VIDEO.md`.

> **Diferença pro `01-ROTEIRO-DEMO.md`:** aquele é o TUTORIAL (<3 min, 8 programas, 3 alterações,
> aviso âmbar) para o modal "Ver a demo". ESTE é o vídeo de VENDAS da LP v4: 41s, 30 programas,
> ~~UMA troca~~ **várias alterações (v2)**, caminho feliz — prova rápida, não aula. Os dois coexistem.
>
> **Decisão do Mestre (2026-07-17):** a animação HTML existente de 8 programas
> (`docs/site/v3/demo-anim.html` e variantes) fica **separada e fora de uso por enquanto** —
> não entra na LP v4. Este roteiro é o único vídeo aprovado para produção.

## Fase 0 — respostas (fechadas pelos contratos, não reperguntadas)

| Pergunta | Resposta | Fonte |
|---|---|---|
| Onde usa | Seção 2 da LP v4 (player principal) + teaser ~10s em loop no Topo | `03-SPEC` §5 VIDEO-01 |
| Objetivo único | O lead entender em ≤45s que monta a troca UMA vez, aplica em 30 programas e confere antes de salvar | copy S2 |
| Público | Fresador/operador CNC que edita programa no bloco de notas; nunca viu o app | `LP_v4_aprovado.md` |
| Duração / som | **41s**, mudo, legendas grandes dentro do vídeo | `02-DS` §8 |
| Tipo / fonte | Animação HTML dirigida do contrato real (técnica do `tools/build_demo_anim.py` — piloto automático sobre o `01-PAINEL-CONTRATO-VISUAL.html`; nunca sósia) | plano 33 passos |
| Cenário | Pasta `C:\CNC\FUROS\` com **30 programas** `O2500.cnc` … `O2529.cnc`; troca única **G54 → G55** | decisão Mestre (30) |
| Não mostrar | Biblioteca ISO ("Em breve"), Renomear/Inserir, avisos âmbar, banner de bloqueio, telas fora do Lote | regra caminho feliz |

**Por que G54 → G55:** é a mesma troca da micro-animação da Seção 4 (coerência visual da página),
liga direto com a Dor 2 ("o serviço mudou de máquina") e é instantaneamente reconhecível pelo
fresador (troca de origem/offset).

## Estrutura de marketing (por que o vídeo é assim)

1. **Gancho ≤3s** (retenção): a promessa antes de qualquer tela.
2. **Regra dos 3 passos**: o vídeo espelha exatamente as legendas da Seção 2 (Aponte → Monte →
   Confira e salve) — o lead vê na tela o que a página prometeu em texto.
3. **Momento-wow no meio** (~0:18): os 30 chips laranja brotando de uma vez — é O take do vídeo.
4. **Prova de segurança no fim**: confirmação deliberada + relatório — ataca a objeção nº 1
   ("e se der errado?") no momento em que o interesse está no pico.
5. **Eco do H1 no fecho**: "30 programas corrigidos. De uma vez." — fecha o loop com a headline.
6. **Sem CTA dentro do miolo** — o CTA é o botão da página logo abaixo do player (versão anúncio
   ganha cartela final, ver Molduras).
7. **"Sem corte e sem truque"**: planos abertos no início e no fim + relógio de parede do app
   nunca escondido; zoom guiado só no miolo (regra do `02-DS` §8).

---

## ROTEIRO — 7 cenas · 41 segundos

> Legenda = texto na tela (barra inferior). Ação = o que o piloto automático faz.
> Composição = enquadramento/câmera. Tempos em `m:ss.d`.

### CENA 1 — Gancho tipográfico (0:00,0 → 0:02,5 · 2,5s)
- **Composição:** cartela em fundo escuro do DS (`--bg-dark`), sem app ainda. Texto central,
  IBM Plex Sans Bold, 2 linhas, entra com fade rápido (200ms).
- **Texto da cartela:** `Uma troca. 30 programas.` (linha 1, grande) / `Sem corte e sem truque.`
  (linha 2, menor, `--tx-2-dark`).
- **Sem legenda de rodapé** (a cartela É o texto).
- **Técnica:** gancho de 2,5s — a promessa entra antes da primeira tela; quem rola o feed já
  entendeu o que vai ver.

### CENA 2 — Plano aberto: o app como ele abre (0:02,5 → 0:05,0 · 2,5s)
- **Composição:** **plano 100% aberto** (painel inteiro visível, sem zoom) — cumpre o "≥1 plano
  aberto no início". Tela "Edições em Lote" no estado vazio real: `#empty-state` ("Nenhum
  programa na área de trabalho"), corpo do editor atenuado (`await-import`).
- **Ação:** nenhuma — 2,5s parado (o espectador registra que é um app de verdade, do zero).
- **Legenda:** `Este é o FlowNC — começando do zero.`

### CENA 3 — Passo 1 · Aponte a pasta (0:05,0 → 0:12,0 · 7s)
- **Composição:** começa aberto; quando o painel lateral desliza, **zoom suave para ~140%**
  ancorado no painel direito (`#side-panel`). Cursor sempre visível, com halo 300ms antes de
  cada clique.
- **Ação (cliques reais do contrato):**
  1. Clique em **"Adicionar Programas ao Editor"** (estado vazio).
  2. Painel direito desliza da borda (160ms, modo Importar) mostrando a pasta `C:\CNC\FUROS\`
     e a lista `#imp-list` com os 30 arquivos.
  3. Clique em **"Selecionar visíveis"** (`#imp-selvis`) — os 30 checkboxes marcam em cascata
     rápida (~30ms cada, efeito "metralhadora" satisfatório).
  4. Clique em **"Adicionar à área de trabalho (30)"** (`#imp-add` — zoom fecha no botão 1s
     antes do clique: o **(30)** precisa ser lido).
  5. Painel fecha; a lista do Explorer preenche com as 30 linhas (`O2500.cnc`…`O2529.cnc`).
- **Legenda:** `1 · Aponte a pasta` → (na entrada da lista) `Ele lista os 30 programas.`
- **Ritmo:** cliques a cada ~1,2s; nada de pausa morta.

### CENA 4 — Passo 2 · Monte a troca + MOMENTO-WOW (0:12,0 → 0:22,0 · 10s)
- **Composição:** zoom ~160% no **Editor de Lote** (compositor, aba "Substituir" ativa em
  laranja). No clique de aplicar, o zoom **reabre para ~120%** para mostrar a lista recebendo
  os chips.
- **Ação:**
  1. Clique no checkbox mestre **"Selecionar tudo"** (`#chk-all`) — as 30 linhas marcam.
  2. Campo **De** (`#sub-from`): digita `G54` tecla a tecla (caret fake piscando, ~80ms/tecla).
  3. Campo **Para** (`#sub-to`): digita `G55`.
  4. Clique em **"Adicionar edição aos arquivos"** (`#btn-add`).
  5. **WOW (0:18):** os chips laranja `Substituir: G54 → G55` brotam nas linhas visíveis; em
     seguida **scroll automático suave** até o fim da lista (~2,5s) mostrando que TODAS as 30
     linhas ganharam o chip. Rodapé atualiza ao vivo: **30 com edição · 30 alterações**.
- **Legenda:** `2 · Monte a troca — uma vez só.` → (durante o scroll) `Aplicada nos 30. Nada foi
  salvo ainda.`
- **Técnica:** o scroll pela lista é a prova visual de escala (30 de verdade, não 8 + corte);
  "nada foi salvo ainda" arma a cena de segurança.

### CENA 5 — Passo 3a · Confira antes de salvar (0:22,0 → 0:28,0 · 6s)
- **Composição:** zoom ~150% na linha `O2500.cnc`.
- **Ação:**
  1. Clique no chip da linha `O2500.cnc` — a **gaveta inline** expande mostrando a alteração
     planejada `Substituir: G54 → G55` com os botões reais ✎ (Corrigir dados) e ✕ (Remover).
  2. Pausa de 2s (leitura).
  3. Recolhe a gaveta; zoom desce ao **rodapé de resumo** (`#resumo-bar`): **30 programas na
     área · 30 com edição · 30 alterações planejadas · 0 avisos** (1,5s parado — números reais).
- **Legenda:** `3 · Confira o que vai mudar — arquivo por arquivo.`
- **Técnica:** ataca a objeção "vai mudar coisa que eu não vi" antes de ela nascer.

### CENA 6 — Salvar: barreira + relatório (0:28,0 → 0:37,0 · 9s)
- **Composição:** zoom ~140% no canto inferior direito (botão Executar), depois centro
  (modais).
- **Ação:**
  1. Clique em **"Executar"** (`#btn-exec`, laranja).
  2. **Modal de confirmação** (`#modal-confirm`) abre — **pausa 2s** (o espectador lê: "As
     alterações planejadas serão aplicadas…"). Legenda entra JUNTO: `Nada é salvo sem a sua
     confirmação.`
  3. Clique deliberado em **"Confirmar e executar"**.
  4. **Modal de progresso** (`#modal-progress`) — barra preenche rápido (~1,5s).
  5. **Relatório de execução** (`#modal-report`) abre com o resultado por arquivo, checks
     verdes — **pausa 2,5s**. Legenda: `Relatório: o que mudou em cada programa.`
  6. Clique em **"Fechar"**.
- **Técnica:** é a cena que faz o "sem medo de errar" do H1 ser crível — confirmação
  deliberada + relatório = segurança demonstrada, não prometida. A legenda "Nada é salvo sem a
  sua confirmação" também faz a ponte de vocabulário salvar↔Executar (resolve a nota pendente
  do `LP_v4_copy-secoes.md`).

### CENA 7 — Fecho: plano aberto + eco do H1 (0:37,0 → 0:41,0 · 4s)
- **Composição:** **plano 100% aberto de novo** (cumpre o "plano aberto no fim") — o Explorer
  inteiro com as 30 linhas exibindo o badge verde **✓ Aplicado**.
- **Ação:** scroll lento e curto (~1,5s) pela lista de ✓; depois parado.
- **Legenda final (maior, centralizada sobre faixa):** `30 programas corrigidos. De uma vez.`
  + wordmark FlowNC pequena no canto (2s finais).
- **Técnica:** eco direto do H1 da página — o vídeo termina afirmando a headline que o lead
  acabou de ler.

---

## TEASER do Topo (~10s, loop, cortado do mesmo vídeo — não gravar de novo)

| Trecho | Origem | Duração |
|---|---|---|
| Digitação G54→G55 + clique aplicar | Cena 4 (itens 2–4) | ~4s |
| Chips brotando + início do scroll | Cena 4 (item 5) | ~3s |
| Relatório com checks verdes | Cena 6 (item 5) | ~1,5s |
| Lista com ✓ Aplicado | Cena 7 | ~1,5s |

- Sem cartelas, sem legendas de rodapé (o subtítulo do hero é a legenda, decisão da copy S1).
- Loop com crossfade de 300ms na emenda. Autoplay, mudo, `playsinline`, sem controles.

## Molduras por destino (miolo único, regra do protocolo)

- **Site (Seção 2):** o vídeo acima, exatamente. Botão play/replay do player da página.
- **Anúncio/redes (futuro):** mesmo miolo + cartela final extra de 3s: `Grátis no beta ·
  Windows` + wordmark grande (CTA vai no texto do anúncio, não na cartela).

## Especificações técnicas

- **Formato:** 16:9, 1920×1080, 30fps mínimo (60fps se o export aguentar), tema claro do app.
- **Legendas:** barra inferior, faixa translúcida escura `rgba(10,14,26,.82)`, texto branco
  IBM Plex Sans SemiBold **≥36px @1080p**, 1 linha, máx ~42 caracteres, mínimo 2s na tela,
  contraste ≥4.5:1 — legível no celular (o vídeo será visto pequeno).
- **Cursor:** sempre visível; halo (`.target-halo`) 300ms antes de cada clique; movimento
  suavizado (ease), nunca teleporte.
- **Peso-alvo:** MP4 H.264 ≤8MB (41s) + WebM; teaser 720p ≤1,5MB (substitui o atual
  `hero-demo-loop.mp4`). **Encode e embed:** seguir a ficha 🎬 VIDEO-01 do `03-SPEC-IMAGENS.md`
  §5 + `02-DS-PAGINA.md` §8.1 (sem faixa de áudio, faststart, `preload="none"` no principal,
  posters obrigatórios).
- **Sem som** (nem trilha) — autoplay silencioso é regra de navegador e o chão de fábrica não
  ouve vídeo.

## Produção (como outro agente recria)

1. **Fixtures:** ampliar a semente da demo de 8 → **30 programas** (`O2500.cnc`…`O2529.cnc`,
   todos contendo `G54`) — hoje `tools/build_demo_anim.py` semeia 8; é a única mudança de dado.
2. **Piloto automático:** dirigir o contrato com a mesma técnica da `demo-anim.html`
   (smoothMoveCursorTo + typeInto + cliques reais nos ids citados acima), com os tempos deste
   roteiro (constante `SPEED` já existe).
3. **Captura:** gravar a janela do navegador em 1080p (ou export Playwright), depois cortar o
   teaser conforme a tabela.
4. **Conferência final:** rodar 1 loop inteiro e validar contra o checklist abaixo.

## Checklist de fidelidade (Fase 3 do protocolo — auditado ✔)

- [x] Todo botão/campo citado existe com texto literal do contrato ("Adicionar Programas ao
  Editor", "Selecionar visíveis", "Adicionar à área de trabalho (N)", "Selecionar tudo",
  "Substituir", "Adicionar edição aos arquivos", "Executar", "Confirmar e executar",
  "Relatório de execução", "✓ Aplicado") — conferidos no `01-ROTEIRO-DEMO.md`, que foi validado
  contra o contrato.
- [x] Ordem de telas/estados = comportamento real (vazio → importar → chips → gaveta → modais).
- [x] Nenhuma tela "em breve", nenhum aviso/erro (caminho feliz deliberado).
- [x] Números da tela são reais (contador (30), rodapé 30·30·0) — nada estimado.
- [x] Duração 41s dentro do alvo 30–45s do contrato `03-SPEC` §5.
- [ ] Pendente de produção: fixture com 30 programas (item 1 acima).
