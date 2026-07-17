# LP_v4_prompt-captura — Prompt pronto: capturar as telas de cada cena do VIDEO-01

Data: 2026-07-17 (v2 — só CAPTURAS, sem produzir vídeo) · Uso: colar o bloco abaixo numa sessão
nova do agente. O prompt é autossuficiente (fontes, regras, nomes de arquivo e aceite).

---

Execute o fluxo do roteiro aprovado da LP v4 do FlowNC e salve UMA CAPTURA DE TELA de cada
momento-chave, nomeada e organizada. **Não é para produzir vídeo** — só as capturas.

**FONTE ÚNICA DO ROTEIRO (ler por inteiro antes de qualquer coisa):**
`docs/site/LP_v4/LP_v4_roteiro-video.md` — roteiro OFICIAL aprovado: 7 cenas com composição,
zoom e os cliques exatos. As capturas devem reproduzir esses momentos literalmente.

**LER TAMBÉM (somente isto, nada além):**
- `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — a UI real a dirigir (ids/botões citados no
  roteiro; em divergência, o contrato vence).
- `tools/capturar_contrato.py` e `tools/build_demo_anim.py` — precedentes prontos: piloto que
  dirige o contrato + captura via Playwright (já instalado no venv `flownc/.venv`).
- `LESSONS.md`, entradas de 2026-07-15 — armadilhas: zerar estado global entre execuções;
  fast-path `_selOnly` não limpa lista (zerar `window.FlowNC._progJson`); seletor fantasma
  (conferir ids contra o HTML); `prefers-reduced-motion` congela elementos simulados na captura.

**REGRAS (invioláveis):**
1. NUNCA editar manualmente `01-PAINEL-CONTRATO-VISUAL.html` nem `docs/site/v3/demo-anim.html`
   (fora de uso — não mexer). Dirigir o contrato via script próprio/Playwright.
2. Fixture de **30 programas**: `O2500.cnc` … `O2529.cnc`, todos contendo `G54` (a semente
   antiga tem 8 — ampliar no SEU script, não nos arquivos existentes).
3. Números na tela devem ser REAIS e conferíveis nas capturas: contador "(30)" no importar,
   rodapé "30 programas na área · 30 com edição · 30 alterações planejadas · 0 avisos".
4. Resolução 1920×1080, tema claro do app, cursor simulado visível apontando o elemento da
   ação (como manda o `03-SPEC-IMAGENS.md` §2.3). Formato PNG.
5. Branch `preview-melhorias`. Commit só ao final, sem push.
6. Ao final, reportar em 2–3 linhas e aguardar "pode seguir" do Mestre.

**ONDE SALVAR:** `docs/site/LP_v4/capturas/` (criar a pasta).

**AS 13 CAPTURAS (nome exato do arquivo → o que a tela mostra):**

| Arquivo | Momento (cena do roteiro) |
|---|---|
| `cena2-plano-aberto-estado-vazio.png` | C2 — painel 100% aberto, tela "Edições em Lote" vazia (`#empty-state`) |
| `cena3a-painel-importar-30-listados.png` | C3 — gaveta lateral aberta (`#side-panel`), pasta `C:\CNC\FUROS\` com os 30 arquivos listados |
| `cena3b-botao-adicionar-30.png` | C3 — zoom no botão "Adicionar à área de trabalho (30)" com os 30 marcados |
| `cena3c-lista-30-sem-edicao.png` | C3 — Explorer com as 30 linhas (`O2500.cnc`…`O2529.cnc`), ainda sem chips |
| `cena4a-compositor-g54-g55.png` | C4 — aba Substituir ativa, campo De=`G54`, Para=`G55`, 30 linhas selecionadas |
| `cena4b-chips-aplicados-topo.png` | C4 — chips laranja `Substituir: G54 → G55` nas linhas visíveis; rodapé 30·30 |
| `cena4c-chips-aplicados-fim-lista.png` | C4 — fim do scroll: últimas linhas (…`O2529.cnc`) também com chip (prova das 30) |
| `cena5a-gaveta-conferencia-O2500.png` | C5 — gaveta inline expandida em `O2500.cnc` mostrando a alteração planejada + botões ✎/✕ |
| `cena5b-rodape-resumo-30.png` | C5 — zoom no rodapé `#resumo-bar`: 30 · 30 · 30 · 0 avisos |
| `cena6a-modal-confirmacao.png` | C6 — `#modal-confirm` aberto ("Confirmar e executar" visível) |
| `cena6b-modal-progresso.png` | C6 — `#modal-progress` com a barra preenchendo |
| `cena6c-relatorio-execucao.png` | C6 — `#modal-report` "Relatório de execução" com checks verdes por arquivo |
| `cena7-plano-aberto-30-aplicados.png` | C7 — painel 100% aberto, as 30 linhas com badge verde "✓ Aplicado" |

(A cena 1 do roteiro é cartela tipográfica, não é tela do app — não tem captura.)

**ACEITE (conferir antes de entregar):**
- [ ] 13 arquivos, nomes EXATOS da tabela, em `docs/site/LP_v4/capturas/`.
- [ ] Todas em 1920×1080, tema claro, sem janela cortada.
- [ ] Contadores reais legíveis: "(30)" na 3b; rodapé 30·30·30·0 na 4b/5b; 30 chips (4c) e 30 ✓ (7).
- [ ] Cursor simulado visível apontando a ação em cada captura de clique (3b, 4a, 6a).
- [ ] Nenhuma captura com estado sujo de execução anterior (avisos, chips extras, ✓ antes da 6c).

**ENTREGAR:** os caminhos absolutos da pasta e dos 13 arquivos (em bloco de código) + relatório
curto do que divergiu do roteiro (se algo divergiu, justificar contra o contrato).
