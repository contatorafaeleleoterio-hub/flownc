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

      // ── Transformação visual do formulário ──
      // Esconde os campos do formulário
      var formGroups = betaForm.querySelectorAll('.form-group');
      formGroups.forEach(function(g) { g.style.display = 'none'; });
      var submitBtn = betaForm.querySelector('button[type="submit"]');
      if (submitBtn) submitBtn.style.display = 'none';
      var microText = betaForm.querySelector('.micro-text');
      if (microText) microText.style.display = 'none';

      // Mostra o feedback de sucesso transformado
      if (feedbackEl) {
        feedbackEl.className = 'form-feedback success-transformed';
        feedbackEl.innerHTML =
          '<div class="download-success">' +
            '<div class="download-success__icon">' +
              '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="32" height="32"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>' +
            '</div>' +
            '<h4 class="download-success__title">Download iniciado!</h4>' +
            '<p class="download-success__text">O arquivo <strong>FlowNC-Beta-4.0.1.zip</strong> está sendo baixado.<br>' +
              'Se não começar, <a href="' + DOWNLOAD_URL + '" style="color: #60A5FA; text-decoration: underline;">clique aqui para baixar manualmente</a>.</p>' +
            '<a href="#instrucoes" class="btn-instrucoes" onclick="document.getElementById(\'instrucoes\').scrollIntoView({behavior:\'smooth\',block:\'start\'});return false;">' +
              '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="20" height="20"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>' +
              '⚠️ Instruções importantes para a instalação' +
            '</a>' +
            '<p class="download-success__hint">Primeira vez? O Windows pode mostrar avisos — veja como liberar em 3 passos rápidos.</p>' +
          '</div>';
      }

      // Destaca visualmente a seção de instruções
      var instrBox = document.getElementById('instrucoes');
      if (instrBox) {
        instrBox.classList.add('smartscreen-box--pulse');
        setTimeout(function() {
          instrBox.classList.remove('smartscreen-box--pulse');
        }, 4000);
      }

      // Dispara o download em 1.5s
      setTimeout(() => {
        window.location.href = DOWNLOAD_URL;
      }, 1500);
    });
  }
});
