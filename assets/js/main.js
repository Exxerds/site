// Мобильное меню
(function () {
  const burgerBtn = document.getElementById("burgerBtn");
  const closeBtn = document.getElementById("closeMobileNav");
  const mobileNav = document.getElementById("mobileNav");
  if (burgerBtn && mobileNav) {
    burgerBtn.addEventListener("click", () => mobileNav.classList.add("open"));
  }
  if (closeBtn && mobileNav) {
    closeBtn.addEventListener("click", () => mobileNav.classList.remove("open"));
  }
  if (mobileNav) {
    mobileNav.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => mobileNav.classList.remove("open"))
    );
  }
})();

// FAQ аккордеон
(function () {
  document.querySelectorAll(".faq-item__q").forEach((q) => {
    q.addEventListener("click", () => {
      const item = q.closest(".faq-item");
      const ans = item.querySelector(".faq-item__a");
      const isOpen = item.classList.contains("open");
      document.querySelectorAll(".faq-item.open").forEach((el) => {
        if (el !== item) {
          el.classList.remove("open");
          el.querySelector(".faq-item__a").style.maxHeight = null;
        }
      });
      if (isOpen) {
        item.classList.remove("open");
        ans.style.maxHeight = null;
      } else {
        item.classList.add("open");
        ans.style.maxHeight = ans.scrollHeight + 40 + "px";
      }
    });
  });
})();

// Форма заявки -> отправка на серверный обработчик (api/send.php), который шлёт в Telegram
(function () {
  const form = document.getElementById("leadForm");
  if (!form) return;
  const statusEl = form.querySelector(".form__status");
  form.addEventListener("submit", async function (e) {
    e.preventDefault();
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = "Отправляю...";
    statusEl.classList.remove("show", "ok", "err");

    const data = {
      name: form.name.value.trim(),
      contact: form.contact.value.trim(),
      service: form.service ? form.service.value : "",
      message: form.message ? form.message.value.trim() : "",
      page: window.location.pathname,
    };

    // Простая защита от ботов: honeypot-поле
    if (form.website && form.website.value) {
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalText;
      return;
    }

    try {
      const resp = await fetch("api/send.php", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      const result = await resp.json().catch(() => ({ ok: resp.ok }));
      if (resp.ok && result.ok !== false) {
        statusEl.textContent = "Спасибо! Заявка отправлена, я свяжусь с вами в ближайшее время.";
        statusEl.classList.add("show", "ok");
        form.reset();
      } else {
        throw new Error(result.error || "Ошибка отправки");
      }
    } catch (err) {
      statusEl.textContent = "Не получилось отправить через сайт. Напишите мне, пожалуйста, напрямую в Telegram — кнопка ниже.";
      statusEl.classList.add("show", "err");
    } finally {
      submitBtn.disabled = false;
      submitBtn.innerHTML = originalText;
    }
  });
})();
