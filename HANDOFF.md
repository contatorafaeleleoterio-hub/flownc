# Handoff — FlowNC — 05/07/2026 (sessão site v2 + capturas reais)

Status: **P2 site v2 em execução (S1–S3 prontas) · Capturas reais prontas em staging**

Feito nesta sessão:
- **PLANO-02 site v2:** S1 (esqueleto `site/v2/` + tokens DS + IBM Plex local + a11y), S2 (copy aprovada: H1 novo "A máquina de meio milhão de reais espera. O bloco de notas manda.", microcopy única sob CTAs, oficina→fábrica, ROI hora-máquina no topo), S3 (header + hero verificados no Chrome, console limpo).
- **Capturas reais do app** (sem IA, tema claro): HERO-01 + SOL-01/02/03/04 em `site/v2/assets/img/_capturas/` (WebP q82 @2x/@1x). Scripts: `flownc/tests/capture_marketing_shots.py` + `convert_marketing_shots.py`. Rodar com `QTWEBENGINE_CHROMIUM_FLAGS=--disable-gpu` (senão grab() sai em branco).
- **Correção geral "dark mode":** app é TEMA CLARO (dark = roadmap); corrigido em 01/02/03/04/06/07, SESSION-HANDOFF, banco de copy (2 headlines 🔒) e site v1 (`index.html`: alt + comparativo "Interface moderna (2026)").
- Pipeline de agentes Gemini/Nano Banana documentado em `docs/marketing/07-PIPELINE-AGENTES-IMAGENS-GEMINI.md`.

Onde parou: capturas aguardando aprovação do Mestre (abrir `site\v2\assets\img\_capturas`) para promover ao v2.
Próximo passo: (1) Mestre aprova capturas → promover (substituir as antigas em `site/v2/assets/img/`) e atualizar hero do v2; (2) gravar HERO-01b (loop 4–6s, harness + ffmpeg — ffmpeg já instalado); (3) S4 do PLANO-02 (Dores/Solução/ROI/Prova).
Blockers: PROVA-04 (foto real do Mestre no chão de fábrica) — só o Mestre.
Decisão fixa: **site v1 NÃO será apagado na S8** — preservar (ex.: `site/v1/`).
Arquivos tocados: site/v2/*, docs/marketing/*, site/index.html, flownc/tests/capture_*, screenshots/_marketing/.
Retomar com: "continuar"
