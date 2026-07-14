# Plano — Animação-demo do FlowNC para a página de vendas

## Context (por que este trabalho existe)

A página de vendas (`site/v3/d.html`) tem um botão **"Ver a demo"** que abre um modal com um `<iframe>` apontando para `site/v3/demo-anim.html` (`d.html:213`). Essa animação atual **desalinhou do app real**: está em tema escuro, com 6 arquivos fictícios (`O1001–O1006`, pasta `PECAS_LOTE_07`), edições erradas (Substituir T02→T05, Inserir M08, Renomear com **banner vermelho de bloqueio**) e um HUD de player com "modo interativo". Nada disso bate com o roteiro aprovado.

O roteiro oficial (`01-ROTEIRO-DEMO.md`, mesma pasta) é: pasta `C:\CNC\FUROS\` com **8 programas** (`O2500–O2507`), **3 alterações** (Substituir `T1→T2`, Substituir `G54→G55`, Remover `M9`), e **2 avisos âmbar** "M9 não encontrado" em `O2501`/`O2502` (âmbar = atenção, **não trava**), terminando na barreira de execução + gravação atômica.

**Descoberta que define a abordagem:** o contrato visual real `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` (4715 linhas) **já roda sozinho no navegador** — tem `DEMO_STATE` (linha 2050), `seedDemo()` (linha 3388) e um `window.FlowNC.render(state)` (linha 2085) que cai em "comportamento demo local" quando não há a ponte Python (linhas 2026, 2203–2217, 4375). Ou seja: dá pra construir a animação **em cima da tela de verdade**, com um piloto automático clicando os passos — em vez de recriar um sósia (que foi o que desalinhou). Isso torna a animação idêntica ao app por construção e elimina o risco de "desalinhar" de novo.

**Resultado pretendido:** uma animação HTML autônoma, em loop, autoplay mudo, fiel ao contrato e ao roteiro, embutida no modal "Ver a demo" da página de vendas — mais um conjunto de imagens (capturas do contrato real) que servem de referência de fidelidade e de material para marketing/spec.

**Decisões já tomadas com o Mestre:** (1) formato = **animação HTML no navegador** (sem arquivo de vídeo); (2) fidelidade = **usar o app real como base** (piloto automático sobre o contrato); (3) foco = página de vendas primeiro, versão marketing fica como fase final opcional.

---

## Abordagem recomendada

A animação **não é reescrita à mão**. Ela é gerada a partir do contrato real por um pequeno script de build, e um "piloto automático" (auto-player) executa os 7 passos do roteiro sobre a própria tela:

- **Base = cópia do contrato real.** Um build (`tools/build_demo_anim.py`) copia o `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` atual para `site/v3/demo-anim.html` e **injeta ao final** (a) as fixtures do cenário e (b) o auto-player. O contrato canônico **nunca é editado** (é arquivo protegido). Re-sincronizar depois de qualquer mudança no contrato = rodar o build de novo (1 comando).
- **Fixtures do roteiro.** Um `DEMO_STATE` sob medida com os 8 programas `O2500–O2507`, pasta `C:\CNC\FUROS\`, e `O2501`/`O2502` **sem `M9`** (é onde nascem os 2 avisos âmbar). Reusa o formato de estado que o `render()` já entende (`programs[].chips[]`, `summary`, `selectedProgramIds`).
- **Piloto automático.** Um driver que dispara **cliques/digitação reais** nos seletores que o próprio roteiro já documentou (`#chk-all`, `#t-sub`, `#sub-from`, `#sub-to`, `#btn-add`, `#t-rem`, `#rem-code`, `#btn-exec`, `#modal-confirm`…), avançando por uma timeline. Onde o passo depende de recurso nativo (o seletor de pasta do Windows), o driver **injeta o estado via `window.FlowNC.render()`** em vez de abrir diálogo — resultado visual idêntico, sem depender da ponte. Cursor simulado + legendas curtas reaproveitam os padrões que já existem na `demo-anim.html` atual (`moveCursorTo`, `clickCursor`, `typeText`, o SVG do cursor e o ripple — `demo-anim.html:585-616` e `:1104-1138`).
- **Modo página:** autoplay, mudo, loop, **sem HUD** e sem "modo interativo" (o briefing pede entrar direto na ação). O HUD/scrubber some no build do site.
- **Coleta de imagens = subproduto do mesmo driver.** As mesmas funções de passo do auto-player são reaproveitadas por um script Playwright (`tools/capturar_contrato.py`) que carrega o contrato, pausa em cada estado-chave do roteiro e salva um PNG. Essas capturas viram a **referência de QA** (app ↔ animação) e o banco de stills.

### Ordem de execução (fonte única de acompanhamento)

Formato: `N. Título — descrição — **Modelo**`. Concluídas ficam ~~riscadas~~; a numeração não muda.

1. **Fixtures do cenário** — montar o `DEMO_STATE` do roteiro (8 programas `O2500–O2507`, `C:\CNC\FUROS\`, `O2501`/`O2502` sem `M9`, chips por passo) reusando o formato de `render()`. — **Modelo pequeno**
2. **Build da base** — `tools/build_demo_anim.py`: copia o contrato canônico → `site/v3/demo-anim.html` e injeta fixtures + placeholder do auto-player; contrato original intocado. — **Modelo intermediário**
3. **Piloto automático (miolo)** — timeline dos 7 passos do roteiro disparando cliques/digitação reais nos seletores documentados; passo de importação via `render()` (stub do diálogo nativo). — **Modelo avançado**
4. **Cursor + legendas** — portar o cursor SVG, o ripple de clique, `moveCursorTo`/`clickCursor`/`typeText` da demo-anim atual e as legendas curtas dos pontos "→" do roteiro (ex.: "O FlowNC lê cada arquivo: onde o código não existe, ele avisa"). — **Modelo intermediário**
5. **Modo página de vendas** — autoplay mudo + loop contínuo; remover HUD/scrubber/modo interativo; ~3 s de pausa no Passo 5 (2 avisos âmbar) e no relatório final. — **Modelo intermediário**
6. **Integração no d.html** — confirmar o `<iframe data-demo-src="demo-anim.html">` (`d.html:213`) e o abridor `assets/js/demo.js`; ajustar proporção/altura do frame se preciso. Espelhar em `site/index.html`/`mobile.html` se a demo também entra lá. — **Modelo pequeno**
7. **Script de captura de imagens** — `tools/capturar_contrato.py` (Playwright/Chromium headless) reusa as funções de passo; salva PNGs de ~10 estados-chave em `docs/marketing/recurso_visuais/roteiro_videos/capturas-contrato/`. — **Modelo intermediário**
8. **QA de fidelidade** — comparar animação ↔ capturas do contrato nas áreas do roteiro (cores: laranja=ação/Substituir, vermelho=Remover, **âmbar=aviso**; ícone ⚠+texto; rodapé "8 · 8 · 19 · 2 avisos"; Executar habilitado apesar dos avisos). Corrigir divergências. — **Modelo avançado**
9. **(Opcional) Versão marketing** — build alternativo com 3–4 s de abertura (logo + gancho) e fecho (marca + CTA "baixe o beta grátis"), mesmo miolo. Só se o Mestre pedir. — **Modelo intermediário**
10. **Registro** — atualizar `HANDOFF.md`, anotar em `docs/_canonico/02-CONTEXTO-FLOWNC.md` que a demo do site é gerada do contrato via build (não editar `demo-anim.html` à mão), e memória `MEMORY.md` se mudar o estado macro. — **Modelo pequeno**

---

## Arquivos-chave

- **Fonte de verdade do fluxo:** `docs/marketing/recurso_visuais/roteiro_videos/01-ROTEIRO-DEMO.md` (7 passos + seletores) e `00-BRIEFING-VIDEO.md` (ritmo, mudo, loop).
- **Base visual (não editar):** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` — reusar `window.FlowNC.render(state)` (:2085), `DEMO_STATE` (:2050), `seedDemo()` (:3388), fallback sem ponte (:2203-2217).
- **Saída da animação:** `site/v3/demo-anim.html` (gerado pelo build — substitui o atual desalinhado).
- **Integração:** `site/v3/d.html` (iframe :213) + `site/v3/assets/js/demo.js` (abre/fecha o modal).
- **Reaproveitar do atual:** `site/v3/demo-anim.html` — cursor SVG + ripple (:585-616), `moveCursorTo`/`clickCursor`/`typeText` (:1104-1138), motor de timeline (:1141-1237). Manter a lógica de player, trocar o alvo: em vez do sósia, dirigir o contrato real.
- **Novos utilitários:** `tools/build_demo_anim.py` (gera a demo do contrato) e `tools/capturar_contrato.py` (captura as imagens).
- **Capturas:** `docs/marketing/recurso_visuais/roteiro_videos/capturas-contrato/` (novo).

## Riscos e cuidados

- **Sincronia com o contrato:** a demo é uma cópia gerada. Toda mudança no contrato exige re-rodar o build (documentar isso no passo 10). O auto-player fica em bloco injetado separado, para não conflitar com o markup do contrato.
- **Passo de importar pasta:** o diálogo nativo do Windows não roda no navegador — é stub via `render()`. Garantir que o painel "Importar" (`#imp-list`, `#imp-selvis`, `#imp-add`) apareça com os 8 programas mesmo sem ponte.
- **Só âmbar, sem vermelho:** o roteiro usa exclusivamente o aviso âmbar (`.aviso.warn`) e mantém **Executar habilitado**. Não reintroduzir o banner vermelho de bloqueio da versão atual.
- **Playwright pode não estar instalado** no venv — o passo 7 inclui instalar (`pip install playwright` + `playwright install chromium`). Alternativa sem dependência: `chrome --headless --screenshot`.

## Verificação (como testar de ponta a ponta)

1. **Build:** rodar `flownc/.venv/Scripts/python.exe tools/build_demo_anim.py` e confirmar que `site/v3/demo-anim.html` foi regenerado a partir do contrato atual, com o contrato canônico inalterado (`git status` limpo em `docs/_canonico/`).
2. **Animação isolada:** abrir `site/v3/demo-anim.html` no navegador → deve autoplay, mudo, e percorrer os 7 passos em loop: 8 programas importados → 2 substituições → remoção do M9 com **2 avisos âmbar** e rodapé "8 · 8 · 19 · 2 avisos" → barreira → progresso → relatório → ✓ Aplicado → reinicia.
3. **Na página:** abrir `site/v3/d.html`, clicar "Ver a demo", confirmar que o modal carrega a animação nova no iframe e roda em loop sem controles.
4. **Fidelidade:** rodar `tools/capturar_contrato.py`, comparar os PNGs de `capturas-contrato/` com os mesmos momentos da animação — layout, cores (laranja/vermelho/âmbar), ícones ⚠+texto e contadores devem bater. Divergência = defeito a corrigir (fidelidade é inegociável, CLAUDE.md).
5. **Regressão do site:** se houver suíte, `ruff`/build do site; senão, checagem visual manual de `d.html` desktop e mobile.
