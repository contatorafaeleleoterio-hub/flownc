/* ============================================================================
 * VIDEO-01 — Motor de animação autônoma do FlowNC (7 cenas, ~34s)
 * Dirige a UI REAL do contrato (01-PAINEL-CONTRATO-VISUAL.html) por piloto
 * automático: mesmo cursor/legendas/cartelas ficam desenhados na própria página,
 * então uma gravação de tela já sai com tudo embutido (nada a queimar depois).
 *
 * Dois modos (via query string da URL):
 *   (sem parâmetro) → LOOP infinito + botões Pausar/Recomeçar (preview no site)
 *   ?record=1       → passa UMA vez, sem botões nem selo, e ao terminar marca
 *                     window.__DEMO_DONE__ = true (o gravador espera por isso)
 *
 * Fidelidade (diretrizes): câmera 100% parada, sem zoom/pan, UI intocada,
 * cursor com aceleração natural, textos sempre legíveis.
 * ========================================================================== */
(function () {
  'use strict';

  const REC = new URLSearchParams(location.search).get('record') === '1';
  const SPEED = 0.6; // multiplicador global de ritmo (<1 acelera). Ajuste fino
  // 2026-07-19: 0.5 -> 0.6 (Mestre: "levemente rapido") — ritmo natural manda,
  // sem teto de duracao; cartelas usam holdReal (tempo real, fora do SPEED).

  const BLUE = '#2E6BE6';
  const ORANGE = '#E85D04';
  const DARK = '#0A0E1A';

  // Logo OFICIAL (data-URI injetada pelo build.py a partir de docs/logo/).
  // Proibido recriar a wordmark em HTML/CSS/tipografia — manual da marca (DS §8.2).
  const LOGO = window.__FLOWNC_LOGO__ || '';
  if (!LOGO) console.warn('[demo] logo oficial ausente — rode build.py para injetar.');

  // ---- Estilos injetados (cursor, legendas, cartela, halo, caret) -----------
  const style = document.createElement('style');
  style.textContent = `
    /* IMPORTANTE: #sim-cursor só é POSICIONADO (transform: translate). Qualquer
       animação de escala vai no #sim-arrow — senão a keyframe sobrescreve o
       translate e o cursor "teleporta" para o canto durante o clique. */
    #sim-cursor{position:absolute;top:0;left:0;width:26px;height:26px;z-index:100000;
      pointer-events:none;}
    #sim-cursor.hidden{opacity:0;}
    #sim-arrow{position:absolute;inset:0;filter:drop-shadow(0 2px 6px rgba(0,0,0,.5));}

    /* Halo permanente pulsante: mostra o foco mesmo em tela pequena (DS §8.2) */
    #sim-halo{position:absolute;left:-14px;top:-14px;width:46px;height:46px;border-radius:50%;
      background:rgba(46,107,230,.18);border:2px solid rgba(46,107,230,.55);pointer-events:none;
      animation:haloPulse 1.6s ease-in-out infinite;}
    @keyframes haloPulse{0%,100%{transform:scale(.86);opacity:.55}50%{transform:scale(1.12);opacity:.95}}

    /* Burst do clique: anel laranja 40 -> 80px */
    .click-ripple{position:absolute;width:40px;height:40px;border-radius:50%;
      border:3px solid ${ORANGE};top:-7px;left:-7px;opacity:0;pointer-events:none;}
    @keyframes rippleAnim{0%{transform:scale(1);opacity:1}100%{transform:scale(2);opacity:0}}
    @keyframes clickPulse{0%{transform:scale(1)}50%{transform:scale(.75)}100%{transform:scale(1)}}
    #sim-cursor.clicking .click-ripple{animation:rippleAnim .5s cubic-bezier(.4,0,.2,1)}
    #sim-cursor.clicking #sim-arrow{animation:clickPulse .3s cubic-bezier(.34,1.56,.64,1)}

    /* Flash curto de preenchimento no alvo clicado */
    .target-flash{animation:targetFlash .34s ease-out;}
    @keyframes targetFlash{
      0%{box-shadow:0 0 0 0 rgba(232,93,4,.6), inset 0 0 0 999px rgba(232,93,4,.20);}
      100%{box-shadow:0 0 0 16px rgba(232,93,4,0), inset 0 0 0 999px rgba(232,93,4,0);}}

    #sim-caret{position:absolute;width:2px;height:18px;background:${BLUE};pointer-events:none;
      z-index:100001;animation:caretBlink 1s step-end infinite;}
    #sim-caret.hidden{display:none;}
    @keyframes caretBlink{0%,100%{opacity:1}50%{opacity:0}}

    .target-halo{outline:2.5px solid ${BLUE}!important;outline-offset:3px!important;
      box-shadow:0 0 14px rgba(46,107,230,.45)!important;
      transition:outline .15s ease,box-shadow .15s ease!important;}

    #demo-sub{position:fixed;bottom:36px;left:50%;transform:translateX(-50%) translateY(6px);
      background:rgba(10,14,26,.86);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
      border:1px solid rgba(255,255,255,.12);color:#F8FAFC;padding:14px 30px;border-radius:9999px;
      font-family:'IBM Plex Sans',var(--sans,sans-serif);font-size:36px;font-weight:600;line-height:1.3;
      box-shadow:0 12px 30px -6px rgba(0,0,0,.45);z-index:99999;text-align:center;opacity:0;
      transition:opacity .3s ease,transform .3s ease;max-width:88%;display:flex;align-items:center;gap:18px;}
    #demo-sub.show{opacity:1;transform:translateX(-50%) translateY(0);}
    #demo-sub .pill{font-size:16px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;
      color:${BLUE};background:rgba(46,107,230,.15);padding:6px 14px;border-radius:12px;flex:none;}
    /* Códigos G/M/T/S em Mono destacado — mostra O QUE muda sem competir com a frase */
    #demo-sub .code{font-family:'IBM Plex Mono',ui-monospace,monospace;font-weight:600;
      color:#FFB784;font-size:.94em;}

    #demo-card{position:fixed;inset:0;background:${DARK};z-index:100002;display:flex;flex-direction:column;
      align-items:center;justify-content:center;gap:18px;opacity:0;pointer-events:none;transition:opacity .55s ease;}
    #demo-card.show{opacity:1;}
    /* Logo oficial: arte de docs/logo/ (nunca redesenhada). Respiro >= altura da
       letra (~40px com 320px de largura) e largura muito acima do minimo 110px. */
    #demo-card .logo{width:320px;height:auto;display:block;margin:26px 0;}
    #demo-card .kicker{font-family:'IBM Plex Sans',var(--sans,sans-serif);font-size:18px;
      font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:${BLUE};}
    #demo-card .l1{font-family:'IBM Plex Sans',var(--sans,sans-serif);font-size:40px;font-weight:700;
      color:#F8FAFC;letter-spacing:-.01em;text-align:center;}
    #demo-card .l2{font-family:'IBM Plex Sans',var(--sans,sans-serif);font-size:26px;font-weight:500;
      color:#A9B4C8;text-align:center;}

    /* Barra de carregamento da cartela de abertura: espessura = 1 barra da marca
       de velocidade na escala exibida (~30px na arte 1200x186 -> ~8px @320px).
       Atravessa a tela em 3s REAIS (CSS puro, nao passa pelo SPEED) = duracao da
       cartela — decisao do Mestre 2026-07-19. */
    #demo-card .progress-track{position:absolute;bottom:0;left:0;width:100%;height:8px;
      background:rgba(46,107,230,.12);overflow:hidden;}
    #demo-card .progress-fill{width:100%;height:100%;background:${BLUE};
      transform-origin:left center;transform:scaleX(0);animation:cardLoad 3s linear forwards;}
    @keyframes cardLoad{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}

    .chip-pop{animation:chipPop .28s cubic-bezier(.34,1.4,.64,1) both;}
    @keyframes chipPop{0%{opacity:0;transform:translateY(-4px) scale(.9)}100%{opacity:1;transform:none}}

    #demo-ctl{position:fixed;bottom:16px;left:16px;z-index:99998;display:flex;gap:6px;opacity:.35;
      transition:opacity .2s ease;} #demo-ctl:hover{opacity:1;}
    .demo-btn{background:rgba(10,14,26,.88);border:1px solid rgba(255,255,255,.15);color:#F8FAFC;
      padding:6px 12px;border-radius:6px;font:600 12px/1 'IBM Plex Sans',sans-serif;cursor:pointer;
      display:flex;align-items:center;gap:5px;}
    .demo-btn:hover{border-color:${BLUE};color:${BLUE};}
  `;
  document.head.appendChild(style);

  // ---- Elementos: cursor, caret, legenda, cartela ---------------------------
  const cursorEl = el('div', { id: 'sim-cursor', class: 'hidden' });
  cursorEl.innerHTML = `<div id="sim-halo"></div><div class="click-ripple"></div>
    <div id="sim-arrow"><svg viewBox="0 0 24 24" fill="none" style="width:100%;height:100%">
      <path d="M5.5 3.21V20.8C5.5 21.6 6.45 22.03 7.05 21.5L11.4 17.5H18.5C19.33 17.5 19.8 16.53 19.28 15.93L6.78 2.53C6.22 1.93 5.5 2.33 5.5 3.21Z"
        fill="#F9FAFB" stroke="#080C14" stroke-width="1.8" stroke-linejoin="round"/></svg></div>`;
  document.body.appendChild(cursorEl);
  cursorEl.style.transform = `translate(${innerWidth / 2}px,${innerHeight / 2}px)`;

  const caretEl = el('div', { id: 'sim-caret', class: 'hidden' });
  document.body.appendChild(caretEl);
  const subEl = el('div', { id: 'demo-sub' });
  document.body.appendChild(subEl);
  const cardEl = el('div', { id: 'demo-card' });
  document.body.appendChild(cardEl);

  // Selo + controles só fora do modo gravação
  if (!REC) {
    const badge = el('div', {});
    badge.style.cssText = `position:fixed;bottom:16px;right:16px;background:rgba(10,14,26,.78);
      color:#94A3B8;padding:6px 12px;border-radius:6px;font:600 11px/1 'IBM Plex Sans',sans-serif;
      letter-spacing:.04em;text-transform:uppercase;z-index:99990;pointer-events:none;`;
    badge.textContent = 'Simulação de uso · FlowNC';
    document.body.appendChild(badge);

    const ctl = el('div', { id: 'demo-ctl' });
    ctl.innerHTML = `<button class="demo-btn" id="b-pause" type="button">⏸ Pausar</button>
      <button class="demo-btn" id="b-restart" type="button">↻ Recomeçar</button>`;
    document.body.appendChild(ctl);
    ctl.querySelector('#b-pause').onclick = () => {
      isPaused = !isPaused;
      ctl.querySelector('#b-pause').textContent = isPaused ? '▶ Continuar' : '⏸ Pausar';
    };
    ctl.querySelector('#b-restart').onclick = () => { isRestarting = true; isPaused = false; };
  }

  function el(tag, attrs) {
    const e = document.createElement(tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }

  // ---- Controle de fluxo (pausa/reinício) -----------------------------------
  let isPaused = false;
  let isRestarting = false;

  function wait(ms) {
    return new Promise(res => {
      const total = ms * SPEED; let acc = 0;
      const t = setInterval(() => {
        if (isRestarting) { clearInterval(t); res(); return; }
        if (!isPaused) { acc += 40; if (acc >= total) { clearInterval(t); res(); } }
      }, 40);
    });
  }

  // Pausa em segundos REAIS (não encolhe quando SPEED acelera) — usada nas
  // cartelas, que precisam de tempo de leitura fixo qualquer que seja o ritmo.
  const holdReal = ms => wait(ms / SPEED);

  const easeInOut = t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

  // Envolve códigos CNC (G54, T1, M06, S2200…) em Mono destacado — regra do DS §8.2
  function codeify(t) {
    return t.replace(/\b([GMST]\d{1,4})\b/g, '<code class="code">$1</code>');
  }

  function sub(text, step) {
    const body = `<span>${codeify(text)}</span>`;
    subEl.innerHTML = step ? `<span class="pill">Passo ${step} de 3</span>${body}` : body;
    subEl.classList.add('show');
  }
  function hideSub() { subEl.classList.remove('show'); }

  function showCard(html) { cardEl.innerHTML = html; cardEl.classList.add('show'); }
  function hideCard() { cardEl.classList.remove('show'); }

  async function moveTo(sel, ox = 10, oy = 10, dur = 700) {
    const t = typeof sel === 'string' ? document.querySelector(sel) : sel;
    if (!t) { console.warn('[demo] alvo não encontrado:', sel); return; }
    const r = t.getBoundingClientRect();
    const tx = r.left + ox, ty = r.top + oy;
    const m = cursorEl.style.transform.match(/translate\(([-\d.]+)px,\s*([-\d.]+)px\)/);
    let cx = innerWidth / 2, cy = innerHeight / 2;
    if (m) { cx = parseFloat(m[1]); cy = parseFloat(m[2]); }
    cursorEl.classList.remove('hidden');
    const t0 = performance.now(), D = dur * SPEED;
    return new Promise(res => {
      const step = now => {
        if (isRestarting) return res();
        if (isPaused) return requestAnimationFrame(step);
        const p = Math.min((now - t0) / D, 1), e = easeInOut(p);
        cursorEl.style.transform = `translate(${cx + (tx - cx) * e}px,${cy + (ty - cy) * e}px)`;
        if (p < 1) requestAnimationFrame(step);
        else { cursorEl.style.transform = `translate(${tx}px,${ty}px)`; res(); }
      };
      requestAnimationFrame(step);
    });
  }

  async function click(sel, ox = 10, oy = 10, pauseAfter = 380) {
    if (isRestarting) return false;
    const t = typeof sel === 'string' ? document.querySelector(sel) : sel;
    if (!t) { console.warn('[demo] clique — seletor ausente:', sel); return false; }
    await moveTo(t, ox, oy);
    if (isRestarting) return false;
    t.classList.add('target-halo');
    await wait(260);
    cursorEl.classList.add('clicking');
    t.classList.add('target-flash');                    // flash de preenchimento no alvo
    await wait(300);
    cursorEl.classList.remove('clicking');
    t.click();
    t.classList.remove('target-halo');
    setTimeout(() => t.classList.remove('target-flash'), 360);
    await wait(pauseAfter);
    return true;
  }

  async function type(sel, text, baseDelay = 85) {
    if (isRestarting) return false;
    const t = document.querySelector(sel);
    if (!t) { console.warn('[demo] digitar — seletor ausente:', sel); return false; }
    await moveTo(t, 12, 12); await wait(180);
    t.focus(); t.value = '';
    const meas = el('span', {});
    meas.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;font:' + getComputedStyle(t).font;
    document.body.appendChild(meas);
    caretEl.classList.remove('hidden');
    for (let i = 0; i < text.length && !isRestarting; i++) {
      t.value += text[i];
      t.dispatchEvent(new Event('input', { bubbles: true }));
      meas.textContent = t.value;
      const r = t.getBoundingClientRect();
      const padL = parseFloat(getComputedStyle(t).paddingLeft) || 8;
      const padT = parseFloat(getComputedStyle(t).paddingTop) || 4;
      caretEl.style.left = (r.left + padL + meas.getBoundingClientRect().width + 1) + 'px';
      caretEl.style.top = (r.top + padT + 2) + 'px';
      caretEl.style.height = Math.max(14, r.height - padT * 2 - 4) + 'px';
      await wait(Math.max(45, baseDelay + (Math.random() * 40 - 20)));
    }
    meas.remove();
    t.dispatchEvent(new Event('change', { bubbles: true }));
    await wait(260); caretEl.classList.add('hidden');
    return true;
  }

  // Localiza o container rolável da lista de programas
  function fileScroller() {
    const fe = document.querySelector('.file-entry');
    if (!fe) return null;
    let n = fe.parentElement;
    while (n && n.scrollHeight <= n.clientHeight + 4) n = n.parentElement;
    return n;
  }
  async function smoothScroll(to, dur = 2500) {
    const c = fileScroller(); if (!c) return;
    const from = c.scrollTop, delta = to - from, t0 = performance.now(), D = dur * SPEED;
    return new Promise(res => {
      const step = now => {
        if (isRestarting) return res();
        if (isPaused) return requestAnimationFrame(step);
        const p = Math.min((now - t0) / D, 1);
        c.scrollTop = from + delta * easeInOut(p);
        if (p < 1) requestAnimationFrame(step); else res();
      };
      requestAnimationFrame(step);
    });
  }

  // Cascata rápida (<1s) do chip MAIS NOVO das linhas indicadas.
  // Cada linha tem sua célula de chips com id "cc-<indice>" (markup do contrato).
  async function cascadeChipsFor(indices) {
    const els = [];
    indices.forEach(i => {
      const cell = document.getElementById('cc-' + i);
      if (!cell) return;
      const cs = cell.querySelectorAll('.chip');
      if (cs.length) els.push(cs[cs.length - 1]);
    });
    els.forEach(c => { c.style.opacity = '0'; });
    for (let k = 0; k < els.length && !isRestarting; k++) {
      els[k].style.opacity = '';
      els[k].classList.add('chip-pop');
      if (k % 2) await wait(24);
    }
  }

  // Marca um subconjunto de linhas em cascata, usando o MESMO toggleSel da UI real
  async function selectSubset(indices) {
    for (let k = 0; k < indices.length && !isRestarting; k++) {
      toggleSel(indices[k]);
      if (k % 2) await wait(26);
    }
    await wait(140);
  }

  // Monta uma alteração direto no estado, com a MESMA regra de conflito do addEdit
  // do contrato (conflict = o código não existe no arquivo) — nada inventado.
  function pushChips(indices, from, to) {
    indices.forEach(i => {
      const f = files[i];
      if (!f) return;
      const conflict = !GC[f.id]?.includes(from);
      f.chips.push({ type: 'sub', from, to, conflict, conflictMsg: `"${from}" não encontrado em ${f.id}` });
    });
  }

  // "Piscar" curto: escurece o painel, monta as alterações e volta
  async function dip(ms, fn) {
    const root = document.getElementById('sc-lote') || document.querySelector('.app') || document.body;
    root.style.transition = `opacity ${ms / 2}ms ease`;
    root.style.opacity = '.55';
    await wait(ms / 2);
    fn();
    root.style.opacity = '1';
    await wait(ms / 2);
    setTimeout(() => { root.style.transition = ''; root.style.opacity = ''; }, ms);
  }

  const ALL30 = Array.from({ length: 30 }, (_, i) => i);
  // Subconjuntos sobrepostos e irregulares (nada uniforme) — 14 + 10 + 12 = 36
  // alterações somadas às 30 do G54 → 66 no rodapé.
  const SUB_T = [0, 1, 3, 4, 6, 7, 8, 11, 13, 16, 18, 21, 25, 28];
  const SUB_S = [2, 3, 5, 8, 9, 12, 17, 20, 24, 29];
  const SUB_M = [0, 4, 5, 7, 10, 14, 15, 19, 22, 23, 26, 27];

  const EMPTY = {
    version: 1, screen: 'lote', folder: null, programs: [],
    edits: [], selectedProgramIds: [], summary: {}, modal: null
  };

  // Override do preview: nomear arquivos como "<id>.cnc" na área de trabalho
  window.addImportedToWorkspace = function () {
    const ids = Object.keys(importSel);
    if (!ids.length) return;
    const src = (rememberedFolder || FOLDER);
    ids.forEach(id => {
      const p = src.programs.find(x => x.id === id);
      files.push({ id, name: id + '.cnc', path: src.path, mod: p.mod, size: p.size, chips: [], sel: false, expanded: null });
    });
    closePanel(); refreshEmpty(); renderFiles(); updateStats();
    toast(ids.length + ' programa(s) adicionado(s)');
  };

  // ========================== AS 7 CENAS =====================================
  async function play() {
    // reset de estado global entre voltas (lição 2026-07-15)
    executed = false; executedAt = ''; hasBlocker = false;
    importSel = {}; files.length = 0;
    if (window.FlowNC) window.FlowNC._progJson = null;
    window.FlowNC.render(EMPTY);
    cursorEl.classList.add('hidden');
    cursorEl.style.transform = `translate(${innerWidth / 2}px,${innerHeight / 2}px)`;
    hideSub();

    // ---- CENA 1 — Abertura / gancho (3,0s fixos) ----
    // Slogan oficial da marca (decisão do Mestre, 2026-07-19). A barra inferior
    // atravessa a tela em 3s (CSS puro, tempo real) — mesma duração do hold.
    showCard(`<img class="logo" src="${LOGO}" alt="FlowNC">
      <div class="kicker">Editor CNC</div>
      <div class="l1">Edição de múltiplos programas, sem medo de errar.</div>
      <div class="progress-track"><div class="progress-fill"></div></div>`);
    await holdReal(3000);             // 3,0s reais de leitura da cartela
    hideCard();                       // crossfade revela o app vazio
    await wait(650);
    if (isRestarting) return;

    // ---- CENA 2 — Passo 1: apontar a pasta (5s) ----
    sub('Aponte a pasta — ele lista os 30 programas.', 1);
    await click('#empty-state button', 40, 15);   // abre o importador
    await wait(300);
    await click('#imp-selvis', 30, 10);            // seleciona os 30 visíveis
    await wait(250);
    await click('#imp-add', 70, 15);               // adiciona à área de trabalho
    await wait(700);
    if (isRestarting) return;

    // ---- CENA 3 — Passo 2: montar a troca (5s) ----
    sub('Monte a alteração: G54 → G55.', 2);
    await click('#chk-all', 8, 8);                 // seleciona tudo
    await type('#sub-from', 'G54');
    await type('#sub-to', 'G55');
    await moveTo('#btn-add', 70, 15);
    await wait(500);
    if (isRestarting) return;

    // ---- CENA 4 — Momento WOW: chips brotam (5s) ----
    await click('#btn-add', 70, 15, 120);          // aplica a edição nos 30
    cascadeChipsFor(ALL30);
    sub('Aplicada nos 30. Nada foi salvo ainda.');
    await wait(2000);
    if (isRestarting) return;

    // ---- CENA 4b — Múltiplas alterações de tipos diferentes ----
    // Ensina o que mais vale no produto: dá pra empilhar várias alterações,
    // cada uma num subconjunto diferente, antes de salvar qualquer coisa.
    sub('Monte quantas alterações precisar…');
    await selectSubset(SUB_T);                     // subconjunto irregular (14)
    await type('#sub-from', 'T1 M06', 45);         // ao vivo, acelerado
    await type('#sub-to', 'T3 M06', 45);
    await click('#btn-add', 70, 15, 120);
    await cascadeChipsFor(SUB_T);
    await wait(500);
    if (isRestarting) return;

    // As duas últimas entram no "piscar": monta e já aparece pronto
    await dip(250, () => {
      pushChips(SUB_S, 'S1500', 'S2200');
      pushChips(SUB_M, 'M09', 'M07');
      renderFiles(); updateStats();
    });
    sub('Ferramenta, rotação, refrigeração — juntas.');
    await cascadeChipsFor(SUB_S.concat(SUB_M));
    await wait(1600);
    if (isRestarting) return;

    // ---- CENA 5 — Prova: rolar até o fim (4s) ----
    sub('30 programas · 66 alterações. Nada salvo ainda.');
    const sc = fileScroller();
    await smoothScroll(sc ? sc.scrollHeight : 4000, 3000);
    await wait(700);
    if (isRestarting) return;

    // ---- CENA 6 — Passo 3: conferir + executar (5s) ----
    await smoothScroll(0, 900);
    sub('Confira arquivo por arquivo.', 3);
    await click('.file-entry:nth-child(1) .edited-mark.planned', 10, 10); // abre a gaveta
    await wait(1500);
    await click('.exprow-expand button', 30, 10, 250);                    // fecha a gaveta
    await click('#btn-exec', 60, 15);                                     // Executar
    await wait(400);
    sub('Nada é salvo sem a sua confirmação.');
    await wait(1400);
    if (isRestarting) return;

    // ---- CENA 7 — Resultado: relatório verde + fecho (5s) ----
    await click('#modal-confirm button[onclick="executeAll()"]', 80, 15); // confirma
    // aguarda o relatório abrir (progresso automático do contrato)
    for (let i = 0; i < 120 && !isRestarting; i++) {
      const rep = document.querySelector('#modal-report');
      if (rep && rep.classList.contains('on')) break;
      await wait(120);
    }
    sub('Relatório: tudo aplicado, sem avisos.');
    await wait(2200);
    await click('#modal-report button[onclick="closeReport()"]', 40, 15); // fecha
    cursorEl.classList.add('hidden');
    await wait(500);
    if (isRestarting) return;

    // fecho: cartela eco do H1 sobre a lista com 30 ✓
    hideSub();
    showCard(`<div class="l1">Monte uma vez. Aplique em todos. Salve sem medo.</div>
      <img class="logo" src="${LOGO}" alt="FlowNC">`);
    await holdReal(2200);
  }

  async function loop() {
    if (REC) {
      await play();
      hideCard();
      window.__DEMO_DONE__ = true;   // sinaliza fim para o gravador
      return;
    }
    while (true) {
      isRestarting = false;
      await play();
      await wait(1500);
      hideCard();
    }
  }

  addEventListener('load', () => setTimeout(loop, REC ? 400 : 1000));
})();
