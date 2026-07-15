/* ==========================================================================
   sticky.js — C-CTA-STICKY. Mostra a barra fixa após o 1º scroll e a esconde
   ao entrar na Oferta (BL7) para não competir com o C-FORM (etapa 12 §2).
   Markup: .cta-sticky (barra) + a seção de oferta com id="baixar".
   ========================================================================== */

(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    var bar = document.querySelector('.cta-sticky');
    if (!bar) return;
    var offer = document.getElementById('baixar');
    var scrolled = false;

    function update() {
      scrolled = window.scrollY > 400;
      var overOffer = false;
      if (offer) {
        var r = offer.getBoundingClientRect();
        // Oferta visível na metade inferior da tela → esconde a barra.
        overOffer = r.top < window.innerHeight && r.bottom > 0;
      }
      bar.classList.toggle('is-visible', scrolled && !overOffer);
    }

    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
  });
})();
