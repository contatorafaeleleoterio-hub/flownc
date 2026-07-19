# Plano — VIDEO-01 v2: cartelas oficiais, legendas DS, cursor evidente e múltiplas alterações

Data: 2026-07-18 · Status: **IMPLEMENTADO** (registro histórico) ·
A "Revisão 1 (2026-07-19)" anotada abaixo NÃO foi executada por este plano — ela **migrou para
o `PLANO-VIDEO01-V3.md`** (slogan na cartela, 3s + barra, ajuste de ritmo), que é o plano vivo.

## Contexto

O VIDEO-01 (`docs/site/LP_v4/VIDEO-01/`) é a prova central da LP v4 e será reusado em anúncios.
A versão atual tem 4 defeitos apontados pelo Mestre:
1. **Cartelas** (abertura/fecho) usam wordmark recriada em HTML/CSS — o manual da marca no DS proíbe ("não recriar a logo"; sempre usar a arte de `docs/logo/`). Texto da abertura foi substituído por copy aprovada em 2026-07-18.
2. **Legendas** pequenas (22px — o próprio DS §8 exige ≥36px @1080p) e pouco evidentes no celular.
3. **Cursor** sem indicação forte de execução — no celular não se percebe o clique.
4. **História errada:** o vídeo mostra UMA substituição e dá a entender que é uma por vez. O app monta várias alterações de tipos diferentes de uma vez — é o maior salto de percepção de valor.

Sem mudança em `flownc/` nem no contrato `01-PAINEL` (o build injeta só no `demo-video01.html` gerado) → **sem bump de versão**.

## Decisões fechadas com o Mestre (2026-07-18)

**Cartela de abertura** (logo oficial em cima, fundo `--bg-dark`) — **Revisão 1 (2026-07-19):**
```
[logo_flownc oficial — imagem]
EDITOR CNC                                       ← kicker pequeno, azul #2E6BE6, uppercase
Edição de múltiplos programas, sem medo de errar.
```
- As duas linhas anteriores ("Monte as alterações…" / "Avisa os erros…") foram REMOVIDAS pelo
  Mestre — a cartela tem UMA frase: o **slogan oficial da marca** (ver abaixo).
- **Duração fixa: 3,0s** — leitura tranquila sem deixar o espectador ansioso.
- **Barra de carregamento da cartela:** faixa azul na parte inferior da tela, espessura igual à
  de UMA das 3 barras da marca de velocidade da logo (medida na escala em que a logo é exibida
  na cartela); cresce da esquerda para a direita e atravessa a tela inteira em exatamente 3s
  (sincronizada com a duração da cartela). Azul das barras da logo.

**Slogan oficial da marca (decisão do Mestre, 2026-07-19):**
`Edição de múltiplos programas, sem medo de errar.`
Vira a frase-assinatura do FlowNC — registrar nos documentos de marca/copy (etapa 10).

**Cartela de fecho:** `Monte uma vez. Aplique em todos. Salve sem medo.` + logo oficial embaixo.

**Alterações do vídeo** (subconjuntos sobrepostos, distribuição irregular — nada uniforme):
| # | Edição | Arquivos | Como |
|---|---|---|---|
| 1 | Substituir `G54` → `G55` | 30/30 | ao vivo (cena WOW atual, mantida) |
| 2 | Substituir `T1 M06` → `T3 M06` | ~14 | **ao vivo acelerado** (~2,2s) — ensina que repete |
| 3 | Substituir `S1500` → `S2200` | ~10 | montada no piscar, brota em cascata |
| 4 | Substituir `M09` → `M07` | ~12 | idem (fixture ganha M09) |

Total ~66 alterações → rodapé e modal mostram números reais (`30 · 66 · 0 avisos`).
**Efeito híbrido:** ed. 2 ao vivo rápida → piscar curto (~250ms, dip suave) → eds. 3-4 aparecem prontas em cascata (`cascadeChips`). Gate de gravação continua exigindo 0 avisos.

## Etapas

1. **DS — especificar os componentes do vídeo** — `docs/marketing/02-DS-PAGINA.md` novo §8.2 (lower-third, cartelas com logo oficial, cursor guiado) + bloco espelho no `02-DS-PAGINA.html` — **intermediário**
2. **build.py — fixture + logo** — adicionar `M09` ao template `build_gc()` (linha ~34-39); injetar a logo oficial como data-URI (usar `docs/logo/logo_flownc.b64.txt` pronto) numa constante para o auto-player — **pequeno**
3. **auto-player.js — cartelas novas** — substituir `.wm` HTML por `<img>` da logo oficial (abertura linhas 277-279, fecho 347-348); kicker + slogan (Revisão 1); abertura com 3,0s exatos + barra de carregamento inferior (espessura de 1 barra da marca de velocidade, esquerda→direita em 3s); respiro mínimo = altura de letra, largura ≥110px — **intermediário**
4. **auto-player.js — legendas DS** — `#demo-sub`: 22→34px SemiBold, faixa `rgba(10,14,26,.86)` maior, códigos G/M/T/S em IBM Plex Mono destacado, pill "PASSO N DE 3" maior; textos novos por cena (tabela abaixo) — **intermediário**
5. **auto-player.js — cursor evidente** — halo circular permanente pulsante (~46px, azul translúcido, período 1,6s), burst laranja no clique (anel 40→80px), squash do cursor, flash curto de preenchimento no alvo clicado — **intermediário**
6. **auto-player.js — cena "múltiplas alterações"** (nova 4b, entre WOW e scroll): seleção em cascata rápida do subconjunto T (sel programático + render), digita `T1 M06`→`T3 M06`, Adicionar; dip 250ms enquanto monta S/M via `files[i].chips.push` + `renderFiles()`/`updateStats()`; cascata dos chips novos; rodapé salta 30→66 — **avançado**
7. **Gravar e validar** — `gravar.py` (gate: 30 arquivos, 0 avisos); assistir 1 loop no navegador validando a régua de ritmo natural (dá pra ler e acompanhar tudo — sem teto de duração, ver Regras) — **pequeno**
8. **Encode final** — `gerar_final.ps1`: re-tune `$teaserStart/$teaserDur` (linhas 29-30) e `-ss` dos posters (62, 65) conforme a duração final que o ritmo natural produzir; conferir MP4 ≤8MB (se a duração maior estourar, subir CRF), teaser ≤1,5MB — **pequeno**
9. **Registro** — atualizar `VIDEO-01/LEIA-ME.md` + `LP_v4_roteiro-video.md` (revisão do roteiro aprovado); regenerar capturas de `referencia/` (opcional); sinalizar pendência de copy: apoio da Seção 2 diz "**uma troca** aplicada em 30 programas" e o vídeo agora mostra várias → ajuste futuro via contrato `01-COPY` com aprovação — **pequeno**
10. **Registrar o slogan oficial** — gravar `Edição de múltiplos programas, sem medo de errar.` como frase-assinatura da marca em `docs/_canonico/08-DECISOES.md` (nova decisão vinculante) + `docs/marketing/01-COPY-PAGINA.md` (banco de copy), citando a decisão do Mestre de 2026-07-19 — **pequeno**

## Legendas novas (proposta por cena)

| Cena | Texto | Pill |
|---|---|---|
| 2 Importar | `Aponte a pasta — ele lista os 30 programas.` | Passo 1 de 3 |
| 3 Montar | `Monte a alteração: G54 → G55.` | Passo 2 de 3 |
| 4 WOW | `Aplicada nos 30. Nada foi salvo ainda.` | — |
| 4b Múltiplas (nova) | `Monte quantas alterações precisar…` → na cascata: `Ferramenta, rotação, refrigeração — juntas.` | — |
| 5 Scroll | `30 programas · 66 alterações. Nada salvo ainda.` | — |
| 6 Conferir | `Confira arquivo por arquivo.` → `Nada é salvo sem a sua confirmação.` | Passo 3 de 3 |
| 7 Relatório | `Relatório: tudo aplicado, sem avisos.` | — |

## Mapa técnico (levantado em 2026-07-18 — vale conferir antes de editar)

- `auto-player.js` (368 linhas): SPEED linha 19 (0.6) · cenas 276–350 · helpers: `wait` 126, `sub` 138, `showCard/hideCard` 144-145, `moveTo` 147, `click` 170, `type` 185, `smoothScroll` 221, `cascadeChips` 237 · CSS injetado 27–77 (`#demo-sub` 47-55, `#demo-card` 57-66) · override `addImportedToWorkspace` 253-263.
- `demo-video01.html` (gerado pelo build — nunca editar na mão): estado `files[]` linha 2038 (itens `{id,name,chips:[],sel,…}`) · `addEdit()` 3153 (chip `sub{from,to,conflict}` — `conflict = !GC[f.id].includes(from)` 3175) · `renderFiles()` 2796 (2+ chips por linha OK; overflow vira "+N" 2824) · `updateStats()` 3236 (rodapé `#s-progs/#s-edits/#s-warns`) · abas `#t-sub/#t-ins/#t-ren/#t-rem` 1450-1453 · campos `#sub-from` 1476 `#sub-to` 1481 · `#chk-all` 1595, `.chk` por linha 2830 · modais: `openConfirm` 3328, `executeAll` 3363, `buildReport` 3347.
- `build.py`: fixture `build_gc()` 29–41 (todos os 30 têm `G54`, `T1 M06`, `S1500`; NENHUM tem M09 hoje) · injeção `main()` 92–103.
- `gravar.py`: espera `__DEMO_DONE__` (43) · **gate linhas 59-60: falha se arquivos≠30 ou avisos≠0**.
- `gerar_final.ps1`: `$teaserStart=13.0`/`$teaserDur=9.0` (29-30) · posters `-ss 15.5` (62) e `-ss 1.0` (65).
- Logo oficial: `docs/logo/logo_flownc.png` (1200×186, proporção 6,45:1, mín. 110px) + `logo_flownc.b64.txt` (data-URI pronto). Proibido redesenhar em CSS/HTML/tipografia.

## Regras vinculantes

- Fidelidade: dirigir a UI real do contrato injetado — nunca inventar tela, número ou estado.
- Caminho feliz: 0 avisos âmbar (cada edição só em arquivos que contêm o código; M09 entra na fixture).
- Tokens do DS da página (`02-DS-PAGINA.md` §1): IBM Plex Sans/Mono, `--bg-dark #0A0E1A`, azul `#2E6BE6`, laranja `#E85D04` só em ação/chip.
- Contrato canônico `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` é intocável.
- **Ritmo natural (Revisão 1, 2026-07-19 — regra do Mestre, vinculante):** o vídeo anterior ficou
  acelerado demais — não dava pra acompanhar leitura e movimentos. **Não existe mais teto de
  duração** (o alvo 30–45s do `03-SPEC` §5 fica revogado pelo Mestre para este vídeo). Cada
  movimento, digitação e pausa usa o tempo que a compreensão pedir, simulando uma pessoa real
  configurando com calma: cursor viaja em velocidade humana, pausa de leitura após cada legenda
  e cada resultado na tela, digitação tecla a tecla visível. Critério de aprovação = dá pra
  acompanhar tudo lendo junto, não a duração total. Revisar `SPEED` (linha 19) e os `wait()` de
  todas as cenas sob essa régua. Única exceção fixa: cartela de abertura = 3,0s exatos.

## Verificação

1. `flownc\.venv\Scripts\python.exe docs\site\LP_v4\VIDEO-01\gravar.py` → passa o gate (30 arquivos, 0 avisos) e gera `producao\video01-raw.webm`.
2. Abrir `demo-video01.html` no navegador → assistir 1 loop: cartelas com logo oficial, legendas legíveis, cursor pulsando, cena 4b com chips variados, rodapé `30 · 66 · 0`.
3. `powershell -ExecutionPolicy Bypass -File docs\site\LP_v4\VIDEO-01\gerar_final.ps1` → 5 arquivos em `producao\`, MP4 ≤8MB, teaser ≤1,5MB, posters coerentes com o novo ritmo.
4. Reportar ao Mestre com os caminhos dos arquivos pra revisão visual (gate final é dele).
