# LP_v4_guia-flow — Produzir o VIDEO-01 no Google Flow (Veo), cena por cena

Data: 2026-07-18 · Status: **pronto para executar** (Passo 0 concluído em 2026-07-18)
Fonte: `LP_v4_roteiro-video.md` (roteiro oficial aprovado, 41s) adaptado para produção no
Google Flow — **encurtado para ~34s** · capturas reais em `docs/site/LP_v4/capturas/` ·
specs de encode: `docs/marketing/03-SPEC-IMAGENS.md` §5 + `02-DS-PAGINA.md` §8.

**Método em 3 linhas:** cada cena vira um clipe no modo **"Frames para vídeo"** do Flow:
você entrega **2 capturas reais** (quadro inicial + quadro final) + **1 prompt pronto** (copiar
daqui). O Veo só anima a transição entre as duas telas verdadeiras — é o jeito de usar IA
generativa **sem inventar a UI**. Legendas e cartelas entram depois, por script (1 comando).

---

## 1. A ferramenta (o que você precisa saber do Flow)

- **Acesso:** https://labs.google/flow → entrar com a conta Google. Precisa de plano com
  créditos: **Google AI Pro = 1.000 créditos/mês** (dá folga; o vídeo inteiro usa ~140).
- **Modos de criação** (seletor na caixa de prompt): *Texto para vídeo*, **Frames para vídeo**
  (o nosso — aceita quadro inicial e final), *Ingredientes para vídeo* (referências soltas —
  não usar: menos fiel para UI de software).
- **Cada geração = 1 clipe de ~8s.** Não existe "gerar o vídeo de 34s de uma vez" — por isso
  o roteiro foi fatiado em 7 clipes. Cada clipe leva 1–3 min para gerar.
- **Custo por geração:** Veo *Fast* ≈ **20 créditos** · *Quality* ≈ **100** · upscale
  1080p no download = **0 créditos**. Cada re-tentativa cobra de novo.
  Orçamento do vídeo: 7 clipes × 20 = **140 créditos** (Fast); pior caso com re-rolls e 2
  upgrades para Quality ≈ 450 — cabe no plano Pro.
- **Scenebuilder:** o storyboard interno — junta os clipes na ordem, apara cada um com as
  alças e baixa a cena inteira num MP4 só (1080p).
- **Áudio:** o Veo gera som junto — **ignorar**; nosso vídeo é mudo e o script final remove
  a faixa de áudio.
- Limitação honesta: o Veo pode borrar texto pequeno da UI no MEIO da transição (os quadros
  inicial/final ficam nítidos porque são as capturas reais). Os prompts abaixo já minimizam
  isso; se um clipe sair ruim, é re-roll (§7). Zooms do roteiro original foram removidos de
  propósito: câmera 100% parada = menos espaço para a IA inventar (e reforça o
  "sem corte e sem truque").

## 2. Passo 0 — recaptura das telas ✅ CONCLUÍDO (2026-07-18)

**Defeito encontrado e corrigido:** a rodada de 2026-07-17 ampliou a pasta de exemplo do
contrato para 30 programas mas **não ampliou o `GC`** (conteúdo dos arquivos) — só 5 tinham
`G54`, e as capturas saíram com "25 avisos" âmbar, contra o roteiro (caminho feliz, 0 avisos).
As 13 telas foram **regravadas em 2026-07-18** com fixture correta (30/30 com `G54`) e
validadas: rodapé "30 · 30 · 30 · **0 avisos**", modal "30 · 30 · **0 AVISOS**", relatório
"Todas as alterações foram aplicadas com sucesso" e cena7 com 30 ✓ verdes.

Se um dia precisar regravar (ex.: contrato visual mudou), rode:

```
flownc/.venv/Scripts/python.exe _sessao/capturar_video01.py
```

O script (`_sessao/capturar_video01.py`) copia o contrato para uma página temporária,
semeia `FOLDER`+`GC` com os 30 programas, dirige a UI via Playwright, sobrescreve os PNGs
com os mesmos nomes e valida sozinho o "0 avisos". Os ⚠ nas fichas dos clipes da §5 já
estão resolvidos — todas as capturas em `docs/site/LP_v4/capturas/` estão limpas.

## 3. O vídeo encurtado — 41s → ~34s (o que mudou e por quê)

| Corte | Motivo |
|---|---|
| 7 cenas → 7 clipes de Flow, mas apara-se cada um (8s → 2,5–5s) | ritmo de anúncio; nada de pausa morta |
| Zooms de 140–160% removidos | câmera parada = IA não inventa; legibilidade vem da legenda grande |
| Modal de progresso (cena 6, item 4) cortado | 1,5s que não vendem; vai direto ao relatório |
| Gaveta de conferência: entra já aberta | economiza 2s de animação de abrir |
| Cartela do gancho sai do Flow e vira pós (script) | texto por IA borra; assim fica pixel-perfeito e grátis |

**Linha do tempo final (34,0s):**

| Trecho | Intervalo | Conteúdo |
|---|---|---|
| Cartela | 0:00,0–0:02,5 | "Uma troca. 30 programas." / "Sem corte e sem truque." (gerada pelo script) |
| Clipe 1 | 0:02,5–0:05,0 | logo FlowNC → app aberto vazio |
| Clipe 2 | 0:05,0–0:10,0 | Passo 1 · seleciona os 30 na pasta e adiciona |
| Clipe 3 | 0:10,0–0:15,0 | Passo 2 · marca tudo, digita G54 → G55 |
| Clipe 4 | 0:15,0–0:20,0 | **WOW** · clique e os 30 chips laranja brotam |
| Clipe 5 | 0:20,0–0:24,0 | scroll até o fim da lista (prova das 30) |
| Clipe 6 | 0:24,0–0:29,0 | Passo 3 · confere a gaveta → Executar → modal de confirmação |
| Clipe 7 | 0:29,0–0:34,0 | relatório verde → lista com 30 ✓ + cartela-eco do H1 |

## 4. Procedimento único no Flow (decore uma vez, repita 7×)

1. https://labs.google/flow → **Novo projeto** (criar UM projeto e gerar os 7 clipes dentro
   dele — senão o Scenebuilder não os junta).
2. Na caixa de prompt, troque o modo para **"Frames para vídeo"** (*Frames to Video*).
3. Nas configurações da caixa (ícone de controles): **Modelo = Veo (Fast)** — o mais novo
   disponível; **Saídas por comando = 1**; **Proporção = Paisagem 16:9**; se houver opção de
   duração, **8s**.
4. **"+ Frame inicial"** → enviar o PNG indicado no clipe · **"+ Frame final"** → o outro PNG.
   Pasta das imagens (colar no Explorer):
   `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\site\LP_v4\capturas`
5. Colar o **prompt do clipe** (blocos da §5) e clicar em **gerar** (botão de seta).
6. Assistir. Texto da UI legível e nada inventado? → menu **⋯ → Adicionar à cena**.
   Saiu ruim? → §7 (re-roll).

É isso: por clipe você entrega à ferramenta **2 PNGs + 1 prompt colado** (~30s de trabalho).

## 5. Os 7 clipes — o que entregar em cada um

> ⚠ = usar a versão RECAPTURADA (Passo 0). Os prompts são em inglês de propósito (o Veo
> obedece melhor); não traduzir. "Aparar para Xs" = corte no Scenebuilder (§6).

### CLIPE 1 — Abertura: marca → produto (aparar para 2,5s)
- Frame inicial: `cena1-abertura-logo.png` · Frame final: `cena2-plano-aberto-estado-vazio.png`
- Prompt:

```text
Screen recording of a Windows desktop application. The video starts on the start frame: the "FlowNC" logo wordmark (blue italic "Flow", orange bold "NC", blue speed lines) centered on a very dark navy background, with the small caption "Editor CNC" under it. The logo holds perfectly still for the first 2 seconds, then the whole screen cross-fades smoothly into the end frame: the FlowNC application window, a clean light-mode CNC batch editor with a white interface, left sidebar menu, orange "Edições em Lote" menu item, and an empty workspace panel with an orange button. After the cross-fade the app window holds perfectly still. Locked static camera, no zoom, no pan, no parallax. Flat 2D software UI. All interface text stays sharp, unchanged and legible. No invented UI elements, no added text or captions, no watermarks, no people. The transition completes by second 4, then nothing moves.
```

### CLIPE 2 — Passo 1 · Aponte a pasta (aparar para 5s)
- Frame inicial: `cena3a-painel-importar-30-listados.png` · Frame final: `cena3c-lista-30-sem-edicao.png`
- Prompt:

```text
Screen recording of FlowNC, a Windows desktop CNC editor app, light mode, white UI, orange accent buttons. Start frame: a side panel titled "IMPORTAR DE PASTA" lists 30 CNC program files (02500, 02501, 02502...) each with an empty checkbox, over the main app window. The mouse cursor clicks the link "Selecionar visíveis" at the top right of the panel: all 30 checkboxes tick on in a fast satisfying top-to-bottom cascade. The cursor then moves down and clicks the button "Adicionar à área de trabalho" at the bottom of the panel. The side panel slides away to the right edge and the main workspace fills with the same 30 file rows (02500.cnc to 02529.cnc), ending exactly on the end frame with a small dark toast notification at the bottom center. Locked static camera, no zoom, no pan. Flat 2D software UI, crisp sharp legible interface text at all times, realistic smooth cursor motion, no invented UI elements, no added text, no watermarks, no people. The action completes by second 6, then the screen holds still.
```

### CLIPE 3 — Passo 2 · Monte a troca (digitação) (aparar para 5s)
- Frame inicial: `cena3c-lista-30-sem-edicao.png` · Frame final: `cena4a-compositor-g54-g55.png`
- Prompt:

```text
Screen recording of FlowNC, a Windows desktop CNC editor app, light mode, white UI, orange accent buttons. Start frame: a workspace list titled "Área de trabalho" shows 30 file rows (02500.cnc to 02529.cnc) with empty checkboxes; at the top sits a compose bar with tabs (the tab "Substituir" is active in orange) and two empty input fields labeled "DE (CÓDIGO ATUAL)" and "PARA (NOVO CÓDIGO)". The mouse cursor clicks the master checkbox in the list header: all 30 rows tick on and tint light orange in a quick top-to-bottom cascade, and the badge near the header reads "30 selecionados". The cursor then clicks the field "DE (CÓDIGO ATUAL)" and types the text "G54" character by character with a blinking text caret; then clicks the field "PARA (NOVO CÓDIGO)" and types "G55" the same way. The cursor comes to rest over the orange button "Adicionar edição aos arquivos", matching the end frame exactly. Locked static camera, no zoom, no pan. Flat 2D software UI, crisp sharp legible text, smooth realistic cursor, no invented UI, no added text, no watermarks, no people. The action completes by second 6, then the screen holds still.
```

### CLIPE 4 — O momento-WOW: chips brotam nos 30 (aparar para 5s)
- Frame inicial: `cena4a-compositor-g54-g55.png` · Frame final: `cena4b-chips-aplicados-topo.png` ⚠
- Prompt:

```text
Screen recording of FlowNC, a Windows desktop CNC editor app, light mode, white UI, orange accent buttons. Start frame: a workspace list of 30 CNC file rows, all selected with a light orange tint; two fields above read "G54" and "G55"; the cursor hovers the orange button "Adicionar edição aos arquivos". The cursor clicks the button once. Immediately, a small orange tag chip reading "G54 → G55" pops into every visible file row, one after another in a very fast satisfying top-to-bottom rapid-fire cascade, less than one second total. The row checkboxes untick back to normal, the counters in the bottom status bar tick up to 30, and a small dark toast notification appears at the bottom center, matching the end frame exactly. Nothing else changes. Locked static camera, no zoom, no pan. Flat 2D software UI, crisp sharp legible text at all times, no invented UI elements, no added text, no watermarks, no people. The action completes by second 4, then the screen holds perfectly still.
```

### CLIPE 5 — Prova das 30: scroll até o fim (aparar para 4s)
- Frame inicial: `cena4b-chips-aplicados-topo.png` ⚠ · Frame final: `cena4c-chips-aplicados-fim-lista.png` ⚠
- Prompt:

```text
Screen recording of FlowNC, a Windows desktop CNC editor app, light mode, white UI. Start frame: a workspace list of CNC file rows (02500.cnc, 02501.cnc...), each row carrying a small orange tag chip reading "G54 → G55". The only motion in the whole video: the file list scrolls down smoothly, steadily and continuously from the top to the very end of the list, revealing that every single one of the 30 rows carries the same orange "G54 → G55" chip, and stops exactly at the last row "02529.cnc", matching the end frame. The window frame, header, compose bar and bottom status bar stay completely fixed; only the list content moves vertically, like a real UI scroll. Locked static camera, no zoom, no pan, no cursor movement. Flat 2D software UI, crisp sharp legible text at all times, no invented UI, no added text, no watermarks, no people. The scroll completes by second 6, then the screen holds still.
```

### CLIPE 6 — Passo 3 · Confira e execute (aparar para 5s)
- Frame inicial: `cena5a-gaveta-conferencia-O2500.png` ⚠ · Frame final: `cena6a-modal-confirmacao.png` ⚠
- Prompt:

```text
Screen recording of FlowNC, a Windows desktop CNC editor app, light mode, white UI, orange accent buttons. Start frame: in the workspace list, an inline details drawer titled "DETALHES DAS EDIÇÕES · 02500.CNC" is expanded under the first file row, showing the planned edit "Substituir: G54 → G55". The drawer holds open for a moment, then the cursor clicks its "Fechar" button and the drawer collapses back into the row. The cursor then travels to the bottom right corner and clicks the orange button "Executar". A centered modal dialog titled "Confirmar execução" fades in over a dimmed darkened background, showing the numbers 30 PROGRAMAS and 30 ALTERAÇÕES, with a "Cancelar" button and an orange "Confirmar e executar" button; the cursor comes to rest over the orange button, matching the end frame exactly. Locked static camera, no zoom, no pan. Flat 2D software UI, crisp sharp legible text, smooth realistic cursor, no invented UI, no added text, no watermarks, no people. The action completes by second 6, then the screen holds still.
```

### CLIPE 7 — Relatório verde + fecho (aparar para 5s)
- Frame inicial: `cena6c-relatorio-execucao.png` ⚠ · Frame final: `cena7-plano-aberto-30-aplicados.png` ⚠
- Prompt:

```text
Screen recording of FlowNC, a Windows desktop CNC editor app, light mode, white UI, orange accent buttons. Start frame: a centered modal titled "Relatório de execução" over a dimmed app window, listing CNC file names each with a green check circle and the note "1 alteração(ões) aplicada(s)". The modal holds still for 2 seconds so it can be read. Then the cursor clicks the orange "Fechar" button; the modal fades out and reveals the full workspace list where every one of the 30 file rows now carries a green check chip reading "G54 → G55", matching the end frame exactly. The list holds perfectly still to the end. Locked static camera, no zoom, no pan. Flat 2D software UI, crisp sharp legible interface text at all times, no invented UI elements, no added text, no watermarks, no people. The action completes by second 5, then nothing moves.
```

## 6. Montagem no Scenebuilder + download

1. Com os 7 clipes bons adicionados à cena, abrir o **Scenebuilder** (painel de cena).
2. Arrastar para a ordem 1→7.
3. **Aparar cada clipe** com as alças: manter o COMEÇO (o quadro inicial é a captura real,
   nítida) e cortar o rabo parado até a duração da tabela da §3. Se a ação do Veo demorar
   mais que o previsto, corte onde a ação termina — a tabela é alvo, não algema.
4. Assistir a cena inteira 1× conferindo a régua: ~31,5s total (sem a cartela).
5. **Download** da cena → escolher **1080p (upscaled)** → salvar EXATAMENTE como:
   `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\site\LP_v4\producao\flow-scene.mp4`

## 7. Se um clipe sair ruim (sintoma → correção)

| Sintoma | Correção |
|---|---|
| Texto da UI derrete/borra no meio | Re-roll (gerar de novo, 20 cr). Persistiu 2×? Trocar modelo para **Quality** (100 cr) só nesse clipe |
| Veo inventou janela/botão/janela nova | Re-roll; se insistir, aparar o trecho inventado no Scenebuilder (costuma ficar no miolo) |
| Ação acontece rápido demais / devagar | Aparar diferente (o quadro-âncora garante começo e fim certos) |
| Câmera mexeu / deu zoom | Re-roll — o prompt já proíbe; ocasionalmente o Veo desobedece |
| Cursor teleporta ou some | Aceitável se a ação ficou clara; senão re-roll |
| Upload da imagem recusado | Tentar de novo (falso positivo do filtro); conferir se o PNG é o 1920×1080 |

**Plano B (custo zero, fidelidade 100%):** se o resultado do Veo não convencer, as mesmas 14
capturas viram o vídeo por Ken Burns (foto parada + movimento suave) — sem IA. É o fallback
canônico; o roteiro original (piloto Playwright sobre o contrato) continua valendo como
produção "de verdade" futura. Não gastar mais de ~400 créditos teimando.

## 8. Finalização automática — 1 comando (cartela + legendas + encode + teaser)

O script `producao\gerar_video_final.ps1` faz sozinho: gera a cartela de abertura, cola na
frente da cena do Flow, queima as 7 legendas (IBM Plex, faixa translúcida, ≥36px — regra do
`02-DS` §8), remove o áudio e exporta **todos** os arquivos finais nos pesos-alvo do
`03-SPEC` §5, inclusive o teaser de ~10s do Topo (cortado do mesmo vídeo, sem legendas) e os
posters.

1. Instalar o ffmpeg uma única vez (PowerShell): `winget install Gyan.FFmpeg` (fechar e
   reabrir o terminal depois).
2. Conferir que `producao\flow-scene.mp4` existe (§6, passo 5).
3. Rodar (da raiz do projeto):

```
powershell -ExecutionPolicy Bypass -File docs\site\LP_v4\producao\gerar_video_final.ps1
```

Saídas em `docs\site\LP_v4\producao\`:
`flownc-demo.mp4` (site, ≤8MB, sem áudio, faststart) · `flownc-demo.webm` ·
`hero-demo-loop.mp4` (teaser 720p ≤1,5MB) · `flownc-demo-poster.jpg` + `hero-demo-poster.jpg`
· `video-demo-master.mp4` (master 1080p com legendas, para arquivo).
Textos/tempos das legendas são editáveis em `producao\legendas\*.txt` e no topo do script.
A colocação no site (embed, `preload`, posters) segue a ficha 🎬 VIDEO-01 do `03-SPEC` §5 —
etapa separada, com aprovação do Mestre.

## 9. Checklist de aceite (antes de mostrar ao Mestre)

- [ ] Nenhum quadro com aviso âmbar/"25 avisos" (Passo 0 feito e conferido).
- [ ] 7 clipes gerados no MESMO projeto do Flow; cena aparada ≈31,5s; total com cartela ≈34s.
- [ ] Em cada clipe: texto da UI legível, câmera parada, nada inventado pelo Veo.
- [ ] Contadores reais visíveis: "30 selecionados", rodapé 30·30·30·0, modal 30/30/0.
- [ ] Legendas: 1 linha, ≥36px, mínimo 2s cada (o script já cumpre).
- [ ] `flownc-demo.mp4` ≤8MB · `hero-demo-loop.mp4` ≤1,5MB · ambos sem faixa de áudio.
- [ ] Vídeo termina no eco do H1: "30 programas corrigidos. De uma vez."

## Fontes (documentação consultada)

- Criar vídeos no Flow (modos, frames, ingredientes): https://support.google.com/labs/answer/16353334
- Editar e montar cenas (Scenebuilder, Extend, aparar, download): https://support.google.com/labs/answer/16935718
- Visão geral e dicas oficiais: https://labs.google/flow/about · https://blog.google/innovation-and-ai/products/flow-video-tips/
- Créditos e planos (Veo Fast ≈20 cr, Quality ≈100 cr, 1080p grátis no download; AI Pro = 1.000 cr/mês):
  https://diyai.io/ai-tools/video-generation/google-veo-pricing/ · https://www.mindstudio.ai/blog/google-flow-pricing-credits-tiers-explained
