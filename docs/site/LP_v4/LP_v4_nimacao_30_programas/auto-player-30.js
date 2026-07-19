
const SPEED = 1.0; // Multiplicador global de ritmo

const style = document.createElement('style');
style.textContent = `
  #sim-cursor {
    position: absolute;
    top: 0;
    left: 0;
    width: 24px;
    height: 24px;
    z-index: 10000;
    pointer-events: none;
    transition: none;
    filter: drop-shadow(0 2px 6px rgba(0,0,0,0.5));
  }
  #sim-cursor.hidden { opacity: 0; }
  #sim-cursor.moving {
    filter: drop-shadow(0 3px 8px rgba(0,0,0,0.6));
  }
  .click-ripple {
    position: absolute;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    border: 2.5px solid var(--accent, #E85D04);
    top: -8px;
    left: -8px;
    opacity: 0;
    pointer-events: none;
    box-shadow: 0 0 0 0 rgba(232, 93, 4, 0.3);
  }
  @keyframes rippleAnim {
    0% { transform: scale(0.2); opacity: 1; box-shadow: 0 0 0 0 rgba(232, 93, 4, 0.6); }
    50% { box-shadow: 0 0 0 8px rgba(232, 93, 4, 0); }
    100% { transform: scale(1.8); opacity: 0; box-shadow: 0 0 0 0 rgba(232, 93, 4, 0); }
  }
  @keyframes clickPulse {
    0% { transform: scale(1); }
    50% { transform: scale(0.75); }
    100% { transform: scale(1); }
  }
  #sim-cursor.clicking .click-ripple { animation: rippleAnim 0.5s cubic-bezier(0.4, 0, 0.2, 1); }
  #sim-cursor.clicking { animation: clickPulse 0.3s cubic-bezier(0.34, 1.56, 0.64, 1); }

  #demo-subtitles {
    position: fixed;
    bottom: 24px;
    top: auto;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(15, 23, 42, 0.88);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: #F8FAFC;
    padding: 14px 28px;
    border-radius: 9999px;
    font-family: 'IBM Plex Sans', var(--sans, sans-serif);
    font-size: 17px;
    font-weight: 600;
    line-height: 1.4;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4), 0 8px 10px -6px rgba(0, 0, 0, 0.3);
    z-index: 99999;
    text-align: center;
    transition: opacity 0.3s ease, transform 0.3s ease;
    opacity: 0;
    max-width: 82%;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  #demo-subtitles.show {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }
  #demo-subtitles .step-pill {
    display: inline-block;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--brand-blue, #0EA5E9);
    background: rgba(14, 165, 233, 0.15);
    padding: 3px 10px;
    border-radius: 12px;
    margin-right: 12px;
    flex: none;
  }

  #demo-intro-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: #0A0E1A;
    z-index: 100000;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 16px;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.6s ease;
  }
  #demo-intro-overlay.show {
    opacity: 1;
    pointer-events: auto;
  }
  #demo-intro-overlay .intro-logo {
    height: 64px;
    width: auto;
    filter: drop-shadow(0 4px 16px rgba(14, 165, 233, 0.3));
  }
  #demo-intro-overlay .intro-title {
    font-family: 'IBM Plex Sans', var(--sans, sans-serif);
    font-size: 24px;
    font-weight: 700;
    color: #F8FAFC;
    letter-spacing: -0.02em;
    margin-top: 4px;
  }
  #demo-intro-overlay .intro-sub {
    font-family: 'IBM Plex Sans', var(--sans, sans-serif);
    font-size: 14px;
    font-weight: 500;
    color: #64748B;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }

  @keyframes amberPulseAnim {
    0% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.8); transform: scale(1); }
    50% { box-shadow: 0 0 0 10px rgba(245, 158, 11, 0); transform: scale(1.15); }
    100% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0); transform: scale(1); }
  }
  .amber-pulse-highlight {
    animation: amberPulseAnim 1.2s infinite ease-in-out !important;
    position: relative;
    z-index: 50;
  }

  .target-halo {
    outline: 2.5px solid var(--brand-blue, #0EA5E9) !important;
    outline-offset: 3px !important;
    box-shadow: 0 0 14px rgba(14, 165, 233, 0.45) !important;
    transition: outline 0.15s ease, box-shadow 0.15s ease !important;
  }

  #sim-fake-caret {
    position: absolute;
    width: 2px;
    height: 18px;
    background-color: var(--brand-blue, #0EA5E9);
    pointer-events: none;
    z-index: 10001;
    animation: fakeCaretBlink 1s step-end infinite;
  }
  #sim-fake-caret.hidden { display: none; }
  @keyframes fakeCaretBlink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0; }
  }

  #demo-badge {
    position: fixed;
    bottom: 16px;
    right: 16px;
    background: rgba(15, 23, 42, 0.78);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    color: #94A3B8;
    padding: 6px 12px;
    border-radius: 6px;
    font-family: 'IBM Plex Sans', var(--sans, sans-serif);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    z-index: 99990;
    pointer-events: none;
    display: flex;
    align-items: center;
    gap: 7px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
  }
  #demo-badge .badge-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #0EA5E9;
    animation: badgePulse 2s infinite ease-in-out;
  }
  @keyframes badgePulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.35; transform: scale(0.85); }
  }

  #demo-control {
    position: fixed;
    bottom: 16px;
    left: 16px;
    z-index: 99998;
    display: flex;
    gap: 6px;
    opacity: 0.35;
    transition: opacity 0.2s ease;
  }
  #demo-control:hover {
    opacity: 1;
  }
  .demo-btn {
    background: rgba(15, 23, 42, 0.88);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.15);
    color: #F8FAFC;
    padding: 6px 12px;
    border-radius: 6px;
    font-family: 'IBM Plex Sans', var(--sans, sans-serif);
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 5px;
    transition: background 0.15s ease, border-color 0.15s ease;
  }
  .demo-btn:hover {
    background: rgba(30, 41, 59, 0.96);
    border-color: #0EA5E9;
    color: #0EA5E9;
  }

  @media (prefers-reduced-motion: reduce) {
    #sim-cursor, #sim-cursor *,
    #demo-subtitles, #demo-subtitles *,
    #demo-intro-overlay, #demo-intro-overlay *,
    #demo-badge, #demo-badge *,
    #demo-control, #demo-control *,
    #prog-bar, #prog-bar *,
    .amber-pulse-highlight, .amber-pulse-highlight *,
    .target-halo, .target-halo *,
    #sim-fake-caret {
      animation-duration: auto !important;
      animation-iteration-count: auto !important;
      transition-duration: auto !important;
    }
    #sim-cursor.clicking .click-ripple { animation-duration: 0.5s !important; animation-iteration-count: 1 !important; }
    #sim-cursor.clicking { animation-duration: 0.3s !important; animation-iteration-count: 1 !important; }
    #demo-subtitles { transition-duration: 0.3s !important; }
    #demo-intro-overlay { transition-duration: 0.6s !important; }
    .amber-pulse-highlight { animation-duration: 1.2s !important; animation-iteration-count: infinite !important; }
    .target-halo { transition-duration: 0.15s !important; }
    #sim-fake-caret { animation-duration: 1s !important; animation-iteration-count: infinite !important; }
  }
`;
document.head.appendChild(style);

// Criar cursor de simulação
const cursorDiv = document.createElement('div');
cursorDiv.id = 'sim-cursor';
cursorDiv.className = 'hidden';
cursorDiv.innerHTML = `
  <div class="click-ripple"></div>
  <svg viewBox="0 0 24 24" fill="none" style="width:100%; height:100%;">
    <path d="M5.5 3.21V20.8C5.5 21.6 6.45 22.03 7.05 21.5L11.4 17.5H18.5C19.33 17.5 19.8 16.53 19.28 15.93L6.78 2.53C6.22 1.93 5.5 2.33 5.5 3.21Z" fill="#F9FAFB" stroke="#080C14" stroke-width="1.8" stroke-linejoin="round"/>
  </svg>
`;
const initCenterX = window.innerWidth / 2;
const initCenterY = window.innerHeight / 2;
cursorDiv.style.transform = `translate(${initCenterX}px, ${initCenterY}px)`;
document.body.appendChild(cursorDiv);

// Criar legendas
const subDiv = document.createElement('div');
subDiv.id = 'demo-subtitles';
document.body.appendChild(subDiv);

// Criar overlay de abertura
const introDiv = document.createElement('div');
introDiv.id = 'demo-intro-overlay';
const logoEl = document.querySelector('.topbar__logo');
const introLogoSrc = (logoEl && logoEl.getAttribute('src')) || '../logo/logo_flownc.png';
introDiv.innerHTML = `
  <img class="intro-logo" src="${introLogoSrc}" alt="FlowNC" onerror="this.replaceWith(Object.assign(document.createElement('span'),{textContent:'FlowNC',style:'font:800 48px/1 var(--sans);font-style:italic;color:var(--brand-blue)'}))">
  <div class="intro-title">FlowNC</div>
  <div class="intro-sub">Simulação de uso — edição de programas CNC em lote</div>
`;
document.body.appendChild(introDiv);

// Criar selo / marca d'água
const badgeDiv = document.createElement('div');
badgeDiv.id = 'demo-badge';
badgeDiv.innerHTML = `<span class="badge-dot"></span><span>Simulação de uso &middot; FlowNC</span>`;
document.body.appendChild(badgeDiv);

// Criar caret fake de digitação
const fakeCaret = document.createElement('div');
fakeCaret.id = 'sim-fake-caret';
fakeCaret.className = 'hidden';
document.body.appendChild(fakeCaret);

// Criar controles de reprodução
const controlDiv = document.createElement('div');
controlDiv.id = 'demo-control';
controlDiv.innerHTML = `
  <button class="demo-btn" id="btn-pause-toggle" type="button" title="Pausar ou Continuar simulação">
    <svg viewBox="0 0 16 16" style="width:12px;height:12px;fill:currentColor" id="pause-icon"><path d="M5 3.5h2v9H5zM9 3.5h2v9H9z"/></svg>
    <span id="pause-text">Pausar</span>
  </button>
  <button class="demo-btn" id="btn-restart-demo" type="button" title="Reiniciar simulação do zero">
    <svg viewBox="0 0 16 16" style="width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 8A6 6 0 1 1 8 2v3l4-3-4-3v3"/></svg>
    <span>Recomeçar</span>
  </button>
`;
document.body.appendChild(controlDiv);

const cursorEl = document.getElementById('sim-cursor');
const subtitlesEl = document.getElementById('demo-subtitles');
const introEl = document.getElementById('demo-intro-overlay');
const pauseBtn = document.getElementById('btn-pause-toggle');
const restartBtn = document.getElementById('btn-restart-demo');
const pauseIcon = document.getElementById('pause-icon');
const pauseText = document.getElementById('pause-text');

let isPaused = false;
let isRestarting = false;

function updateControlButtons() {
  if (isPaused) {
    pauseIcon.innerHTML = '<path d="M4 3.5l9 4.5-9 4.5z"/>';
    pauseText.textContent = 'Continuar';
    pauseBtn.style.borderColor = 'var(--brand-blue, #0EA5E9)';
    pauseBtn.style.color = 'var(--brand-blue, #0EA5E9)';
  } else {
    pauseIcon.innerHTML = '<path d="M5 3.5h2v9H5zM9 3.5h2v9H9z"/>';
    pauseText.textContent = 'Pausar';
    pauseBtn.style.borderColor = '';
    pauseBtn.style.color = '';
  }
}

pauseBtn.addEventListener('click', () => {
  isPaused = !isPaused;
  updateControlButtons();
});

restartBtn.addEventListener('click', () => {
  isRestarting = true;
  isPaused = false;
  updateControlButtons();
});

function wait(ms) {
  return new Promise(resolve => {
    const totalMs = ms * SPEED;
    const interval = 50;
    let elapsed = 0;
    const timer = setInterval(() => {
      if (isRestarting) {
        clearInterval(timer);
        resolve();
        return;
      }
      if (!isPaused) {
        elapsed += interval;
        if (elapsed >= totalMs) {
          clearInterval(timer);
          resolve();
        }
      }
    }, interval);
  });
}

function showSubtitle(text, step = null) {
  if (step !== null) {
    subtitlesEl.innerHTML = `<span class="step-pill">Passo ${step} de 7</span><span>${text}</span>`;
  } else {
    subtitlesEl.innerHTML = `<span>${text}</span>`;
  }
  subtitlesEl.classList.add('show');
}

function hideSubtitle() {
  subtitlesEl.classList.remove('show');
}

const easing = {
  easeInOutCubic: (t) => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2
};

async function smoothMoveCursorTo(selector, offsetX = 10, offsetY = 10, duration = 800) {
  const el = typeof selector === 'string' ? document.querySelector(selector) : selector;
  if (!el) {
    console.warn(`[AutoPlayer] Alvo do cursor não encontrado: "${selector}". Cursor não se move.`);
    return;
  }

  const rect = el.getBoundingClientRect();
  if (rect.width === 0 && rect.height === 0 && rect.left === 0 && rect.top === 0) {
    console.warn(`[AutoPlayer] Alvo oculto (rect zerado): "${selector}". Cursor não se move.`);
    return;
  }

  const targetX = rect.left + offsetX;
  const targetY = rect.top + offsetY;
  
  const currentTransform = cursorEl.style.transform;
  let currentX = window.innerWidth / 2, currentY = window.innerHeight / 2;
  const match = currentTransform.match(/translate\(([-\d.]+)px,\s*([-\d.]+)px\)/);
  if (match) {
    currentX = parseFloat(match[1]);
    currentY = parseFloat(match[2]);
  }
  
  cursorEl.classList.remove('hidden');
  cursorEl.classList.add('moving');
  
  const actualDuration = duration * SPEED;
  const startTime = performance.now();
  
  return new Promise(resolve => {
    const animate = (currentTime) => {
      if (isRestarting) {
        cursorEl.classList.remove('moving');
        resolve();
        return;
      }
      if (isPaused) {
        requestAnimationFrame(animate);
        return;
      }
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / actualDuration, 1);
      const easedProgress = easing.easeInOutCubic(progress);
      
      const x = currentX + (targetX - currentX) * easedProgress;
      const y = currentY + (targetY - currentY) * easedProgress;
      
      cursorEl.style.transform = `translate(${x}px, ${y}px)`;
      
      if (progress < 1) {
        requestAnimationFrame(animate);
      } else {
        cursorEl.classList.remove('moving');
        cursorEl.style.transform = `translate(${targetX}px, ${targetY}px)`;
        resolve();
      }
    };
    requestAnimationFrame(animate);
  });
}

async function moveCursorTo(selector, offsetX = 10, offsetY = 10) {
  await smoothMoveCursorTo(selector, offsetX, offsetY, 700);
}

async function clickCursor() {
  cursorEl.classList.add('clicking');
  await wait(300);
  cursorEl.classList.remove('clicking');
  await wait(150);
}

async function clickSel(selector, offsetX = 10, offsetY = 10, pauseAfter = 400) {
  if (isRestarting) return false;
  const el = typeof selector === 'string' ? document.querySelector(selector) : selector;
  if (!el) {
    console.warn(`[AutoPlayer] Seletor não encontrado no clickSel: "${selector}". Pulando etapa.`);
    return false;
  }
  await moveCursorTo(el, offsetX, offsetY);
  if (isRestarting) return false;
  
  el.classList.add('target-halo');
  await wait(300);
  if (isRestarting) { el.classList.remove('target-halo'); return false; }
  
  await clickCursor();
  el.click();
  el.classList.remove('target-halo');
  await wait(pauseAfter);
  return true;
}

async function typeInto(selector, text, baseDelay = 80) {
  if (isRestarting) return false;
  const el = typeof selector === 'string' ? document.querySelector(selector) : selector;
  if (!el) {
    console.warn(`[AutoPlayer] Seletor não encontrado no typeInto: "${selector}". Pulando etapa.`);
    return false;
  }
  await moveCursorTo(el, 10, 10);
  if (isRestarting) return false;
  await wait(200);
  el.focus();
  el.value = '';
  
  const measurer = document.createElement('span');
  measurer.style.font = window.getComputedStyle(el).font;
  measurer.style.position = 'absolute';
  measurer.style.visibility = 'hidden';
  measurer.style.whiteSpace = 'pre';
  document.body.appendChild(measurer);

  fakeCaret.classList.remove('hidden');

  for (let i = 0; i < text.length; i++) {
    if (isRestarting) break;
    el.value += text[i];
    el.dispatchEvent(new Event('input', { bubbles: true }));
    
    measurer.textContent = el.value;
    const rect = el.getBoundingClientRect();
    const textWidth = measurer.getBoundingClientRect().width;
    const padLeft = parseFloat(window.getComputedStyle(el).paddingLeft) || 8;
    const padTop = parseFloat(window.getComputedStyle(el).paddingTop) || 4;
    
    fakeCaret.style.left = `${rect.left + padLeft + textWidth + 1}px`;
    fakeCaret.style.top = `${rect.top + padTop + 2}px`;
    fakeCaret.style.height = `${Math.max(14, rect.height - (padTop * 2) - 4)}px`;
    
    const variance = Math.random() * 40 - 20;
    const delay = Math.max(40, baseDelay + variance);
    await wait(delay);
  }
  
  measurer.remove();
  el.dispatchEvent(new Event('change', { bubbles: true }));
  await wait(300);
  fakeCaret.classList.add('hidden');
  return true;
}

// ============================================================
// CENA 01 — Abertura (roteiro VIDEO 01, 30 programas)
// As demais cenas serão adicionadas uma a uma após validação.
// ============================================================
async function runAutoPlayer() {
  while (true) {
    if (isRestarting) isRestarting = false;
    
    // --- CENA 01: Abertura (2,5s) ---
    // Mostra overlay com logotipo
    introEl.classList.add('show');
    await wait(600);
    
    // Renderiza o estado vazio por baixo do overlay
    window.FlowNC.render({
      version: 1,
      screen: 'lote',
      folder: null,
      programs: [],
      edits: [],
      selectedProgramIds: [],
      summary: {},
      modal: null
    });
    
    // Resetar cursor para centro da tela (escondido)
    const centerInitX = window.innerWidth / 2;
    const centerInitY = window.innerHeight / 2;
    cursorEl.style.transform = `translate(${centerInitX}px, ${centerInitY}px)`;
    cursorEl.classList.add('hidden');
    hideSubtitle();
    
    await wait(1900); // Overlay fica ~2,5s total (600+1900)
    introEl.classList.remove('show'); // Crossfade suave revelando a interface
    await wait(600);
    if (isRestarting) continue;

    // Legenda cart1
    showSubtitle("Uma troca. 30 programas.");
    await wait(2500);
    if (isRestarting) continue;

    // Legenda cart2
    showSubtitle("Sem corte e sem truque.");
    await wait(2500);
    hideSubtitle();
    if (isRestarting) continue;

    // --- FIM DA CENA 01 ---
    // Aguardando validação antes de implementar Cena 02.
    // Loop volta ao início (abertura) após uma pausa.
    await wait(2000);
    
    // Mostrar overlay novamente para looping limpo
    introEl.classList.add('show');
    await wait(800);
  }
}

window.addEventListener('load', () => {
  setTimeout(runAutoPlayer, 1000);
});
