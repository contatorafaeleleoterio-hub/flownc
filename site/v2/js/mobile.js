document.addEventListener('DOMContentLoaded', () => {
  const mForm = document.getElementById('mobileEmailForm');
  const mEmailInput = document.getElementById('mobileEmail');
  const mFeedback = document.getElementById('mobileFeedback');

  if (mForm) {
    mForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      // Reset feedback
      mFeedback.textContent = '';
      mFeedback.className = 'form-feedback';
      mFeedback.style.display = 'none';

      const email = mEmailInput.value.trim();

      // Validação local simples
      if (!email) {
        showFeedback('Por favor, insira o seu e-mail.', 'error');
        return;
      }

      if (!validateEmail(email)) {
        showFeedback('Por favor, insira um e-mail válido.', 'error');
        return;
      }

      // Honeypot check
      const honeypot = document.getElementById('mobileSiteUrl');
      const honeypotValue = honeypot ? honeypot.value : '';

      // Estado de carregamento
      const submitBtn = mForm.querySelector('button[type="submit"]');
      const originalBtnText = submitBtn.textContent;
      submitBtn.textContent = 'Enviando...';
      submitBtn.disabled = true;

      try {
        const response = await fetch('/api/lead', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ 
            email, 
            origem: 'mobile', 
            site_url: honeypotValue 
          })
        });

        if (response.ok) {
          const DOWNLOAD_URL = 'https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip';
          
          mFeedback.className = 'form-feedback success';
          mFeedback.style.display = 'block';
          mFeedback.innerHTML = `✅ Cadastro recebido! Aqui está o seu link de download:<br>
            <a href="${DOWNLOAD_URL}" style="color:var(--brand-blue); text-decoration:underline; font-weight:700; word-break:break-all;" target="_blank">Baixar FlowNC Beta (.zip · 211 MB)</a><br>
            <span style="font-size:12px; color:var(--tx-2-dark); display:block; margin-top:8px;">Dica: copie este link e envie para o seu computador. O FlowNC é um executável portátil para Windows.</span>`;
          
          mEmailInput.value = '';
        } else {
          const data = await response.json().catch(() => ({}));
          showFeedback(data.message || 'Ocorreu um erro ao cadastrar. Tente novamente.', 'error');
        }
      } catch (error) {
        console.error('Erro no envio do lead mobile:', error);
        showFeedback('Não foi possível conectar ao servidor. Verifique sua conexão.', 'error');
      } finally {
        submitBtn.textContent = originalBtnText;
        submitBtn.disabled = false;
      }
    });
  }

  function showFeedback(message, type) {
    mFeedback.textContent = message;
    mFeedback.className = `form-feedback ${type}`;
    mFeedback.style.display = 'block';
  }

  function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
  }
});
