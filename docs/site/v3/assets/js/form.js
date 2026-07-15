/* ==========================================================================
   form.js — C-FORM (etapa 12 §3). Captura de e-mail ligada ao endpoint real
   POST /api/lead (Cloudflare Functions + D1 — mesmo backend da produção).
   Grava a versão A/B/C e a origem; honeypot anti-bot; dispara o download.
   Regra de ouro herdada do backend: nunca travar a conversão.
   Sessão S3 da frente Refatoração da Página de Vendas.
   ========================================================================== */

(function () {
  'use strict';

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var DOWNLOAD_URL =
    'https://github.com/contatorafaeleleoterio-hub/flownc/releases/download/v4.0.1-beta/FlowNC-Beta-4.0.1.zip';

  // Versão da página (A/B/C): data-versao no <body> ou ?v=a na URL. Default C.
  function detectVersao() {
    var q = new URLSearchParams(location.search).get('v');
    var v = (q || document.body.getAttribute('data-versao') || 'C').trim().toUpperCase();
    return /^[ABC]$/.test(v) ? v : 'C';
  }

  function initForm(form) {
    var email = form.querySelector('[data-form-email]');
    var honeypot = form.querySelector('[data-form-hp]'); // site_url — humano não preenche
    var feedback = form.querySelector('[data-form-feedback]');
    var submitBtn = form.querySelector('[type="submit"]');
    var origem = form.getAttribute('data-origem') === 'mobile' ? 'mobile' : 'desktop';

    function setState(state, message) {
      form.setAttribute('data-state', state); // default | enviando | sucesso | erro
      if (feedback) {
        feedback.textContent = message || '';
        feedback.className = 'form__feedback' + (state === 'erro' ? ' is-error' : state === 'sucesso' ? ' is-ok' : '');
      }
    }

    form.addEventListener('submit', async function (e) {
      e.preventDefault();
      setState('default', '');

      var value = (email.value || '').trim();
      if (!value || !EMAIL_RE.test(value)) {
        setState('erro', 'Por favor, insira um e-mail válido.');
        email.focus();
        return;
      }

      // Bot preencheu o honeypot: finge sucesso silencioso e não posta.
      if (honeypot && honeypot.value.trim() !== '') {
        setState('sucesso', 'Pronto! Iniciando o download…');
        setTimeout(function () { location.href = DOWNLOAD_URL; }, 800);
        return;
      }

      setState('enviando', 'Enviando…');
      if (submitBtn) submitBtn.disabled = true;

      try {
        var res = await fetch('/api/lead', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ email: value, versao: detectVersao(), origem: origem, site_url: '' })
        });

        if (res.ok) {
          setState('sucesso', '✓ Tudo certo! Iniciando o download do FlowNC Beta…');
          email.value = '';
          setTimeout(function () { location.href = DOWNLOAD_URL; }, 1000);
        } else {
          setState('erro', 'Não deu pra cadastrar agora. Tente de novo em instantes.');
        }
      } catch (err) {
        // Backend pode estar fora; não travar o usuário — baixa mesmo assim.
        console.error('C-FORM: falha ao postar lead', err);
        setState('sucesso', 'Iniciando o download…');
        setTimeout(function () { location.href = DOWNLOAD_URL; }, 1000);
      } finally {
        if (submitBtn) submitBtn.disabled = false;
      }
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    var forms = document.querySelectorAll('[data-form="lead"]');
    for (var i = 0; i < forms.length; i++) initForm(forms[i]);
  });
})();
