/* ==========================================================================
   accordion.js — C-ACCORDION (FAQ + guia SmartScreen). Abre/fecha um item;
   acessível (aria-expanded + botão). Sessão S4 da frente.
   Markup esperado:
     .accordion > .accordion__item > button.accordion__head[aria-expanded]
                                    > .accordion__panel > div > .accordion__body
   ========================================================================== */

(function () {
  'use strict';

  function initAccordion(root) {
    var heads = root.querySelectorAll('.accordion__head');
    for (var i = 0; i < heads.length; i++) {
      heads[i].addEventListener('click', function () {
        var item = this.closest('.accordion__item');
        var open = item.classList.toggle('is-open');
        this.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    }
  }

  document.addEventListener('DOMContentLoaded', function () {
    var lists = document.querySelectorAll('.accordion');
    for (var i = 0; i < lists.length; i++) initAccordion(lists[i]);
  });
})();
