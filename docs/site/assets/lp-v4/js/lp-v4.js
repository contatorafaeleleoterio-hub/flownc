(function () {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const header = document.querySelector("[data-header]");
  const stickyCta = document.querySelector("[data-sticky-cta]");
  const hero = document.querySelector("#topo");
  const download = document.querySelector("#baixar");

  function updateChrome() {
    const y = window.scrollY || 0;
    if (header) header.classList.toggle("is-compact", y > 80);
    if (stickyCta && hero && download) {
      const heroBox = hero.getBoundingClientRect();
      const downloadBox = download.getBoundingClientRect();
      const inDownload = downloadBox.top < window.innerHeight && downloadBox.bottom > 0;
      stickyCta.classList.toggle("is-visible", heroBox.bottom < 0 && !inDownload);
    }
  }

  updateChrome();
  window.addEventListener("scroll", updateChrome, { passive: true });

  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.16 });

    document.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));

    updateChrome();
  } else {
    document.querySelectorAll(".reveal").forEach((el) => el.classList.add("is-visible"));
  }

  document.querySelectorAll("[data-accordion] .accordion__item button").forEach((button) => {
    button.addEventListener("click", () => {
      const item = button.closest(".accordion__item");
      const open = button.getAttribute("aria-expanded") === "true";
      button.setAttribute("aria-expanded", String(!open));
      if (item) item.classList.toggle("is-open", !open);
    });
  });

  const teaser = document.querySelector("[data-teaser-video]");
  const teaserButton = document.querySelector("[data-play-teaser]");
  if (reduceMotion && teaser) {
    teaser.removeAttribute("autoplay");
    teaser.pause();
    if (teaserButton) teaserButton.style.display = "inline-flex";
  }
  if (teaserButton && teaser) {
    teaserButton.addEventListener("click", () => {
      teaser.play();
      teaserButton.style.display = "none";
    });
  }

  const mainVideo = document.querySelector("[data-main-video]");
  const stepItems = Array.from(document.querySelectorAll("[data-video-steps] li"));
  if (mainVideo && stepItems.length) {
    // Marcos do VIDEO-01 (46,8s), medidos frame a frame na troca de legenda.
    // Refazer a medição se o vídeo for regravado.
    const PASSO_2_EM = 9;   // legenda "Monte a alteração: G54 → G55"
    const PASSO_3_EM = 25;  // legenda "Confira arquivo por arquivo"
    mainVideo.addEventListener("timeupdate", () => {
      const current = mainVideo.currentTime || 0;
      const index = current >= PASSO_3_EM ? 2 : current >= PASSO_2_EM ? 1 : 0;
      stepItems.forEach((item, itemIndex) => item.classList.toggle("is-active", itemIndex === index));
    });
  }

  if (!reduceMotion) {
    const codes = Array.from(document.querySelectorAll("[data-gcode]"));
    const gcodeHost = document.querySelector(".gcode-mini");
    let codeIndex = 0;
    let gcodeTimer = null;

    function stepGcode() {
      codes.forEach((code, index) => {
        const done = index <= codeIndex;
        code.textContent = done ? "G55" : "G54";
        code.classList.toggle("is-done", done);
      });
      codeIndex += 1;
      if (codeIndex >= codes.length + 4) {
        codeIndex = 0;
        codes.forEach((code) => {
          code.textContent = "G54";
          code.classList.remove("is-done");
        });
      }
    }

    function startGcode() {
      if (gcodeTimer === null && codes.length) gcodeTimer = window.setInterval(stepGcode, 700);
    }
    function stopGcode() {
      if (gcodeTimer !== null) {
        window.clearInterval(gcodeTimer);
        gcodeTimer = null;
      }
    }

    if (gcodeHost && "IntersectionObserver" in window) {
      new IntersectionObserver((entries) => {
        entries.forEach((entry) => (entry.isIntersecting ? startGcode() : stopGcode()));
      }, { threshold: 0.2 }).observe(gcodeHost);
    } else {
      startGcode();
    }
  }

  const form = document.querySelector("[data-lead-form]");
  if (form) {
    const email = form.querySelector('input[name="email"]');
    const hp = form.querySelector('input[name="site_url"]');
    const button = form.querySelector("button");
    const message = form.querySelector("[data-form-message]");

    const podeBaixar = /Windows/i.test(navigator.userAgent)
      && window.matchMedia("(pointer: fine)").matches;
    const downloadUrl = form.dataset.downloadUrl || "";

    let defaultLabel = button ? button.getAttribute("data-submit-label") || button.textContent : "";
    if (podeBaixar && downloadUrl) {
      defaultLabel = "Baixar agora";
      if (button) button.textContent = defaultLabel;
      document.documentElement.classList.add("is-instant-download");
    }

    function setMessage(text, type) {
      if (!message) return;
      message.textContent = text;
      message.classList.toggle("is-error", type === "error");
      message.classList.toggle("is-success", type === "success");
    }

    const formRow = form.querySelector(".lead-form__row");

    function shakeRow() {
      if (!formRow) return;
      formRow.classList.remove("is-shake");
      void formRow.offsetWidth;
      formRow.classList.add("is-shake");
    }

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const value = email ? email.value.trim().toLowerCase() : "";
      if (!value || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
        setMessage("Confere o e-mail — parece incompleto.", "error");
        shakeRow();
        if (email) email.focus();
        return;
      }

      if (podeBaixar && downloadUrl) {
        const a = document.createElement("a");
        a.href = downloadUrl;
        a.target = "_blank";           // nunca navega esta aba pra fora (nem em 404 do redirect)
        a.rel = "noopener";            // aba nova sem referrer pro destino
        document.body.appendChild(a);
        a.click();
        a.remove();
      }

      if (button) {
        button.disabled = true;
        button.classList.add("is-loading");
        button.textContent = "Enviando";
      }
      setMessage("", "");

      try {
        const payload = {
          email: value,
          origem: window.matchMedia("(max-width: 640px)").matches ? "mobile" : "desktop",
          versao: document.body.dataset.versao || "LPV4",
          site_url: hp ? hp.value : ""
        };
        const response = await fetch("/api/lead", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        });
        if (!response.ok) throw new Error("lead_failed");
        setMessage(
          podeBaixar && downloadUrl
            ? "Baixando o FlowNC… o link também foi pro seu e-mail, como garantia."
            : "Pronto! O link tá no seu e-mail. Se não chegar em 1 minuto, olhe o spam.",
          "success"
        );
        form.reset();
        if (button) {
          button.classList.remove("is-loading");
          button.classList.add("is-success");
          button.textContent = podeBaixar && downloadUrl ? "Baixando ✓" : "Enviado ✓";
          window.setTimeout(() => {
            button.classList.remove("is-success");
            button.textContent = defaultLabel;
            button.disabled = false;
          }, 2600);
        }
      } catch (error) {
        setMessage(
          podeBaixar && downloadUrl
            ? "O download começou. Só não consegui guardar seu e-mail — se quiser receber o aviso de versão nova, escreva pra contato.flownc@gmail.com."
            : "Não foi dessa vez — tente de novo ou escreva pra contato.flownc@gmail.com",
          "error"
        );
        shakeRow();
        if (button) {
          button.disabled = false;
          button.classList.remove("is-loading");
          button.textContent = defaultLabel;
        }
      }
    });
  }
})();
