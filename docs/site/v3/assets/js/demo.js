/* ==========================================================================
   demo.js — C-DEMO (etapa 12). Modal acionado pelos CTAs em A/C; em B a demo é
   embutida (.demo--inline) e este script só cuida do fallback de mídia.
   Acessível: foco preso no modal, Esc fecha, restaura foco ao fechar.
   Sessão S6 da frente Refatoração da Página de Vendas.
   Markup do modal:
     <button data-demo-open>...           (qualquer CTA que abre)
     <div class="demo-modal" id="demo" role="dialog" aria-modal="true" aria-hidden="true">
       <div class="demo-modal__dialog"> ...demo-frame... </div>
       <button class="demo-modal__close" data-demo-close>×</button>
     </div>
   ========================================================================== */

(function () {
  'use strict';

  var lastFocus = null;

  function openModal(modal) {
    lastFocus = document.activeElement;
    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('demo-lock');
    var closeBtn = modal.querySelector('[data-demo-close]');
    if (closeBtn) closeBtn.focus();
    startMedia(modal);
  }

  function closeModal(modal) {
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('demo-lock');
    stopMedia(modal);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  // Carrega a mídia só quando a demo abre/aparece (economia + não gravar nada antes).
  function startMedia(scope) {
    var frame = scope.querySelector('[data-demo-src]');
    if (frame && !frame.getAttribute('src')) frame.setAttribute('src', frame.getAttribute('data-demo-src'));
    var vid = scope.querySelector('video[autoplay]');
    if (vid && vid.paused) { try { vid.play(); } catch (e) {} }
  }
  function stopMedia(scope) {
    var vid = scope.querySelector('video');
    if (vid) { vid.pause(); }
  }

  document.addEventListener('DOMContentLoaded', function () {
    var modals = document.querySelectorAll('.demo-modal');

    // Abrir (qualquer CTA com data-demo-open="#idDoModal" ou o 1º modal se sem alvo)
    document.querySelectorAll('[data-demo-open]').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        var sel = btn.getAttribute('data-demo-open');
        var modal = (sel && document.querySelector(sel)) || modals[0];
        if (modal) openModal(modal);
      });
    });

    // Fechar: botão, clique no backdrop, Esc
    modals.forEach(function (modal) {
      modal.querySelectorAll('[data-demo-close]').forEach(function (b) {
        b.addEventListener('click', function () { closeModal(modal); });
      });
      modal.addEventListener('click', function (e) {
        if (e.target === modal) closeModal(modal); // clicou no overlay, fora do dialog
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        var open = document.querySelector('.demo-modal.is-open');
        if (open) closeModal(open);
      }
    });

    // Demo embutida (B): carrega a mídia ao entrar na viewport.
    var inline = document.querySelector('.demo--inline');
    if (inline && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { startMedia(inline); io.disconnect(); } });
      }, { rootMargin: '200px' });
      io.observe(inline);
    } else if (inline) {
      startMedia(inline);
    }
  });
})();
