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

  // ── 2. Validação e Mock do Formulário de Download Beta ──
  const betaForm = document.getElementById('betaForm');
  const feedbackEl = document.getElementById('formFeedback');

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

      // Sucesso no client side (simulação de registro)
      if (feedbackEl) {
        feedbackEl.className = 'form-feedback success';
        feedbackEl.innerHTML = `Pronto! O download vai começar em instantes.<br>
          Se não começar, <a href="FlowNC-Beta-4.0.1.zip" download style="color: #60A5FA; text-decoration: underline;">clique aqui para baixar manualmente</a>.`;
      }

      // Dispara o download automático em 1.5s
      setTimeout(() => {
        const a = document.createElement('a');
        a.href = 'FlowNC-Beta-4.0.1.zip';
        a.download = 'FlowNC-Beta-4.0.1.zip';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
      }, 1500);
    });
  }
});
