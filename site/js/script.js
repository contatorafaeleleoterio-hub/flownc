document.addEventListener('DOMContentLoaded', () => {
  // ── 1. Acordeão do FAQ ──
  const accBtns = document.querySelectorAll('.accordion-btn');
  accBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const item = btn.parentElement;
      const content = btn.nextElementSibling;
      const isOpen = item.classList.contains('is-open');

      // Fecha outros itens abertos
      document.querySelectorAll('.accordion-item.is-open').forEach(openItem => {
        if (openItem !== item) {
          openItem.classList.remove('is-open');
          openItem.querySelector('.accordion-content').style.maxHeight = null;
          openItem.querySelector('.accordion-btn').setAttribute('aria-expanded', 'false');
        }
      });

      // Alterna o item atual
      if (isOpen) {
        item.classList.remove('is-open');
        content.style.maxHeight = null;
        btn.setAttribute('aria-expanded', 'false');
      } else {
        item.classList.add('is-open');
        content.style.maxHeight = content.scrollHeight + 'px';
        btn.setAttribute('aria-expanded', 'true');
      }
    });
  });

  // ── 2. Validação e Acionamento de Download do Beta ──
  const betaForm = document.getElementById('betaForm');
  const feedbackEl = document.getElementById('formFeedback');
  const DOWNLOAD_URL = 'https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip';

  if (betaForm) {
    betaForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const emailInput = document.getElementById('betaEmail');
      const emailVal = emailInput ? emailInput.value.trim() : '';

      // Validação básica de e-mail
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (!emailVal || !emailRegex.test(emailVal)) {
        if (feedbackEl) {
          feedbackEl.className = 'form-feedback error';
          feedbackEl.innerHTML = 'Confira o endereço de e-mail e tente de novo.';
        }
        return;
      }

      // Grava o lead (dispara e esquece — o download não depende disso)
      const nameInput = document.getElementById('betaName');
      const hp = document.getElementById('betaSiteUrl');
      fetch('/api/lead', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          email: emailVal,
          nome: nameInput ? nameInput.value.trim() : '',
          origem: 'desktop',
          site_url: hp ? hp.value : ''
        })
      }).catch(() => {}); // falha silenciosa — download continua

      // Sucesso no client side (disparo do download pela CDN segura)
      if (feedbackEl) {
        feedbackEl.className = 'form-feedback success';
        feedbackEl.innerHTML = `Pronto! O download vai começar em instantes.<br>
          Se não começar, <a href="${DOWNLOAD_URL}" style="color: #60A5FA; text-decoration: underline;">clique aqui para baixar manualmente</a>.`;
      }

      // Dispara o download em 1.5s
      setTimeout(() => {
        window.location.href = DOWNLOAD_URL;
      }, 1500);
    });
  }
});
