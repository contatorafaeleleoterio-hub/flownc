document.addEventListener('DOMContentLoaded', () => {
  const leadForm = document.getElementById('leadForm');
  const leadEmail = document.getElementById('leadEmail');
  const formFeedback = document.getElementById('formFeedback');

  if (leadForm) {
    leadForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      // Reset feedback
      formFeedback.textContent = '';
      formFeedback.className = 'form-feedback';

      const email = leadEmail.value.trim();

      // Validação simples local
      if (!email) {
        showFeedback('Por favor, insira o seu e-mail.', 'error');
        return;
      }

      if (!validateEmail(email)) {
        showFeedback('Por favor, insira um e-mail válido.', 'error');
        return;
      }

      // Estado de carregamento
      const submitBtn = leadForm.querySelector('button[type="submit"]');
      const originalBtnText = submitBtn.textContent;
      submitBtn.textContent = 'Enviando...';
      submitBtn.disabled = true;

      try {
        const response = await fetch('/api/lead', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ email })
        });

        if (response.ok) {
          showFeedback('✓ E-mail cadastrado com sucesso! Iniciando download...', 'success');
          leadEmail.value = '';
          
          // Dispara o download real do instalador portátil em ZIP
          setTimeout(() => {
            window.location.href = 'https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip';
          }, 1000);
        } else {
          const data = await response.json().catch(() => ({}));
          showFeedback(data.message || 'Ocorreu um erro ao cadastrar. Tente novamente.', 'error');
        }
      } catch (error) {
        console.error('Erro no envio do lead:', error);
        showFeedback('Não foi possível conectar ao servidor. Verifique sua conexão.', 'error');
      } finally {
        submitBtn.textContent = originalBtnText;
        submitBtn.disabled = false;
      }
    });
  }

  function showFeedback(message, type) {
    formFeedback.textContent = message;
    formFeedback.className = `form-feedback ${type}`;
  }

  function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
  }
});
