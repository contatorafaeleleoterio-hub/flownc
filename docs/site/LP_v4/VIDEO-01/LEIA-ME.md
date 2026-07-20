# VIDEO-01 — Demo animada da LP v4 (pasta de trabalho autossuficiente)

Data: 2026-07-18 · **v2** (executada conforme `PLANO-VIDEO01-V2.md`) · Alvo: LP v4, Seção 2 +
teaser do Topo

Esta pasta produz o **VIDEO-01** — a demonstração de **~47s** que mostra o FlowNC montando
**várias alterações** (`G54→G55`, `T1 M06→T3 M06`, `S1500→S2200`, `M09→M07`) e aplicando em
**30 programas de uma vez**, com conferência antes de salvar. Tudo aqui é próprio e
independente. A técnica é uma **animação HTML autônoma** que dirige a UI REAL do produto (o
contrato visual canônico) por piloto automático — o vídeo é 100% fiel, sem inventar tela, e
sai por **custo zero** (sem IA generativa).

**O que mudou na v2:** cena nova de múltiplas alterações (4b), cartelas com a **logo oficial**
(`docs/logo/`, nunca recriada em CSS), legendas maiores no padrão DS (36px, códigos em Mono),
cursor com halo pulsante + burst no clique, e fixture com `M09`.

## Como gerar o vídeo — 2 comandos

Pré-requisito único (uma vez): `winget install Gyan.FFmpeg` (feche e reabra o terminal).

```
flownc\.venv\Scripts\python.exe docs\site\LP_v4\VIDEO-01\gravar.py
powershell -ExecutionPolicy Bypass -File docs\site\LP_v4\VIDEO-01\gerar_final.ps1
```

1º comando: monta a página e **grava a animação** (uma passada) em `producao\video01-raw.webm`,
já com cartelas, legendas e cursor embutidos. Valida sozinho "30 programas · 0 avisos".
2º comando: gera os arquivos finais em `producao\`.

## O que sai (em `producao\`)

| Arquivo | Uso |
|---|---|
| `flownc-demo.mp4` | vídeo do site (1080p, sem áudio, faststart, ≤8MB) |
| `flownc-demo.webm` | segunda fonte para o `<video>` |
| `hero-demo-loop.mp4` | teaser 10,8s (720p, ≤1,5MB) para o loop do Topo |
| `flownc-demo-poster.jpg` · `hero-demo-poster.jpg` | posters (`poster=` do vídeo) |
| `video01-raw.webm` | master bruto da gravação |

## Arquivos desta pasta

- `PLANO-VIDEO01-V3.md` — o plano da rodada atual (slogan + barra de 3s + ritmo 0.6);
  `PLANO-VIDEO01-V2.md` é o histórico da rodada anterior (mapa técnico + regras).
- `auto-player.js` — motor da animação: as 8 cenas, cursor, legendas, cartelas. Ritmo global na
  constante `SPEED` (0.6 ≈ 47s; menor = mais rápido — ajuste fino do Mestre 2026-07-19: ritmo
  natural manda, sem teto de duração). As cartelas usam `holdReal()`, que fixa o
  tempo de leitura em segundos reais mesmo se o `SPEED` mudar.
- `build.py` — injeta a fixture de 30 programas (todos com `G54`, `T1 M06`, `S1500` e `M09`) +
  a logo oficial em data-URI + o motor no contrato real, gerando `demo-video01.html`.
  **Nunca** edita o contrato original — e `demo-video01.html` é gerado, nunca editado à mão.
- `gravar.py` — build + gravação Playwright + validação.
- `gerar_final.ps1` — encode dos entregáveis (ajuste `$teaserStart`/`$teaserDur` se mudar o ritmo).
- `demo-video01.html` — página gerada (abra no navegador para pré-visualizar em loop, com
  botões Pausar/Recomeçar; a URL `?record=1` roda uma vez sem os botões).
- `referencia/` — capturas PNG das 7 cenas (só conferência visual; o vídeo não depende delas).

## As 8 cenas (roteiro, ~47s)

1. **Abertura** (cartela 3,0s fixos, logo oficial + `EDITOR CNC`): slogan oficial da marca
   "**Edição de múltiplos programas, sem medo de errar.**" (`08-DECISOES.md` `#17`) + barra de
   carregamento azul na base atravessando a tela em 3s → revela o app.
2. **Passo 1** — aponta a pasta, seleciona os 30, adiciona à área de trabalho.
3. **Passo 2** — seleciona tudo, digita `G54` → `G55`.
4. **WOW** — aplica: os 30 chips laranja brotam em cascata. "Aplicada nos 30. Nada foi salvo ainda."
5. **4b · Múltiplas alterações** — `T1 M06→T3 M06` digitada ao vivo em 14 arquivos; num piscar
   de 250ms entram `S1500→S2200` (10) e `M09→M07` (12). Rodapé salta para **66 alterações**.
6. **Prova** — rola a lista até o fim: "30 programas · 66 alterações. Nada salvo ainda."
7. **Passo 3** — confere a gaveta, clica Executar, modal "30 · 66 · 0 avisos".
8. **Resultado** — relatório verde, lista com 30 ✓, fecho: "Monte uma vez. Aplique em todos.
   Salve sem medo." + logo oficial.

> **Por que os subconjuntos são irregulares:** cada alteração pega um grupo diferente e
> sobreposto de arquivos (14 / 10 / 12) — é assim no chão de fábrica, e mostra que dá pra
> empilhar alterações distintas antes de salvar. Os grupos ficam em `SUB_T`/`SUB_S`/`SUB_M`
> no `auto-player.js`. A fixture tem os 4 códigos em **todos** os 30 programas, então qualquer
> subconjunto fecha com **0 avisos**.

## Fidelidade (garantida)

Câmera 100% parada, sem zoom/pan; UI intocada (é o contrato real dirigido, não um sósia);
textos sempre legíveis; **0 avisos** — validado a cada gravação pelo `gravar.py`, que falha se
não fechar 30 programas / 0 avisos. Marca: só a arte oficial de `docs/logo/`, nunca uma
wordmark recriada em tipografia.

Colocação no site (embed, `preload`, posters) segue a ficha 🎬 VIDEO-01 do
`docs/marketing/03-SPEC-IMAGENS.md` §5 — etapa separada, com aprovação do Mestre.

## Pendências conhecidas

- **Copy da Seção 2 (pendente de aprovação):** o texto de apoio no ar fala em "**uma troca**
  aplicada em 30 programas", mas o vídeo agora mostra **várias alterações** empilhadas. Ajuste
  deve passar pelo contrato `docs/marketing/01-COPY-PAGINA.md` com aprovação do Mestre — não
  alterar por conta própria.
- **Ritmo do "Gravando programas":** o modal de progresso ocupa ~10s dos ~47s (comportamento real
  do app com 30 arquivos). Cabe no limite, mas é candidato a encurtar numa próxima rodada.
