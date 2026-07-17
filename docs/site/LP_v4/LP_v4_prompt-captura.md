# LP_v4_prompt-captura — Prompt pronto para o agente que vai produzir o VIDEO-01

Data: 2026-07-17 · Uso: colar o bloco abaixo numa sessão nova do agente. O prompt é
autossuficiente (fontes, regras, armadilhas e aceite).

---

Produza o VIDEO-01 da página de vendas LP v4 do FlowNC — capturar as 7 cenas do roteiro aprovado.

**FONTE ÚNICA DO ROTEIRO (ler por inteiro antes de qualquer coisa):**
`docs/site/LP_v4/LP_v4_roteiro-video.md` — roteiro OFICIAL aprovado pelo Mestre: 7 cenas, 41s,
com tempos, composição de câmera/zoom, legendas literais e os cliques exatos de cada cena.
Siga-o literalmente; não invente cena, texto, ordem nem duração.

**LER TAMBÉM (somente isto, nada além):**
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — a UI real que será dirigida (os ids/botões
  citados no roteiro existem nele; em divergência, o contrato vence).
- `tools/build_demo_anim.py` — técnica já validada de piloto automático (compila o contrato e
  injeta auto-player JS + cursor simulado). Reaproveite a técnica.
- `LESSONS.md`, entradas de 2026-07-15 — armadilhas conhecidas do piloto automático: (1) zerar
  TODO estado global entre voltas (flag `executed` etc.); (2) fast-path `_selOnly` não limpa a
  lista (zerar `window.FlowNC._progJson` no reset); (3) seletor fantasma clica botão escondido —
  dirigir o fluxo real de UI e conferir ids contra o HTML; (4) `prefers-reduced-motion` congela
  cursor/modais em captura automatizada — isentar explicitamente os elementos simulados na
  regra `@media (prefers-reduced-motion: reduce)`.

**REGRAS DO PROJETO (invioláveis):**
1. NUNCA editar manualmente o contrato `01-PAINEL-CONTRATO-VISUAL.html` nem
   `docs/site/v3/demo-anim.html` (esta última está fora de uso — não mexer, não reaproveitar o
   arquivo em si). Toda animação nasce de script de build próprio gerando uma saída NOVA.
2. A demo antiga semeia 8 programas; este vídeo exige **30** (`O2500.cnc` … `O2529.cnc`, todos
   contendo `G54`). Amplie a fixture no SEU script/saída nova.
3. Números na tela devem ser REAIS, derivados do fluxo: contador "(30)" no importar, rodapé
   "30 programas na área · 30 com edição · 30 alterações planejadas · 0 avisos". Nada desenhado
   por cima.
4. Branch `preview-melhorias`. Commit só ao final, sem push.
5. Ao final de cada etapa, reportar em 2–3 linhas e aguardar "pode seguir" do Mestre.

**O QUE PRODUZIR:**
1. Script gerador (ex.: `tools/build_lp4_video.py`, derivado do build existente) que compila o
   contrato para `docs/site/LP_v4/video/lp4-video.html` com o piloto automático seguindo os
   cliques e tempos do roteiro (cenas 2–7; a cena 1 é cartela tipográfica no próprio HTML,
   tokens do DS `docs/marketing/02-DS-PAGINA.md`).
2. Captura em 1920×1080, ≥30fps (Playwright já instalado no venv `flownc/.venv`, ou gravação da
   janela do navegador) → `lp4-video.mp4` (H.264, ≤8MB) + `lp4-video.webm`, 41s.
3. Teaser ~10s cortado do MESMO vídeo conforme a tabela "TEASER do Topo" do roteiro
   (digitação → chips brotando → relatório → ✓; loop com crossfade de 300ms; sem cartelas nem
   legendas) → `lp4-teaser.mp4` (≤1,5MB) + `.webm`.
4. Salvar tudo em `docs/site/LP_v4/video/` e atualizar o status do VIDEO-01 no §5 de
   `docs/marketing/03-SPEC-IMAGENS.md` (A PRODUZIR → PRODUZIDO, com os caminhos).

**ACEITE (conferir tudo antes de entregar):**
- [ ] 7 cenas na ordem e nos tempos do roteiro (tolerância ±1s por cena; total 39–43s).
- [ ] Legendas com os textos LITERAIS do roteiro: barra inferior, faixa `rgba(10,14,26,.82)`,
      IBM Plex Sans SemiBold ≥36px @1080p, 1 linha, ≥2s cada, contraste ≥4.5:1.
- [ ] Plano 100% aberto na cena 2 E na cena 7; zoom guiado só no miolo (cenas 3–6).
- [ ] Cursor sempre visível, halo ~300ms antes de cada clique, movimento suavizado (sem
      teleporte).
- [ ] Cena 4: as 30 linhas com chip laranja visíveis no scroll; cena 7: 30 badges "✓ Aplicado".
- [ ] Pausas de leitura respeitadas: modal de confirmação 2s; relatório 2,5s.
- [ ] 1 loop completo roda sem `console.warn` de seletor fantasma.
- [ ] Vídeo mudo (sem trilha), tema claro do app.

**ENTREGAR:** caminhos absolutos dos arquivos gerados (em bloco de código) + relatório curto do
que divergiu do roteiro (se algo divergiu, justificar contra o contrato).
